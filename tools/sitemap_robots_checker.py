#!/usr/bin/env python3
"""robots.txt + sitemap.xml consistency checker. Original, stdlib only.

Inspiration (concepts only): advertools robots/sitemap parsing.
"""
import argparse, gzip, json, re, sys, urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

UA = "seo-king-sitemap-robots/1.0 (+https://zawar.me)"
AI_BOTS = ["GPTBot", "ClaudeBot", "PerplexityBot", "Google-Extended", "CCBot",
           "OAI-SearchBot", "ChatGPT-User", "anthropic-ai", "Bytespider"]


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def parse_robots(text):
    groups, sitemaps, current = [], [], None
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, val = [s.strip() for s in line.split(":", 1)]
        key = key.lower()
        if key == "sitemap":
            sitemaps.append(val)
        elif key == "user-agent":
            if current is None or current["rules"]:
                current = {"agents": [], "rules": [], "crawl_delay": None}
                groups.append(current)
            current["agents"].append(val)
        elif current is not None and key in ("allow", "disallow"):
            if val:
                current["rules"].append({"type": key, "path": val})
        elif current is not None and key == "crawl-delay":
            current["crawl_delay"] = val
    return {"groups": groups, "sitemaps": sitemaps}


def _rule_matches(rule_path, path):
    # robots.txt matching: * wildcard, $ end anchor, prefix otherwise.
    pattern = "^" + re.escape(rule_path).replace(r"\*", ".*")
    if rule_path.endswith("$"):
        pattern = pattern[:-2] + "$"  # re.escape turned $ into \$
    return re.match(pattern, path) is not None


def is_allowed(robots, agent, path):
    """Longest-match wins; Allow wins ties (Google behaviour)."""
    group = None
    for g in robots["groups"]:
        if any(a.lower() == agent.lower() for a in g["agents"]):
            group = g
            break
    if group is None:
        group = next((g for g in robots["groups"] if "*" in g["agents"]), None)
    if group is None:
        return True
    best_len, allowed = -1, True
    for rule in group["rules"]:
        if _rule_matches(rule["path"], path) and len(rule["path"]) >= best_len:
            if len(rule["path"]) > best_len or rule["type"] == "allow":
                best_len, allowed = len(rule["path"]), rule["type"] == "allow"
    return allowed


def parse_sitemap(data):
    """Return (kind, entries). Handles gzip + sitemapindex + urlset, ns-agnostic."""
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    root = ET.fromstring(data)
    kind = root.tag.rsplit("}", 1)[-1]
    entries = []
    for el in root:
        entry = {}
        for child in el:
            tag = child.tag.rsplit("}", 1)[-1]
            if tag in ("loc", "lastmod", "changefreq", "priority") and child.text:
                entry[tag] = child.text.strip()
        if entry.get("loc"):
            entries.append(entry)
    return kind, entries


def check(robots_text=None, sitemap_data=None, site_url=""):
    issues = []

    def add(sev, code, msg, fix):
        issues.append({"severity": sev, "code": code, "message": msg, "fix": fix})

    robots = parse_robots(robots_text) if robots_text is not None else None
    kind, entries = (None, [])
    if sitemap_data is not None:
        try:
            kind, entries = parse_sitemap(sitemap_data)
        except ET.ParseError as e:
            add("critical", "sitemap_invalid_xml", f"Sitemap is not valid XML: {e}",
                "Fix XML; validate before submitting in Search Console.")

    if robots is not None:
        if not robots["sitemaps"]:
            add("warning", "robots_no_sitemap", "robots.txt declares no Sitemap:",
                "Add 'Sitemap: https://example.com/sitemap.xml'.")
        star = next((g for g in robots["groups"] if "*" in g["agents"]), None)
        if star and any(r["type"] == "disallow" and r["path"] == "/" for r in star["rules"]):
            add("critical", "robots_blocks_all", "User-agent: * Disallow: / blocks the whole site",
                "Remove unless staging; this deindexes everything.")
        for g in robots["groups"]:
            for r in g["rules"]:
                if "?" in r["path"] and r["type"] == "disallow":
                    add("info", "robots_query_rule", f"Query-string rule: {r['path']}",
                        "Prefer canonicals/noindex for parameters; robots rules waste crawl hints.")
    if kind == "urlset":
        if len(entries) > 50000:
            add("critical", "sitemap_too_large", f"{len(entries)} URLs > 50,000 limit",
                "Split into a sitemap index.")
        locs = [e["loc"] for e in entries]
        dupes = sorted({u for u in locs if locs.count(u) > 1})
        if dupes:
            add("warning", "sitemap_duplicates", f"Duplicate URLs: {dupes[:5]}", "Dedupe sitemap.")
        for e in entries:
            u = urlparse(e["loc"])
            if u.scheme != "https":
                add("warning", "sitemap_non_https", f"Non-HTTPS in sitemap: {e['loc']}",
                    "Sitemap should list final HTTPS canonical URLs only.")
            if u.query:
                add("info", "sitemap_query_url", f"Query URL in sitemap: {e['loc']}",
                    "Usually canonical clean URL belongs in sitemap.")
            if e.get("lastmod") and not re.match(r"\d{4}-\d{2}-\d{2}", e["lastmod"]):
                add("warning", "sitemap_bad_lastmod", f"Bad lastmod '{e['lastmod']}' for {e['loc']}",
                    "Use W3C datetime YYYY-MM-DD; fake/future lastmod gets ignored.")
            if robots is not None and not is_allowed(robots, "*", u.path or "/"):
                add("critical", "sitemap_url_blocked_by_robots",
                    f"In sitemap but blocked by robots.txt: {e['loc']}",
                    "Contradiction: remove from sitemap or unblock. Blocked URLs can't be indexed properly.")
    ai_access = {}
    if robots is not None:
        for bot in AI_BOTS:
            ai_access[bot] = is_allowed(robots, bot, "/")
    penalty = {"critical": 15, "warning": 6, "info": 2}
    return {
        "tool": "sitemap_robots_checker", "site": site_url,
        "score": max(0, 100 - sum(penalty[i["severity"]] for i in issues)),
        "robots": robots, "sitemap_kind": kind,
        "sitemap_url_count": len(entries),
        "sitemap_urls_sample": [e["loc"] for e in entries[:20]],
        "ai_bot_access_root": ai_access,
        "hints": [
            "Sitemap URLs must be 200, indexable, self-canonical — verify with meta_schema_auditor per URL.",
            "robots.txt blocks crawling, not indexing; use noindex (crawlable) to deindex.",
            "changefreq/priority are ignored by Google; accurate lastmod is the only useful extra field.",
        ],
        "issues": issues,
    }


def to_markdown(r):
    lines = [f"# Sitemap + Robots Check — {r['site'] or '(files)'}", "",
             f"**Score: {r['score']}/100**",
             f"- Sitemap: {r['sitemap_kind'] or 'not provided'}, {r['sitemap_url_count']} URLs",
             f"- Declared sitemaps: {(r['robots'] or {}).get('sitemaps') or 'none'}",
             "- AI bot access to /: " + (", ".join(
                 f"{b}={'allowed' if v else 'BLOCKED'}" for b, v in r["ai_bot_access_root"].items()) or "n/a"),
             "", "## Issues"]
    lines += [f"- **[{i['severity']}] {i['code']}** — {i['message']}. Fix: {i['fix']}"
              for i in r["issues"]] or ["- None. Clean."]
    lines += ["", "## Hints"] + [f"- {h}" for h in r["hints"]]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check robots.txt rules vs sitemap.xml consistency.")
    ap.add_argument("--site", help="Site origin, e.g. https://example.com (fetches /robots.txt + declared sitemap)")
    ap.add_argument("--robots-file", help="Local robots.txt")
    ap.add_argument("--sitemap-file", help="Local sitemap.xml (or .xml.gz)")
    ap.add_argument("--sitemap-url", help="Sitemap URL to fetch")
    ap.add_argument("--format", choices=["json", "markdown", "both"], default="both")
    ap.add_argument("--out", help="Write output to this file")
    args = ap.parse_args(argv)
    robots_text = sitemap_data = None
    if args.site:
        base = args.site.rstrip("/")
        robots_text = fetch(base + "/robots.txt").decode("utf-8", "replace")
        declared = parse_robots(robots_text)["sitemaps"]
        sitemap_data = fetch(declared[0] if declared else base + "/sitemap.xml")
    if args.robots_file:
        robots_text = open(args.robots_file, encoding="utf-8", errors="replace").read()
    if args.sitemap_file:
        sitemap_data = open(args.sitemap_file, "rb").read()
    if args.sitemap_url:
        sitemap_data = fetch(args.sitemap_url)
    if robots_text is None and sitemap_data is None:
        ap.error("give --site, --robots-file and/or --sitemap-file/--sitemap-url")
    result = check(robots_text, sitemap_data, args.site or "")
    out = {"json": json.dumps(result, indent=2), "markdown": to_markdown(result),
           "both": to_markdown(result) + "\n```json\n" + json.dumps(result, indent=2) + "\n```\n"}[args.format]
    if args.out:
        open(args.out, "w", encoding="utf-8").write(out)
    else:
        print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
