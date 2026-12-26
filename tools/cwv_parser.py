#!/usr/bin/env python3
"""Core Web Vitals parser for PageSpeed Insights / Lighthouse JSON.
Original, stdlib only. Thresholds = Google CWV p75 good/poor cutoffs.
Inspiration (concepts only): Lighthouse / PSI API docs.
"""
import argparse, json, sys

# metric -> (good_max, poor_min, unit, fixes)
THRESHOLDS = {
    "LCP": (2500, 4000, "ms", [
        "Preload hero image / fetchpriority=high; serve AVIF/WebP sized to viewport",
        "Cut TTFB: caching/CDN, faster hosting, avoid redirect chains",
        "Inline critical CSS, defer non-critical JS/CSS blocking first render",
        "No lazy-load on above-fold hero; set width/height to avoid re-layout"]),
    "INP": (200, 500, "ms", [
        "Break long JS tasks (>50ms) with yielding/scheduling; code-split bundles",
        "Reduce DOM size and expensive event handlers; debounce input handlers",
        "Avoid layout thrash in click handlers; keep main thread free during interaction"]),
    "CLS": (0.1, 0.25, "", [
        "Reserve space: width/height or aspect-ratio on images, video, embeds, ads",
        "font-display: optional/swap with size-adjust fallback to stop font-swap shift",
        "Never inject banners/popups above existing content without reserved slot"]),
    "FCP": (1800, 3000, "ms", [
        "Reduce render-blocking resources; preload fonts; shrink CSS/JS on critical path"]),
    "TTFB": (800, 1800, "ms", [
        "CDN + full-page cache; faster origin; HTTP/2+; minimise redirect chains"]),
    "TBT": (200, 600, "ms", [  # lab proxy for INP
        "Lab proxy for INP: cut JS execution, third-party scripts, long tasks"]),
}
CRUX_KEYS = {"LARGEST_CONTENTFUL_PAINT_MS": "LCP",
             "INTERACTION_TO_NEXT_PAINT": "INP",
             "CUMULATIVE_LAYOUT_SHIFT_SCORE": "CLS",
             "FIRST_CONTENTFUL_PAINT_MS": "FCP",
             "EXPERIMENTAL_TIME_TO_FIRST_BYTE": "TTFB"}
LAB_KEYS = {"largest-contentful-paint": "LCP", "cumulative-layout-shift": "CLS",
            "first-contentful-paint": "FCP", "total-blocking-time": "TBT",
            "server-response-time": "TTFB", "interaction-to-next-paint": "INP"}


def verdict(metric, value):
    good, poor, _, _ = THRESHOLDS[metric]
    return "good" if value <= good else ("poor" if value > poor else "needs-improvement")


def parse(data):
    field, lab, opportunities, scores = {}, {}, [], {}
    crux = (data.get("loadingExperience") or {}).get("metrics") or {}
    origin_crux = (data.get("originLoadingExperience") or {}).get("metrics") or {}
    for source, label in ((crux, "field"), (origin_crux, "origin-field")):
        for key, metric in CRUX_KEYS.items():
            if key in source and metric not in field:
                raw = source[key].get("percentile")
                if raw is not None:
                    value = raw / 100 if metric == "CLS" else raw  # CrUX CLS is x100
                    field[metric] = {"value": value, "source": f"CrUX p75 ({label})"}
    lh = data.get("lighthouseResult") or data  # bare Lighthouse JSON also works
    audits = lh.get("audits") or {}
    for key, metric in LAB_KEYS.items():
        audit = audits.get(key) or {}
        if audit.get("numericValue") is not None:
            lab[metric] = {"value": round(audit["numericValue"], 3), "source": "Lighthouse lab"}
    for key, audit in audits.items():
        details = audit.get("details") or {}
        savings = details.get("overallSavingsMs")
        if savings and audit.get("score") is not None and audit["score"] < 1:
            opportunities.append({"audit": key, "title": audit.get("title", key),
                                  "savings_ms": round(savings),
                                  "savings_bytes": details.get("overallSavingsBytes")})
    opportunities.sort(key=lambda o: -o["savings_ms"])
    for name, cat in (lh.get("categories") or {}).items():
        if cat.get("score") is not None:
            scores[name] = round(cat["score"] * 100)

    metrics = {}
    for metric in THRESHOLDS:
        chosen = field.get(metric) or lab.get(metric)
        if chosen:
            metrics[metric] = {**chosen, "verdict": verdict(metric, chosen["value"]),
                               "good_max": THRESHOLDS[metric][0],
                               "poor_min": THRESHOLDS[metric][1],
                               "unit": THRESHOLDS[metric][2],
                               "fixes": THRESHOLDS[metric][3]
                               if verdict(metric, chosen["value"]) != "good" else []}
    cwv = [metrics[m]["verdict"] for m in ("LCP", "INP", "CLS") if m in metrics]
    overall = ("insufficient-data" if len(cwv) < 3 else
               "pass" if all(v == "good" for v in cwv) else "fail")
    return {"tool": "cwv_parser",
            "url": (lh.get("finalUrl") or data.get("id") or ""),
            "cwv_verdict": overall, "metrics": metrics,
            "lab_metrics": lab, "field_metrics": field,
            "category_scores": scores, "opportunities": opportunities[:10],
            "note": "CWV pass/fail uses field (CrUX) p75 LCP+INP+CLS. Lab numbers diagnose, they do not pass/fail."}


def to_markdown(r):
    lines = [f"# Core Web Vitals — {r['url'] or '(file)'}", "",
             f"**CWV verdict: {r['cwv_verdict']}** (field p75 LCP+INP+CLS)", "",
             "| Metric | Value | Source | Verdict | Good <= |", "|---|---|---|---|---|"]
    for name, m in r["metrics"].items():
        lines.append(f"| {name} | {m['value']}{m['unit']} | {m['source']} | {m['verdict']} | {m['good_max']}{m['unit']} |")
    if r["category_scores"]:
        lines += ["", "Category scores: " + ", ".join(f"{k} {v}" for k, v in r["category_scores"].items())]
    for name, m in r["metrics"].items():
        if m["fixes"]:
            lines += ["", f"## Fix {name} ({m['verdict']})"] + [f"- {f}" for f in m["fixes"]]
    if r["opportunities"]:
        lines += ["", "## Top opportunities (lab savings)"] + [
            f"- {o['title']}: ~{o['savings_ms']}ms" for o in r["opportunities"]]
    lines += ["", f"_{r['note']}_"]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Parse PageSpeed/Lighthouse JSON into CWV p75 verdicts + fixes.")
    ap.add_argument("--file", required=True, help="PSI API or Lighthouse JSON file")
    ap.add_argument("--format", choices=["json", "markdown", "both"], default="both")
    ap.add_argument("--out", help="Write output to this file")
    args = ap.parse_args(argv)
    result = parse(json.load(open(args.file, encoding="utf-8")))
    out = {"json": json.dumps(result, indent=2), "markdown": to_markdown(result),
           "both": to_markdown(result) + "\n```json\n" + json.dumps(result, indent=2) + "\n```\n"}[args.format]
    if args.out:
        open(args.out, "w", encoding="utf-8").write(out)
    else:
        print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
