"""Rich Results Test method, clean-room: JSON-LD parse + eligibility map."""
import json, re, sys
ELIGIBLE={"Article":["headline","author","datePublished"],"Product":["name","offers"],
"LocalBusiness":["name","address"],"FAQPage":["mainEntity"],"BreadcrumbList":["itemListElement"],
"Organization":["name","url"],"Person":["name"],"Service":["name","provider"],
"Review":["author","reviewRating"],"Event":["name","startDate","location"]}
def validate(html):
    blocks=re.findall(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',html,re.S|re.I)
    out={"blocks":len(blocks),"types":[],"eligible":[],"errors":[]}
    for b in blocks:
        try: data=json.loads(b)
        except Exception as e:
            out["errors"].append(f"invalid_jsonld: {e}"); continue
        items=data if isinstance(data,list) else data.get("@graph",[data])
        for it in items:
            t=it.get("@type","")
            types=t if isinstance(t,list) else [t]
            for ty in types:
                out["types"].append(ty)
                if ty in ELIGIBLE:
                    missing=[f for f in ELIGIBLE[ty] if f not in it]
                    out["eligible"].append({"type":ty,"missing_required":missing,
                                            "rich_result_ready":not missing})
    out["basis"]="Google Rich Results eligibility rules, local validation"
    return out
if __name__=="__main__":
    print(json.dumps(validate(open(sys.argv[1],encoding="utf-8").read()),indent=1))
