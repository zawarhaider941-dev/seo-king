"""Innovation modules — Zawar ki list se aage, khud innovate kiye.
Clean-room original. Data honesty: supplied/live data par chalte hain,
missing par NO DATA, exact fake number nahi.
Implemented now (7):
1 content_decay_detector  2 keyword_cannibalization  3 topical_map_builder
4 broken_link + unlinked_mention  5 entity_eeat_audit
6 schema_generator  7 migration_redirect_mapper + hreflang_checker
Roadmap daily: opportunity alerts, SERP intent shift, AI Overview citation
checker, local grid proxy, review velocity, competitor change tracker,
digital PR finder, programmatic guardrails, log analyzer, CWV monitor,
indexation monitor. See INNOVATION.md.
"""
import re
from collections import Counter, defaultdict

def content_decay(series):
    """series: [(month, clicks)] GSC export. Decay = sustained drop."""
    if len(series)<3: return {"badge":"NO DATA","note":"kam az kam 3 month GSC data chahiye"}
    clicks=[c for _,c in series]
    peak=max(clicks); latest=clicks[-1]
    drop=round((peak-latest)/peak*100,1) if peak else 0
    trend="decaying" if drop>=30 else "watch" if drop>=15 else "stable/growing"
    return {"badge":"LIVE REAL","source":"supplied GSC series","peak":peak,"latest":latest,
            "drop_from_peak_pct":drop,"status":trend,
            "action":"refresh content, internal links, SERP intent recheck" if trend=="decaying" else "monitor"}

def keyword_cannibalization(rows):
    """rows: GSC [{query,page,clicks,position}] same query multiple pages."""
    by=defaultdict(list)
    for r in rows: by[r["query"].lower()].append(r)
    issues=[]
    for q,pages in by.items():
        uniq={p["page"] for p in pages}
        if len(uniq)>1:
            pages_sorted=sorted(pages,key=lambda p:p.get("position",99))
            issues.append({"query":q,"pages":sorted(uniq),
                           "winner":pages_sorted[0]["page"],
                           "fix":"ek page rakho, dusre ko merge/301 ya intent alag karo"})
    return {"badge":"LIVE REAL" if rows else "NO DATA","cannibalized_queries":len(issues),"issues":issues}

def topical_map(seed, keywords):
    """Cluster keywords into pillar/cluster by shared modifier (intent/topic)."""
    clusters=defaultdict(list)
    for kw in keywords:
        low=kw.lower()
        if any(w in low for w in ["cost","price","near me","hire","buy","best"]): c="money"
        elif low.startswith(("how","what","why")): c="guide"
        elif any(w in low for w in ["vs","alternative","review"]): c="compare"
        else: c="core"
        clusters[c].append(kw)
    return {"pillar":seed,"clusters":dict(clusters),
            "internal_link_rule":"pillar <-> har cluster, cluster <-> related cluster",
            "badge":"RULE based clustering on supplied keywords"}

def broken_link_finder(pages):
    """pages: {url: html} supplied crawl. Broken internal targets."""
    known=set(pages); broken=[]
    for url,html in pages.items():
        for href in re.findall(r'href=["\']([^"\']+)["\']',html):
            if href.startswith(("http","mailto:","#")): continue
            target=href.split("#")[0].split("?")[0]
            if target and target not in known:
                broken.append({"from":url,"to":target})
    return {"badge":"LIVE REAL" if pages else "NO DATA","broken":broken,"count":len(broken)}

def unlinked_mentions(brand, texts):
    """texts: [{url,text,has_link}] brand mention without link = PR opportunity."""
    opps=[t["url"] for t in texts if brand.lower() in t.get("text","").lower() and not t.get("has_link")]
    return {"badge":"LIVE REAL" if texts else "NO DATA","brand":brand,
            "unlinked_mention_urls":opps,"action":"polite email: mention ko link kar dein"}

def entity_eeat_audit(html, author_name=""):
    checks={
     "author_named": bool(author_name and author_name.lower() in html.lower()),
     "about_page_link": bool(re.search(r'href=["\'][^"\']*about',html,re.I)),
     "contact_link": bool(re.search(r'href=["\'][^"\']*contact',html,re.I)),
     "person_schema": '"Person"' in html or "'Person'" in html,
     "org_schema": "Organization" in html,
     "same_as_links": "sameAs" in html,
     "date_published": "datePublished" in html,
     "real_price_shown": bool(re.search(r'(\$|Rs\.?|PKR)\s?\d',html)),
    }
    score=round(sum(checks.values())/len(checks)*100)
    return {"badge":"LIVE REAL","source":"supplied homepage HTML","checks":checks,
            "eeat_score_band":f"{max(0,score-10)}–{min(100,score+10)}/100",
            "missing":[k for k,v in checks.items() if not v]}

def schema_generator(kind, data):
    """Generate JSON-LD from real supplied data only. Fake review nahi."""
    import json
    templates={
     "Person":{"@context":"https://schema.org","@type":"Person","name":data.get("name"),
               "jobTitle":data.get("jobTitle"),"url":data.get("url"),"sameAs":data.get("sameAs",[])},
     "LocalBusiness":{"@context":"https://schema.org","@type":"ProfessionalService",
               "name":data.get("name"),"url":data.get("url"),"telephone":data.get("telephone"),
               "areaServed":data.get("areaServed"),"priceRange":data.get("priceRange")},
     "Service":{"@context":"https://schema.org","@type":"Service","name":data.get("name"),
               "provider":{"@type":"Person","name":data.get("provider")},"areaServed":data.get("areaServed")},
     "FAQPage":{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
               {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}}
               for q,a in data.get("faqs",[])]},
    }
    if kind not in templates: return {"badge":"NO DATA","note":f"unknown type {kind}"}
    obj={k:v for k,v in templates[kind].items() if v not in (None,"",[])}
    return {"json_ld":json.dumps(obj,indent=1),"note":"sirf asal data dalo, fake review/rating kabhi nahi"}

def hreflang_checker(html):
    tags=re.findall(r'hreflang=["\']([^"\']+)["\'][^>]*href=["\']([^"\']+)',html,re.I)
    langs=[t[0] for t in tags]
    issues=[]
    if tags and "x-default" not in langs: issues.append("x-default missing")
    if len(langs)!=len(set(langs)): issues.append("duplicate hreflang")
    return {"badge":"LIVE REAL" if html else "NO DATA","tags":tags,"issues":issues,
            "note":"geo service pages par hreflang mat lagao, woh language alternate nahi"}

def migration_redirect_mapper(old_urls, new_urls):
    """1:1 single-hop 301 map by slug similarity. Unmatched flagged, guess nahi."""
    def slug(u): return re.sub(r'[^a-z0-9]','',u.lower().split('/')[-1].replace('.html',''))
    new_by={slug(u):u for u in new_urls}; mapping=[]; unmatched=[]
    for old in old_urls:
        if slug(old) in new_by: mapping.append({"from":old,"to":new_by[slug(old)],"type":301})
        else: unmatched.append(old)
    return {"mapping":mapping,"unmatched":unmatched,
            "rule":"single-hop 301, chain nahi, unmatched ko manually decide karo"}
