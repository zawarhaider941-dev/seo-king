"""Screaming Frog method, clean-room: crawl a local site dir, report issues.
Stdlib only. Usage: python3 tools/site_crawler.py path/to/site"""
import os, re, sys, json
from collections import Counter, deque

def crawl(root):
    pages={}
    for dirpath,_,files in os.walk(root):
        for f in files:
            if f.endswith((".html",".htm")):
                p=os.path.relpath(os.path.join(dirpath,f),root)
                pages[p]=open(os.path.join(dirpath,f),encoding="utf-8",errors="ignore").read()
    issues=[]; edges={p:[] for p in pages}
    titles=Counter(); metas=Counter()
    for p,html in pages.items():
        t=re.search(r"<title>(.*?)</title>",html,re.S|re.I)
        title=t.group(1).strip() if t else ""
        titles[title]+=1
        if not title: issues.append({"page":p,"code":"title_missing","priority":"high"})
        elif len(title)>60: issues.append({"page":p,"code":"title_long","priority":"low"})
        m=re.search(r'name=["\']description["\'][^>]*content=["\']([^"\']*)',html,re.I)
        meta=m.group(1) if m else ""
        metas[meta]+=1
        if not meta: issues.append({"page":p,"code":"meta_missing","priority":"medium"})
        h1=len(re.findall(r"<h1[\s>]",html,re.I))
        if h1!=1: issues.append({"page":p,"code":f"h1_count_{h1}","priority":"medium"})
        if re.search(r'name=["\']robots["\'][^>]*noindex',html,re.I):
            issues.append({"page":p,"code":"noindex","priority":"high"})
        for href in re.findall(r'href=["\']([^"\']+)["\']',html):
            if href.startswith(("http","mailto:","tel:","#")): continue
            target=os.path.normpath(os.path.join(os.path.dirname(p),href.split("#")[0].split("?")[0]))
            if target in pages: edges[p].append(target)
            elif href.split("#")[0]: issues.append({"page":p,"code":"broken_internal_link","target":href,"priority":"high"})
        for img in re.findall(r"<img[^>]*>",html,re.I):
            if "alt=" not in img.lower(): issues.append({"page":p,"code":"img_alt_missing","priority":"low"})
    for title,c in titles.items():
        if title and c>1: issues.append({"page":"*","code":"duplicate_title","title":title,"priority":"medium"})
    # orphan + depth from index
    start="index.html" if "index.html" in pages else (next(iter(pages)) if pages else None)
    depth={}; 
    if start:
        dq=deque([(start,0)]); depth[start]=0
        while dq:
            cur,d=dq.popleft()
            for nxt in edges.get(cur,[]):
                if nxt not in depth: depth[nxt]=d+1; dq.append((nxt,d+1))
    orphans=[p for p in pages if p not in depth]
    for o in orphans: issues.append({"page":o,"code":"orphan","priority":"high"})
    prio={"high":0,"medium":1,"low":2}
    issues.sort(key=lambda i:prio[i["priority"]])
    return {"pages":len(pages),"issues":issues,"orphans":orphans,
            "depth":depth,"issue_counts":dict(Counter(i["code"] for i in issues)),
            "basis":"Screaming Frog crawl method on local files; live crawl roadmap"}

if __name__=="__main__":
    print(json.dumps(crawl(sys.argv[1] if len(sys.argv)>1 else "."),indent=1))
