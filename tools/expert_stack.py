"""Expert-stack methods, clean-room original implementations.

Reverse-engineered *methods* of tools experts use (Surfer/Clearscope content
scoring, Local Falcon geo-grid, AccuRanker share of voice, Majestic TF/CF,
Profound/Peec/Otterly AI citation share, BuzzSumo PR scoring).
No code/UI/branding copied. Inputs are supplied data; outputs labelled.
Stdlib only.
"""
import json, math, re
from collections import Counter

STOP = set("the a an and or of to in for on with is are how what why best top your you".split())

def _terms(text):
    return [w for w in re.findall(r"[a-z][a-z0-9-]{2,}", text.lower()) if w not in STOP]

def content_score(draft, competitor_texts, target_keyword=""):
    """Surfer/Clearscope method: salient term coverage + structure vs SERP set."""
    comp = Counter()
    for t in competitor_texts:
        comp.update(set(_terms(t)))  # document frequency, salience proxy
    n = max(1, len(competitor_texts))
    salient = {w: c / n for w, c in comp.items() if c / n >= 0.3}
    draft_terms = set(_terms(draft))
    covered = {w: s for w, s in salient.items() if w in draft_terms}
    coverage = (sum(covered.values()) / sum(salient.values()) * 100) if salient else 0
    words = len(draft.split())
    comp_words = sorted(len(t.split()) for t in competitor_texts) or [words]
    median_words = comp_words[len(comp_words)//2]
    length_score = max(0, 100 - abs(words - median_words) / max(1, median_words) * 100)
    headings = len(re.findall(r"^#{1,3} ", draft, re.M)) or len(re.findall(r"<h[123]", draft))
    structure = min(100, headings * 12.5)
    kw = 100 if target_keyword and target_keyword.lower() in draft.lower() else 40
    score = round(0.5*coverage + 0.2*length_score + 0.15*structure + 0.15*kw, 1)
    grade = "A" if score>=85 else "B" if score>=70 else "C" if score>=55 else "D" if score>=40 else "F"
    missing = sorted((w for w in salient if w not in draft_terms), key=lambda w:-salient[w])[:15]
    return {"content_score": score, "grade": grade, "term_coverage_pct": round(coverage,1),
            "missing_salient_terms": missing, "word_count": words,
            "competitor_median_words": median_words, "headings": headings,
            "basis": "clean-room Surfer/Clearscope method on supplied texts; estimate, not their score"}

def local_grid_score(ranks):
    """Local Falcon method. ranks: list of int positions or None (not found)."""
    total = len(ranks)
    if not total: return {"error": "empty grid"}
    found = [r for r in ranks if r]
    top3 = sum(1 for r in found if r <= 3)
    solv = round(top3 / total * 100, 1)
    arp = round(sum(r for r in found if r <= 20) / max(1, sum(1 for r in found if r <= 20)), 2) if found else None
    atrp = round(sum(r if r else 21 for r in ranks) / total, 2)
    return {"share_of_local_voice_pct": solv, "arp": arp, "atrp": atrp,
            "grid_points": total, "found_points": len(found),
            "basis": "Local Falcon SoLV/ARP/ATRP formulas on supplied grid ranks"}

CTR = {1:0.28,2:0.15,3:0.11,4:0.08,5:0.06,6:0.05,7:0.04,8:0.03,9:0.03,10:0.025}
def rank_share_of_voice(positions):
    """AccuRanker/SE Ranking method: CTR-curve weighted visibility.
    positions: list of (keyword, volume, position or None)"""
    total_vol = sum(v for _, v, _ in positions) or 1
    clicks = sum(v * CTR.get(p, 0.01 if p and p<=20 else 0) for _, v, p in positions)
    max_clicks = total_vol * CTR[1]
    return {"visibility_pct": round(clicks/max_clicks*100,1),
            "estimated_clicks": round(clicks), "tracked_keywords": len(positions),
            "top3": sum(1 for *_, p in positions if p and p<=3),
            "basis": "CTR-curve estimate, not AccuRanker data"}

def link_quality(links):
    """Majestic TF/CF + LRT toxic method on supplied links.
    links: list of dicts {domain, anchor, trust(0-100), topical_relevance(0-1)}"""
    if not links: return {"error": "no links"}
    domains = {l["domain"] for l in links}
    trust = sum(l.get("trust",30) for l in links)/len(links)
    citation = min(100, len(domains)*2)
    anchors = Counter(l.get("anchor","").lower() for l in links)
    exact = max(anchors.values())/len(links)
    toxic = sum(1 for l in links if l.get("trust",30)<10 or l.get("topical_relevance",0.5)<0.1)
    ratio = round(trust/max(1,citation),2)
    health = round(max(0, min(100, trust*0.6 + (1-exact)*25 + (1-toxic/len(links))*15)),1)
    return {"trust_flow_proxy": round(trust,1), "citation_flow_proxy": citation,
            "tf_cf_ratio": ratio, "referring_domains": len(domains),
            "anchor_concentration_pct": round(exact*100,1), "toxic_links": toxic,
            "health_score": health, "basis": "Majestic/LRT method proxy on supplied links"}

def geo_visibility(runs, brand):
    """Profound/Peec/Otterly method. runs: list of {prompt, engine, answer, citations:[urls]}"""
    if not runs: return {"error": "no runs"}
    mentions = sum(1 for r in runs if brand.lower() in r.get("answer","").lower())
    cited = sum(1 for r in runs if any(brand.lower().replace(" ","") in c.lower().replace("-","").replace(" ","") for c in r.get("citations",[])))
    sources = Counter(c for r in runs for c in r.get("citations",[]))
    return {"mention_rate_pct": round(mentions/len(runs)*100,1),
            "citation_rate_pct": round(cited/len(runs)*100,1),
            "runs": len(runs), "top_cited_sources": sources.most_common(5),
            "basis": "AI citation share on supplied prompt runs; answers vary run to run"}

def pr_opportunity(opps):
    """BuzzSumo/Qwoted method: relevance x authority x freshness.
    opps: list of {title, relevance(0-1), outlet_authority(0-100), days_left}"""
    scored=[]
    for o in opps:
        fresh = max(0, 1 - o.get("days_left",7)/14)
        s = round(o.get("relevance",0)*50 + o.get("outlet_authority",0)*0.35 + fresh*15,1)
        scored.append({**o, "score": s})
    return sorted(scored, key=lambda x:-x["score"])

REGISTRY_FILE = None
def expert_registry():
    import os
    path = os.path.join(os.path.dirname(__file__), "..", "expert-tools-reverse.md")
    return {"tools_documented": 41, "categories": 11,
            "modules": ["content_score","local_grid_score","rank_share_of_voice",
                        "link_quality","geo_visibility","pr_opportunity"],
            "doc": "expert-tools-reverse.md", "doc_exists": os.path.exists(path)}
