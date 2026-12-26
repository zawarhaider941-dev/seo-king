"""Site Analyzer + Backlink Analyzer. Clean-room, data honesty v3.

Sach pehle:
- Search Console sirf owner ki verified site ka data deta hai. Dusri site ka
  GSC kisi ko nahi mil sakta, jo tool de woh jhoot hai.
- Dusri site ki traffic/backlinks exact kisi ke paas nahi: Ahrefs/SEMrush bhi
  apne index se estimate dete hain. Hamara jawab RANGE ESTIMATE hoga.
- Apni site: GSC CSV import = LIVE REAL clicks/impressions/linking sites.
"""
import re, urllib.parse
from honesty import live_real, range_estimate, no_data

MONETIZATION_SIGNALS = {
 "AdSense": ["adsbygoogle","pagead2.googlesyndication","ca-pub-"],
 "Ezoic": ["ezoic","ezstandalone"],
 "Mediavine": ["mediavine"],
 "AdThrive/Raptive": ["adthrive","raptive"],
 "Amazon affiliate": ["amazon.","amzn.to","tag="],
 "Affiliate network": ["shareasale","impact.com","awin","cj.com","clickbank"],
 "Shopify": ["cdn.shopify.com","myshopify.com","Shopify.theme"],
 "WooCommerce": ["wp-content/plugins/woocommerce","woocommerce.min.js","wc-ajax"],
 "Stripe": ["js.stripe.com","checkout.stripe.com"],
 "PayPal": ["paypal.com/sdk","paypalobjects"],
 "Donation": ["buymeacoffee","ko-fi.com","patreon.com"],
 "Google Analytics": ["gtag(","googletagmanager.com/gtag"],
}
RPM_BANDS = {  # USD per 1000 pageviews, wide honest bands by niche/geo
 ("finance","US"):(15,60),("tech","US"):(8,35),("health","US"):(10,40),
 ("general","US"):(3,18),("general","PK"):(0.3,2.5),("tech","PK"):(0.5,4),
 ("finance","PK"):(1,6),("health","PK"):(0.5,3)}

def detect_monetization(html, ads_txt=""):
    found=[]
    low=(html or "").lower(); ads=(ads_txt or "").lower()
    for name,marks in MONETIZATION_SIGNALS.items():
        if any(m.lower() in low for m in marks): found.append(name)
    if "google.com" in ads and "pub-" in ads and "AdSense" not in found:
        found.append("AdSense (ads.txt)")
    sellers=len([l for l in ads.splitlines() if "," in l and not l.startswith("#")]) if ads else 0
    return {"monetized": bool(found), "signals": found,
            "ads_txt_sellers": sellers,
            "badge":"LIVE REAL" if html else "NO DATA",
            "basis":"homepage HTML + ads.txt live fetch signals"}

def traffic_range(sitemap_urls=None, gsc=None):
    """Own site GSC = real. Public = wide range from sitemap size proxy."""
    if gsc and gsc.get("total_clicks") is not None:
        return {"badge":"LIVE REAL","source":"Search Console CSV (own verified site)",
                "monthly_clicks":gsc["total_clicks"],"monthly_impressions":gsc.get("total_impressions"),
                "note":"ye asal hai, sirf owner ko milta hai"}
    if not sitemap_urls:
        return no_data("sitemap/GSC missing")
    # crude page-count proxy, deliberately very wide
    lo=max(10,int(sitemap_urls*2)); hi=int(sitemap_urls*400)
    return range_estimate(lo,hi,f"sitemap {sitemap_urls} URLs proxy, asal traffic nahi; "
                          "exact sirf owner GSC/GA4 ya paid index estimate","low"," visits/mo")

def earning_range(traffic, niche="general", geo="US", monetized=False):
    if not monetized:
        return {"badge":"NO DATA","display":"Monetization signal nahi mila, earning $0 claim nahi kar sakte",
                "note":"ads/affiliate/shop signal missing"}
    rpm=RPM_BANDS.get((niche,geo),RPM_BANDS[("general",geo if geo in("US","PK") else "US")])
    if traffic.get("badge")=="LIVE REAL":
        clicks=traffic["monthly_clicks"]
        return range_estimate(round(clicks/1000*rpm[0],2),round(clicks/1000*rpm[1],2),
                              f"GSC clicks x RPM band {rpm} {niche}/{geo}, pageviews clicks se zyada hote hain","medium"," USD/mo")
    if traffic.get("range"):
        lo,hi=traffic["range"]
        return range_estimate(round(lo/1000*rpm[0],2),round(hi/1000*rpm[1],2),
                              f"traffic range x RPM band {rpm} {niche}/{geo}","low"," USD/mo")
    return no_data("traffic missing")

def analyze_site(url, html=None, ads_txt="", sitemap_urls=None, gsc=None, niche="general", geo="US"):
    mon=detect_monetization(html or "", ads_txt)
    traf=traffic_range(sitemap_urls, gsc)
    earn=earning_range(traf,niche,geo,mon["monetized"])
    return {"url":url,"monetization":mon,"traffic":traf,"earning":earn,
            "gsc_rule":"Search Console sirf owner verified site ka. Dusri site ka GSC nahi mil sakta."}

# ---- Backlink Analyzer ----
def gsc_links_import(path):
    """GSC Links export CSV: real top linking sites/pages (own site only)."""
    import csv
    rows=[]
    with open(path,encoding="utf-8-sig") as f:
        for r in csv.DictReader(f): rows.append(r)
    parsed=[]
    for r in rows:
        vals=list(r.values())
        site=r.get("Site") or r.get("Linking site") or (vals[0] if vals else "")
        count=None
        for k,v in r.items():
            if "link" in k.lower() or "count" in k.lower() or "pages" in k.lower():
                try: count=int(str(v).replace(",",""))
                except Exception: pass
        parsed.append({"linking_site":site,"links":count})
    domains={p["linking_site"] for p in parsed if p["linking_site"]}
    return {"badge":"LIVE REAL","source":"Search Console Links export (own verified site)",
            "referring_domains":len(domains),"top_linking_sites":parsed[:20],
            "total_links":sum(p["links"] or 0 for p in parsed)}

def backlink_range(commoncrawl_captures=None, github_mentions=None, directory_count=None):
    signals=[s for s in [commoncrawl_captures,github_mentions,directory_count] if s is not None]
    if not signals: return no_data("Common Crawl/GitHub/directory signals missing")
    base=sum(signals)
    return range_estimate(max(1,int(base*0.2)),int(base*5)+10,
        "Common Crawl/GitHub/directory proxy, exact backlink count paid index (Ahrefs) bhi estimate hai","low"," referring domains")

def referral_traffic_range(referring_domains_range, avg_authority=30):
    if not referring_domains_range or not referring_domains_range.get("range"):
        return no_data("referring domains missing")
    lo,hi=referring_domains_range["range"]
    # most referring domains send ~0 clicks; few send real traffic. Wide band.
    return range_estimate(round(lo*0.1),round(hi*max(2,avg_authority/3)),
        "referral estimate: zyada tar backlinks 0 click bhejte hain, asal sirf GA4 owner data","low"," visits/mo")

def anchor_analysis(links):
    """links: [{anchor, rel}] supplied/fetched. dofollow share real from data."""
    if not links: return no_data("anchor data missing")
    from collections import Counter
    anchors=Counter((l.get("anchor") or "").lower() for l in links)
    dofollow=sum(1 for l in links if "nofollow" not in (l.get("rel") or ""))
    return {"badge":"LIVE REAL","source":"supplied/fetched link data","total":len(links),
            "dofollow_pct":round(dofollow/len(links)*100,1),
            "top_anchors":anchors.most_common(10),
            "exact_match_concentration_pct":round(max(anchors.values())/len(links)*100,1)}
