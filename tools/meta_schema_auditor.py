#!/usr/bin/env python3
"""Meta + schema auditor. Original clean-room code, stdlib only.

Inspiration (concepts only, no code copied): python-seo-analyzer, extruct,
advertools — see ../README.md credits. GPL tools were not copied.
"""
import argparse, json, re, sys, urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin

UA = "seo-king-meta-auditor/1.0 (+https://zawar.me)"


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode(r.headers.get_content_charset() or "utf-8", "replace"), r.geturl()


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self._in_title = "", False
        self.metas, self.links, self.h1, self.h2 = {}, [], [], []
        self.og, self.twitter = {}, {}
        self.jsonld_raw, self._in_jsonld, self._buf = [], False, []
        self.images, self.lang, self._heading = [], None, None
        self.text_parts, self._skip = [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or a.get("http-equiv") or "").lower()
            if key:
                self.metas[key] = a.get("content", "")
                if key.startswith("og:"):
                    self.og[key] = a.get("content", "")
                if key.startswith("twitter:"):
                    self.twitter[key] = a.get("content", "")
        elif tag == "link" and a.get("rel"):
            self.links.append({"rel": a["rel"].lower(), "href": a.get("href", ""),
                               "hreflang": a.get("hreflang")})
        elif tag in ("h1", "h2"):
            self._heading = tag
        elif tag == "script":
            if (a.get("type") or "").lower() == "application/ld+json":
                self._in_jsonld, self._buf = True, []
            self._skip += 1
        elif tag == "style":
            self._skip += 1
        elif tag == "img":
            self.images.append({"src": a.get("src", ""), "alt": a.get("alt")})

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag in ("h1", "h2"):
            self._heading = None
        elif tag in ("script", "style"):
            if tag == "script" and self._in_jsonld:
                self.jsonld_raw.append("".join(self._buf))
                self._in_jsonld = False
            self._skip = max(0, self._skip - 1)

    def handle_data(self, data):
        if self._in_jsonld:
            self._buf.append(data)
            return
        if self._in_title:
            self.title += data
        if self._heading == "h1":
            self.h1.append(data.strip())
        elif self._heading == "h2":
            self.h2.append(data.strip())
        if not self._skip and data.strip():
            self.text_parts.append(data.strip())


def schema_types(node, out=None):
    out = [] if out is None else out
    if isinstance(node, dict):
        t = node.get("@type")
        if t:
            out.extend(t if isinstance(t, list) else [t])
        for v in node.values():
            schema_types(v, out)
    elif isinstance(node, list):
        for v in node:
            schema_types(v, out)
    return out


def audit(html, url=""):
    p = PageParser()
    p.feed(html)
    title = " ".join(p.title.split())
    desc = p.metas.get("description", "").strip()
    canonical = next((l["href"] for l in p.links if "canonical" in l["rel"]), "")
    hreflangs = [l for l in p.links if l["hreflang"]]
    h1 = [h for h in p.h1 if h]
    issues = []  # (severity, code, message, fix)

    def add(sev, code, msg, fix):
        issues.append({"severity": sev, "code": code, "message": msg, "fix": fix})

    if not title:
        add("critical", "title_missing", "No <title>", "Add a unique 30-60 char title with primary keyword first.")
    elif len(title) < 30:
        add("warning", "title_short", f"Title only {len(title)} chars", "Expand toward 30-60 chars; add differentiator/location.")
    elif len(title) > 60:
        add("warning", "title_long", f"Title {len(title)} chars, may truncate in SERP", "Trim to <=60 chars, keep keyword early.")
    if not desc:
        add("critical", "meta_description_missing", "No meta description", "Write 120-160 chars with keyword + call to action.")
    elif not 70 <= len(desc) <= 165:
        add("warning", "meta_description_length", f"Meta description {len(desc)} chars", "Aim 120-160 chars.")
    if len(h1) == 0:
        add("critical", "h1_missing", "No H1", "Add one H1 matching search intent.")
    elif len(h1) > 1:
        add("warning", "h1_multiple", f"{len(h1)} H1s: {h1[:3]}", "Keep one H1; demote rest to H2.")
    if title and h1 and title.lower() == h1[0].lower():
        add("info", "title_equals_h1", "Title identical to H1", "Vary slightly: title for SERP CTR, H1 for on-page clarity.")
    if not canonical:
        add("warning", "canonical_missing", "No canonical link", "Add self-referencing canonical (absolute URL).")
    elif url and canonical.rstrip("/") != url.rstrip("/"):
        add("warning", "canonical_not_self", f"Canonical points elsewhere: {canonical}",
            "Confirm intentional; otherwise self-reference. Check it is indexable + 200.")
    robots = p.metas.get("robots", "").lower()
    if "noindex" in robots:
        add("critical", "noindex", f"meta robots: {robots}", "Remove noindex if this page should rank.")
    for key in ("og:title", "og:description", "og:image", "og:url", "og:type"):
        if key not in p.og:
            add("warning", f"{key}_missing", f"Missing {key}", f"Add {key} for social/AI previews.")
    if "twitter:card" not in p.twitter:
        add("info", "twitter_card_missing", "No twitter:card", "Add summary_large_image card.")
    if not p.lang:
        add("warning", "lang_missing", "No <html lang>", 'Add lang="en" (or correct locale).')
    if not p.metas.get("viewport"):
        add("warning", "viewport_missing", "No viewport meta", "Add responsive viewport meta.")
    no_alt = [i for i in p.images if not (i["alt"] or "").strip()]
    if no_alt:
        add("warning", "images_missing_alt", f"{len(no_alt)}/{len(p.images)} images lack alt text",
            "Add descriptive alt (empty alt only for pure decoration).")

    types, ld_errors = [], []
    for raw in p.jsonld_raw:
        try:
            types.extend(schema_types(json.loads(raw)))
        except json.JSONDecodeError as e:
            ld_errors.append(str(e))
    if not p.jsonld_raw:
        add("warning", "jsonld_missing", "No JSON-LD structured data",
            "Add schema matching visible content (Organization/LocalBusiness/Article/Product/FAQ).")
    if ld_errors:
        add("critical", "jsonld_invalid", f"Invalid JSON-LD: {ld_errors}", "Fix JSON syntax; validate at validator.schema.org.")
    words = len(" ".join(p.text_parts).split())
    if words < 300:
        add("info", "thin_content", f"~{words} visible words", "Thin is a flag, not a verdict; ensure intent is fully answered.")

    penalty = {"critical": 15, "warning": 6, "info": 2}
    score = max(0, 100 - sum(penalty[i["severity"]] for i in issues))
    return {
        "tool": "meta_schema_auditor", "url": url, "score": score,
        "title": title, "title_length": len(title),
        "meta_description": desc, "meta_description_length": len(desc),
        "meta_robots": robots or None, "canonical": canonical or None,
        "h1": h1, "h2_count": len([h for h in p.h2 if h]),
        "og": p.og, "twitter": p.twitter, "lang": p.lang,
        "hreflang": hreflangs, "images_total": len(p.images),
        "images_missing_alt": len(no_alt), "visible_word_count": words,
        "jsonld_blocks": len(p.jsonld_raw), "schema_types": sorted(set(types)),
        "jsonld_errors": ld_errors, "issues": issues,
    }


def to_markdown(r):
    lines = [f"# Meta + Schema Audit — {r['url'] or '(file)'}", "",
             f"**Score: {r['score']}/100**", "",
             f"- Title ({r['title_length']}): {r['title'] or 'MISSING'}",
             f"- Meta description ({r['meta_description_length']}): {r['meta_description'] or 'MISSING'}",
             f"- H1: {r['h1'] or 'MISSING'}",
             f"- Canonical: {r['canonical'] or 'MISSING'}",
             f"- Schema types: {', '.join(r['schema_types']) or 'none'}",
             f"- Visible words: {r['visible_word_count']}", "", "## Issues"]
    lines += [f"- **[{i['severity']}] {i['code']}** — {i['message']}. Fix: {i['fix']}"
              for i in r["issues"]] or ["- None. Clean."]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Audit title/meta/H1/canonical/OG/JSON-LD of a page.")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--url", help="Page URL to fetch")
    src.add_argument("--file", help="Local HTML file")
    ap.add_argument("--base-url", default="", help="URL the file represents (canonical check)")
    ap.add_argument("--format", choices=["json", "markdown", "both"], default="both")
    ap.add_argument("--out", help="Write output to this file instead of stdout")
    args = ap.parse_args(argv)
    if args.url:
        html, final = fetch(args.url)
        result = audit(html, final)
    else:
        with open(args.file, encoding="utf-8", errors="replace") as f:
            result = audit(f.read(), args.base_url)
    out = {"json": json.dumps(result, indent=2), "markdown": to_markdown(result),
           "both": to_markdown(result) + "\n```json\n" + json.dumps(result, indent=2) + "\n```\n"}[args.format]
    if args.out:
        open(args.out, "w", encoding="utf-8").write(out)
    else:
        print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
