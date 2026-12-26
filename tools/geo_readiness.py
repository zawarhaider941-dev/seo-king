#!/usr/bin/env python3
"""GEO / AI-search citation readiness scorer. Original, stdlib only.

Checks what AI answer engines need to cite a page: indexable, server-rendered
content (most AI crawlers do not run JS), schema, entity consistency,
sourced statistics, and AI-bot access in robots.txt.
Inspiration (concepts only): GEO/AEO checklists in awesome-seo lists.
Honest limit: readiness != guaranteed citation. No llms.txt ranking claims.
"""
import argparse, json, re, sys, urllib.request
from html.parser import HTMLParser
from urllib.parse import urlparse

UA = "seo-king-geo-readiness/1.0 (+https://zawar.me)"
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ClaudeBot", "PerplexityBot",
           "Google-Extended", "CCBot", "ChatGPT-User"]
ENTITY_TYPES = {"Organization", "LocalBusiness", "Person", "WebSite", "Article",
                "BlogPosting", "Product", "FAQPage", "HowTo", "Service"}


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode(r.headers.get_content_charset() or "utf-8", "replace"), r.geturl()


class GeoParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self._in_title = "", False
        self.metas, self.h1, self.headings = {}, [], []
        self.canonical, self.jsonld, self._in_ld, self._buf = "", [], False, []
        self.links, self.text, self._skip, self._heading = [], [], 0, None
        self.script_bytes = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.metas[key] = a.get("content", "")
        elif tag == "link" and "canonical" in (a.get("rel") or ""):
            self.canonical = a.get("href", "")
        elif tag in ("h1", "h2", "h3"):
            self._heading = tag
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "script":
            self._skip += 1
            if (a.get("type") or "").lower() == "application/ld+json":
                self._in_ld, self._buf = True, []
        elif tag == "style":
            self._skip += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag in ("h1", "h2", "h3"):
            self._heading = None
        elif tag in ("script", "style"):
            if tag == "script" and self._in_ld:
                self.jsonld.append("".join(self._buf))
                self._in_ld = False
            self._skip = max(0, self._skip - 1)

    def handle_data(self, data):
        if self._in_ld:
            self._buf.append(data)
            return
        if self._skip:
            self.script_bytes += len(data)
            return
        if self._in_title:
            self.title += data
        if self._heading and data.strip():
            self.headings.append((self._heading, data.strip()))
            if self._heading == "h1":
                self.h1.append(data.strip())
        if data.strip():
            self.text.append(data.strip())


def _types(node, out=None):
    out = [] if out is None else out
    if isinstance(node, dict):
        t = node.get("@type")
        if t:
            out.extend(t if isinstance(t, list) else [t])
        for v in node.values():
            _types(v, out)
    elif isinstance(node, list):
        for v in node:
            _types(v, out)
    return out


def _schema_names(node, out=None):
    out = [] if out is None else out
    if isinstance(node, dict):
        if isinstance(node.get("name"), str):
            out.append(node["name"])
        for v in node.values():
            _schema_names(v, out)
    elif isinstance(node, list):
        for v in node:
            _schema_names(v, out)
    return out


def bot_allowed(robots_text, bot):
    """Minimal robots check: specific group wins over *, Disallow: / blocks."""
    if robots_text is None:
        return None
    groups, current = [], None
    for raw in robots_text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        key, val = [s.strip() for s in line.split(":", 1)]
        if key.lower() == "user-agent":
            if current is None or current[1]:
                current = ([], [])
                groups.append(current)
            current[0].append(val)
        elif current is not None and key.lower() in ("allow", "disallow") and val:
            current[1].append((key.lower(), val))
    group = next((g for g in groups if any(a.lower() == bot.lower() for a in g[0])), None) or \
        next((g for g in groups if "*" in g[0]), None)
    if not group:
        return True
    blocked = any(t == "disallow" and p == "/" for t, p in group[1])
    allowed = any(t == "allow" and p == "/" for t, p in group[1])
    return allowed or not blocked


def score(html, url="", robots_text=None):
    p = GeoParser()
    p.feed(html)
    text = " ".join(p.text)
    words = len(text.split())
    checks = []  # (category, name, passed, weight, fix)

    def add(cat, name, passed, weight, fix):
        checks.append({"category": cat, "check": name, "passed": bool(passed),
                       "weight": weight, "fix": "" if passed else fix})

    robots_meta = p.metas.get("robots", "").lower()
    add("indexable", "No noindex meta", "noindex" not in robots_meta, 15,
        "Remove noindex — AI engines largely cite indexed pages.")
    add("indexable", "Canonical present", bool(p.canonical), 5,
        "Add self-referencing canonical so citations consolidate to one URL.")
    add("ssr_content", ">=300 words in raw HTML (SSR)", words >= 300, 15,
        "Server-render main content; most AI crawlers don't execute JS. "
        f"Found ~{words} words in raw HTML.")
    add("ssr_content", "Content not JS-shell (text > script bytes)",
        len(text) > p.script_bytes, 5,
        "Page looks like a JS shell; prerender/SSR the article body.")
    add("structure", "Single clear H1", len(p.h1) == 1, 5,
        "One H1 stating the topic/entity plainly.")
    add("structure", "H2/H3 question-style subheadings",
        any(re.match(r"(how|what|why|when|which|who|can|is|do)\b", h.lower())
            for tag, h in p.headings if tag in ("h2", "h3")), 5,
        "Add question-form H2s matching how users ask AI; answer in first 2 sentences under each.")
    types, names, ld_ok = [], [], True
    for raw in p.jsonld:
        try:
            data = json.loads(raw)
            types.extend(_types(data))
            names.extend(_schema_names(data))
        except json.JSONDecodeError:
            ld_ok = False
    add("schema", "Valid JSON-LD present", bool(p.jsonld) and ld_ok, 10,
        "Add valid JSON-LD (Organization/Article/Product/FAQ) matching visible content.")
    add("schema", "Entity schema type (Org/Person/Article/Product/FAQ)",
        bool(set(types) & ENTITY_TYPES), 5,
        "Use an entity type so engines can resolve who/what this is.")
    title = " ".join(p.title.split())
    og_title = p.metas.get("og:title", "")
    entity_consistent = bool(names) and any(
        n.lower() in (title + " " + og_title + " " + " ".join(p.h1)).lower()
        for n in names if len(n) > 2)
    add("entity", "Schema name appears in title/H1/OG (entity consistency)",
        entity_consistent, 10,
        "Use the identical entity/brand name in schema, title, H1 and OG tags.")
    add("entity", "Author/date signals (meta or schema)",
        bool(p.metas.get("author") or p.metas.get("article:published_time")
             or "datePublished" in html), 5,
        "Add author + published/updated dates (E-E-A-T signal for citation).")
    stats = re.findall(r"\b\d+(?:\.\d+)?\s?%|\b\d{2,}\b", text)
    sourced = bool(re.search(r"according to|source:|study|survey|research|data from", text, re.I))
    outbound = [l for l in p.links if l.startswith("http")
                and (not url or urlparse(l).netloc != urlparse(url).netloc)]
    add("sourced_stats", "Statistics present", len(stats) >= 3, 5,
        "Add concrete numbers/stats — AI answers prefer citable facts over adjectives.")
    add("sourced_stats", "Stats attributed + outbound citations",
        sourced and len(outbound) >= 2, 10,
        "Attribute stats ('according to X') and link primary sources.")
    access = {bot: bot_allowed(robots_text, bot) for bot in AI_BOTS}
    if robots_text is None:
        add("bot_access", "AI bots allowed in robots.txt", False, 5,
            "Provide robots.txt to verify; blocked GPTBot/ClaudeBot/PerplexityBot = not citable there.")
    else:
        blocked = [b for b, ok in access.items() if ok is False]
        add("bot_access", "AI bots allowed in robots.txt", not blocked, 5,
            f"Unblock {blocked} in robots.txt if you want AI citations (decision is yours; blocking is legitimate).")

    total = sum(c["weight"] for c in checks)
    earned = sum(c["weight"] for c in checks if c["passed"])
    by_cat = {}
    for c in checks:
        cat = by_cat.setdefault(c["category"], {"earned": 0, "total": 0})
        cat["total"] += c["weight"]
        cat["earned"] += c["weight"] if c["passed"] else 0
    return {"tool": "geo_readiness", "url": url,
            "score": round(100 * earned / total) if total else 0,
            "visible_words_raw_html": words, "schema_types": sorted(set(types)),
            "ai_bot_access": access, "categories": by_cat, "checks": checks,
            "note": "Readiness score only — no tool can guarantee AI citation. llms.txt is optional, not a ranking factor."}


def to_markdown(r):
    lines = [f"# GEO / AI Citation Readiness — {r['url'] or '(file)'}", "",
             f"**Score: {r['score']}/100** · raw-HTML words: {r['visible_words_raw_html']} · "
             f"schema: {', '.join(r['schema_types']) or 'none'}", "",
             "| Category | Score |", "|---|---|"]
    lines += [f"| {k} | {v['earned']}/{v['total']} |" for k, v in r["categories"].items()]
    lines += ["", "## Checks"]
    for c in r["checks"]:
        mark = "PASS" if c["passed"] else "FAIL"
        lines.append(f"- [{mark}] ({c['category']}) {c['check']}" +
                     (f" — Fix: {c['fix']}" if c["fix"] else ""))
    lines += ["", f"_{r['note']}_"]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Score AI-search citation readiness of a page.")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--url", help="Page URL (also fetches /robots.txt)")
    src.add_argument("--file", help="Local HTML file")
    ap.add_argument("--robots-file", help="Local robots.txt (with --file)")
    ap.add_argument("--base-url", default="", help="URL the file represents")
    ap.add_argument("--format", choices=["json", "markdown", "both"], default="both")
    ap.add_argument("--out", help="Write output to this file")
    args = ap.parse_args(argv)
    if args.url:
        html, final = fetch(args.url)
        origin = f"{urlparse(final).scheme}://{urlparse(final).netloc}"
        try:
            robots_text, _ = fetch(origin + "/robots.txt")
        except Exception:
            robots_text = None
        result = score(html, final, robots_text)
    else:
        robots_text = open(args.robots_file, encoding="utf-8", errors="replace").read() \
            if args.robots_file else None
        result = score(open(args.file, encoding="utf-8", errors="replace").read(),
                       args.base_url, robots_text)
    out = {"json": json.dumps(result, indent=2), "markdown": to_markdown(result),
           "both": to_markdown(result) + "\n```json\n" + json.dumps(result, indent=2) + "\n```\n"}[args.format]
    if args.out:
        open(args.out, "w", encoding="utf-8").write(out)
    else:
        print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
