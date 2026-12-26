"""Data honesty v3. Zawar rule: tool kabhi estimated ya galat data exact
number bana kar na de. Har metric teen halaton mein se ek:
LIVE REAL (source + timestamp), RANGE ESTIMATE (band + confidence),
NO DATA (missing, number nahi).
Volume/KD/CPC free mein exact mumkin nahi: paid tools ke paas clickstream
panel + Google Ads data hai. Is liye ye hamesha range band mein ayenge,
jab tak asal source (Search Console apni site, Ads account) na ho.
"""
from datetime import datetime, timezone

def _now(): return datetime.now(timezone.utc).isoformat(timespec="seconds")

def live_real(value, source, unit=""):
    if value is None: return no_data(source)
    return {"badge":"LIVE REAL","value":value,"unit":unit,"source":source,"timestamp":_now()}

def range_estimate(low, high, basis, confidence="low", unit=""):
    if low is None or high is None: return no_data(basis)
    lo,hi=sorted([low,high])
    return {"badge":"RANGE ESTIMATE","range":[lo,hi],"unit":unit,
            "display":f"{lo:g}–{hi:g}{unit}","basis":basis,"confidence":confidence}

def no_data(source=""):
    return {"badge":"NO DATA","value":None,"display":"NO DATA",
            "source":source,"note":"number nahi banaya gaya, source missing hai"}

def volume_band(demand_score, live_suggest_count=None):
    """Exact volume kabhi nahi. Demand score se wide band, confidence low."""
    if demand_score is None: return no_data("demand signal")
    bands=[(25,0,100),(45,100,1000),(65,1000,10000),(85,10000,100000),(101,100000,1000000)]
    for cap,lo,hi in bands:
        if demand_score<cap:
            conf="medium" if live_suggest_count else "low"
            return range_estimate(lo,hi,"suggest breadth proxy, Google Ads volume nahi",conf,"/mo")
    return no_data("demand")

def kd_band(kd_estimate):
    if kd_estimate is None: return no_data("KD signals")
    width=15
    return range_estimate(max(0,kd_estimate-width),min(100,kd_estimate+width),
                          "SERP authority proxy, Ahrefs/SEMrush KD nahi","low","%")

def cpc_band(cpc_estimate):
    if cpc_estimate is None: return no_data("CPC signals")
    return range_estimate(round(cpc_estimate*0.4,2),round(cpc_estimate*2.2,2),
                          "buyer-intent proxy, Google Ads CPC nahi","low"," USD")

def score_band(score, confidence="low"):
    if score is None: return no_data("score inputs")
    width={"high":6,"medium":10,"low":16}.get(confidence,16)
    return range_estimate(max(0,score-width),min(100,score+width),
                          "model score, ranking guarantee nahi",confidence,"/100")

def audit_metric(m):
    """Guard: exact volume/KD/CPC claim reject."""
    if m.get("badge")=="LIVE REAL" and not m.get("source"): return False
    if m.get("badge")=="RANGE ESTIMATE" and "range" not in m: return False
    if m.get("badge")=="NO DATA" and m.get("value") is not None: return False
    return True
