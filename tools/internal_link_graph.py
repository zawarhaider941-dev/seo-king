#!/usr/bin/env python3
"""Internal link graph: orphan / depth / anchor report. Original, stdlib only.

Inspiration (concepts only): site-architecture-mri, advertools crawl graph.
Local mode crawls a directory of HTML files (no network). URL-list mode
builds the graph from a file of 'source<TAB>target<TAB>anchor' rows, or a
plain URL list (nodes only, all flagged orphan until edges are supplied).
"""
import argparse, json, os, sys
from collections import Counter, defaultdict, deque
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse, unquote

GENERIC_ANCHORS = {"click here", "here", "read more", "more", "link", "this", "go", "learn more"}


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self._href, self._buf = [], None, []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href = dict(attrs).get("href")
            self._buf = []

    def handle_endtag(self, tag):
        if tag == "a" and self._href is not None:
            self.links.append((self._href, " ".join("".join(self._buf).split())))
            self._href = None

    def handle_data(self, data):
        if self._href is not None:
            self._buf.append(data)


def normalize_local(href, source_rel):
    """Map an href to a local page key, or None if external/asset/fragment."""
    if not href or href.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
        return None
    parsed = urlparse(href)
    if parsed.scheme in ("http", "https"):
        return None  # external in local mode
    path = unquote(parsed.path)
    if not path:
        return None
    if path.startswith("/"):
        rel = path.lstrip("/")
    else:
        rel = os.path.normpath(os.path.join(os.path.dirname(source_rel), path))
    if rel in (".", ""):
        rel = "index.html"
    elif rel.endswith("/"):
        rel += "index.html"
    elif "." not in os.path.basename(rel):
        rel += ".html" if not os.path.exists(rel) else ""
    return rel.replace(os.sep, "/")


def graph_from_dir(root):
    pages = {}
    for dirpath, _, files in os.walk(root):
        for name in files:
            if name.lower().endswith((".html", ".htm")):
                full = os.path.join(dirpath, name)
                rel = os.path.relpath(full, root).replace(os.sep, "/")
                with open(full, encoding="utf-8", errors="replace") as f:
                    pages[rel] = f.read()
    edges = []  # (source, target, anchor)
    for rel, html in pages.items():
        parser = LinkParser()
        parser.feed(html)
        for href, anchor in parser.links:
            target = normalize_local(href, rel)
            if target:
                edges.append((rel, target, anchor))
    return sorted(pages), edges


def graph_from_rows(text):
    nodes, edges = set(), []
    for line in text.splitlines():
        parts = [p.strip() for p in line.split("\t")] if "\t" in line else \
                [p.strip() for p in line.split(",")]
        if not parts or not parts[0] or parts[0].startswith("#"):
            continue
        if len(parts) >= 2 and parts[1]:
            edges.append((parts[0], parts[1], parts[2] if len(parts) > 2 else ""))
            nodes.update((parts[0], parts[1]))
        else:
            nodes.add(parts[0])
    return sorted(nodes), edges


def analyze(nodes, edges, root=None):
    node_set = set(nodes)
    internal = [(s, t, a) for s, t, a in edges if s in node_set]
    broken = sorted({t for _, t, _ in internal if t not in node_set})
    inlinks, outlinks = Counter(), Counter()
    anchors_by_target = defaultdict(Counter)
    adjacency = defaultdict(set)
    for s, t, a in internal:
        if s == t:
            continue
        outlinks[s] += 1
        if t in node_set:
            inlinks[t] += 1
            adjacency[s].add(t)
            if a:
                anchors_by_target[t][a] += 1
    if root is None:
        root = "index.html" if "index.html" in node_set else (
            max(nodes, key=lambda n: outlinks[n]) if nodes else None)
    depth = {}
    if root in node_set:
        depth[root] = 0
        queue = deque([root])
        while queue:
            cur = queue.popleft()
            for nxt in adjacency[cur]:
                if nxt not in depth:
                    depth[nxt] = depth[cur] + 1
                    queue.append(nxt)
    orphans = [n for n in nodes if n != root and inlinks[n] == 0]
    unreachable = [n for n in nodes if n not in depth]
    deep = {n: d for n, d in depth.items() if d > 3}
    generic = [(s, t, a) for s, t, a in internal if a.lower() in GENERIC_ANCHORS]
    empty_anchor = [(s, t) for s, t, a in internal if not a]
    issues = []
    if orphans:
        issues.append({"severity": "critical", "code": "orphan_pages",
                       "message": f"{len(orphans)} orphan page(s) with zero internal inlinks: {orphans[:10]}",
                       "fix": "Link each from a relevant hub/category page with descriptive anchor text, or remove/noindex."})
    if deep:
        issues.append({"severity": "warning", "code": "deep_pages",
                       "message": f"{len(deep)} page(s) deeper than 3 clicks from {root}: {list(deep)[:10]}",
                       "fix": "Add hub links / breadcrumbs to flatten important pages to <=3 clicks."})
    if broken:
        issues.append({"severity": "critical", "code": "broken_internal_targets",
                       "message": f"Links point to missing pages: {broken[:10]}",
                       "fix": "Fix hrefs or restore/redirect targets."})
    if generic:
        issues.append({"severity": "warning", "code": "generic_anchors",
                       "message": f"{len(generic)} generic anchor(s) e.g. {generic[:3]}",
                       "fix": "Use descriptive anchors naming the destination topic."})
    if empty_anchor:
        issues.append({"severity": "info", "code": "empty_anchors",
                       "message": f"{len(empty_anchor)} link(s) with no anchor text (image links need alt)",
                       "fix": "Add anchor text or descriptive img alt."})
    return {
        "tool": "internal_link_graph", "root": root, "page_count": len(nodes),
        "edge_count": len(internal),
        "pages": [{"page": n, "inlinks": inlinks[n], "outlinks": outlinks[n],
                   "depth": depth.get(n),
                   "top_anchors": anchors_by_target[n].most_common(3)} for n in nodes],
        "orphans": orphans, "unreachable_from_root": unreachable,
        "deep_pages": deep, "broken_targets": broken,
        "generic_anchor_count": len(generic), "issues": issues,
    }


def to_markdown(r):
    lines = [f"# Internal Link Graph (root: {r['root']})", "",
             f"- Pages: {r['page_count']}, internal edges: {r['edge_count']}",
             f"- Orphans: {r['orphans'] or 'none'}",
             f"- Deep (>3 clicks): {r['deep_pages'] or 'none'}",
             f"- Broken targets: {r['broken_targets'] or 'none'}", "",
             "| Page | In | Out | Depth | Top anchors |", "|---|---|---|---|---|"]
    for p in r["pages"]:
        anchors = "; ".join(f"{a} ({c})" for a, c in p["top_anchors"]) or "-"
        lines.append(f"| {p['page']} | {p['inlinks']} | {p['outlinks']} | "
                     f"{p['depth'] if p['depth'] is not None else 'unreachable'} | {anchors} |")
    lines += ["", "## Issues"]
    lines += [f"- **[{i['severity']}] {i['code']}** — {i['message']}. Fix: {i['fix']}"
              for i in r["issues"]] or ["- None. Clean."]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Orphan/depth/anchor report for internal links.")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--dir", help="Directory of local HTML files")
    src.add_argument("--edges-file", help="TSV/CSV rows: source, target, anchor (or plain URL list)")
    ap.add_argument("--root", help="Root page for depth BFS (default index.html)")
    ap.add_argument("--format", choices=["json", "markdown", "both"], default="both")
    ap.add_argument("--out", help="Write output to this file")
    args = ap.parse_args(argv)
    if args.dir:
        nodes, edges = graph_from_dir(args.dir)
    else:
        nodes, edges = graph_from_rows(open(args.edges_file, encoding="utf-8").read())
    result = analyze(nodes, edges, args.root)
    out = {"json": json.dumps(result, indent=2), "markdown": to_markdown(result),
           "both": to_markdown(result) + "\n```json\n" + json.dumps(result, indent=2) + "\n```\n"}[args.format]
    if args.out:
        open(args.out, "w", encoding="utf-8").write(out)
    else:
        print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
