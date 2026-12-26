#!/usr/bin/env python3
"""Keyword clustering -> pillar/spoke map. Original, stdlib only.

Inspiration (concepts only): search-solved keyword clustering scripts.
Token-overlap greedy clustering (no embeddings, no API): fast, explainable.
Input: CSV with keyword[,volume] header or plain text, one keyword per line.
"""
import argparse, csv, io, json, re, sys
from collections import Counter

STOP = {"a", "an", "the", "for", "of", "to", "in", "on", "and", "or", "with",
        "near", "me", "best", "top", "how", "what", "why", "is", "are", "do",
        "does", "can", "i", "you", "your", "my", "at", "by", "from"}
INTENT_RULES = [
    ("transactional", r"\b(buy|price|pricing|cost|cheap|discount|deal|order|book|hire|quote|coupon|for sale|near me)\b"),
    ("commercial", r"\b(best|top|review|reviews|vs|versus|compare|comparison|alternative|alternatives)\b"),
    ("navigational", r"\b(login|sign in|official|website|contact|phone|address|hours)\b"),
    ("informational", r"\b(how|what|why|when|guide|tutorial|tips|examples|meaning|definition)\b"),
]


def tokens(kw):
    return [t for t in re.findall(r"[a-z0-9]+", kw.lower()) if t not in STOP and len(t) > 2]


def intent(kw):
    low = kw.lower()
    for name, pattern in INTENT_RULES:
        if re.search(pattern, low):
            return name
    return "informational" if len(tokens(kw)) >= 4 else "commercial"


def is_local(kw, cities=()):
    low = kw.lower()
    return "near me" in low or any(c.lower() in low for c in cities)


def read_keywords(text):
    rows = []
    lines = [l for l in text.splitlines() if l.strip()]
    if lines and "keyword" in lines[0].lower() and "," in lines[0]:
        for row in csv.DictReader(io.StringIO(text)):
            kw = (row.get("keyword") or "").strip()
            if kw:
                try:
                    vol = int(float(row.get("volume") or 0))
                except ValueError:
                    vol = 0
                rows.append({"keyword": kw, "volume": vol})
    else:
        for line in lines:
            parts = line.rsplit(",", 1)
            if len(parts) == 2 and parts[1].strip().isdigit():
                rows.append({"keyword": parts[0].strip(), "volume": int(parts[1])})
            else:
                rows.append({"keyword": line.strip(), "volume": 0})
    seen, out = set(), []
    for r in rows:
        if r["keyword"].lower() not in seen:
            seen.add(r["keyword"].lower())
            out.append(r)
    return out


def cluster(keywords, threshold=0.34, cities=()):
    """Greedy: sort by volume desc, seed cluster, absorb Jaccard >= threshold
    on content tokens sharing at least one token with the seed."""
    items = sorted(keywords, key=lambda r: (-r["volume"], len(r["keyword"])))
    for it in items:
        it["tokens"] = set(tokens(it["keyword"]))
        it["intent"] = intent(it["keyword"])
        it["local"] = is_local(it["keyword"], cities)
    clusters, used = [], set()
    for seed in items:
        if seed["keyword"] in used:
            continue
        members = [seed]
        used.add(seed["keyword"])
        for cand in items:
            if cand["keyword"] in used or not seed["tokens"] or not cand["tokens"]:
                continue
            jaccard = len(seed["tokens"] & cand["tokens"]) / len(seed["tokens"] | cand["tokens"])
            if jaccard >= threshold:
                members.append(cand)
                used.add(cand["keyword"])
        shared = Counter(t for m in members for t in m["tokens"])
        head = shared.most_common(1)[0][0] if shared else seed["keyword"]
        pillar = max(members, key=lambda m: (m["volume"], -len(m["keyword"])))
        clusters.append({
            "cluster": head,
            "pillar_keyword": pillar["keyword"], "pillar_volume": pillar["volume"],
            "pillar_url_suggestion": "/" + re.sub(r"[^a-z0-9]+", "-", pillar["keyword"].lower()).strip("-") + "/",
            "total_volume": sum(m["volume"] for m in members),
            "dominant_intent": Counter(m["intent"] for m in members).most_common(1)[0][0],
            "local": any(m["local"] for m in members),
            "spokes": [{"keyword": m["keyword"], "volume": m["volume"],
                        "intent": m["intent"], "local": m["local"]}
                       for m in members if m is not pillar],
            "keyword_count": len(members),
        })
    clusters.sort(key=lambda c: -c["total_volume"])
    return {"tool": "keyword_cluster", "keyword_count": len(keywords),
            "cluster_count": len(clusters), "clusters": clusters,
            "note": "Volumes are user-supplied; 0 = unknown, not zero demand. Validate intent on live SERP before building pages."}


def to_csv(result):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["cluster", "role", "keyword", "volume", "intent", "local", "pillar_url_suggestion"])
    for c in result["clusters"]:
        w.writerow([c["cluster"], "pillar", c["pillar_keyword"],
                    c["pillar_volume"], c["dominant_intent"],
                    c["local"], c["pillar_url_suggestion"]])
        for s in c["spokes"]:
            w.writerow([c["cluster"], "spoke", s["keyword"], s["volume"], s["intent"], s["local"], ""])
    return buf.getvalue()


def to_markdown(r):
    lines = [f"# Keyword Clusters — {r['keyword_count']} keywords, {r['cluster_count']} clusters", ""]
    for c in r["clusters"]:
        lines.append(f"## {c['cluster']} — pillar: {c['pillar_keyword']} "
                     f"({c['dominant_intent']}{', local' if c['local'] else ''}, vol {c['total_volume']})")
        lines.append(f"Pillar URL: `{c['pillar_url_suggestion']}`")
        lines += [f"- spoke: {s['keyword']} (vol {s['volume']}, {s['intent']})" for s in c["spokes"]]
        lines.append("")
    lines.append(f"_{r['note']}_")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Cluster keywords into pillar/spoke map (CSV/JSON/Markdown).")
    ap.add_argument("--file", required=True, help="CSV (keyword,volume) or text, one keyword per line")
    ap.add_argument("--threshold", type=float, default=0.34, help="Jaccard similarity 0-1 (default 0.34)")
    ap.add_argument("--cities", default="", help="Comma-separated city names for local-intent flag")
    ap.add_argument("--format", choices=["json", "markdown", "csv", "both"], default="both")
    ap.add_argument("--out", help="Write output to this file")
    args = ap.parse_args(argv)
    keywords = read_keywords(open(args.file, encoding="utf-8").read())
    result = cluster(keywords, args.threshold,
                     [c.strip() for c in args.cities.split(",") if c.strip()])
    out = {"json": json.dumps(result, indent=2), "markdown": to_markdown(result),
           "csv": to_csv(result),
           "both": to_markdown(result) + "\n```json\n" + json.dumps(result, indent=2) + "\n```\n"}[args.format]
    if args.out:
        open(args.out, "w", encoding="utf-8").write(out)
    else:
        print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
