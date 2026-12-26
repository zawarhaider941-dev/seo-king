#!/usr/bin/env python3
"""Local SEO checklist generator (GBP + website). Original, stdlib only.

Inspiration (concepts only): GBP audit checklists / GBP-Sphere check count.
No scraping, no Google account access: this generates the work list.
"""
import argparse, json, sys

# type -> (schema type, GBP primary category hint, service examples, proof assets)
BUSINESS_TYPES = {
    "dentist": ("Dentist", "Dentist", ["teeth whitening", "dental implants", "root canal", "braces"], ["before/after cases (consented)", "doctor credentials"]),
    "plumber": ("Plumber", "Plumber", ["emergency plumber", "drain cleaning", "water heater repair", "leak detection"], ["licence/insurance", "job photos"]),
    "hvac": ("HVACBusiness", "HVAC contractor", ["ac repair", "furnace installation", "duct cleaning"], ["licence", "warranty terms"]),
    "restaurant": ("Restaurant", "Restaurant", ["menu", "reservations", "private dining", "delivery"], ["menu photos", "chef story"]),
    "bakery": ("Bakery", "Bakery", ["custom cakes", "wedding cakes", "same-day pickup"], ["cake gallery", "flavours list"]),
    "lawyer": ("Attorney", "Law firm", ["free consultation", "practice areas", "case results"], ["bar credentials", "case results (compliant)"]),
    "salon": ("HairSalon", "Hair salon", ["haircut", "balayage", "bridal makeup"], ["stylist portfolios", "price list"]),
    "clinic": ("MedicalClinic", "Medical clinic", ["appointments", "specialists", "lab tests"], ["doctor profiles", "timings"]),
    "real-estate": ("RealEstateAgent", "Real estate agency", ["homes for sale", "property valuation", "rentals"], ["listings", "sold history"]),
    "web-designer": ("ProfessionalService", "Website designer", ["website design", "ecommerce development", "seo services"], ["portfolio case studies", "client reviews"]),
    "generic": ("LocalBusiness", "(most specific true category)", ["core services"], ["team photos", "reviews"]),
}


def build(business_type="generic", city="Your City", name="Your Business", areas=None):
    schema, category, services, proof = BUSINESS_TYPES.get(
        business_type.lower(), BUSINESS_TYPES["generic"])
    areas = areas or [city]
    sections = {
        "Google Business Profile": [
            ("P0", f"Primary category = '{category}' (most specific true category); add secondary categories only if real"),
            ("P0", f"Business name exactly as signage/legal — no keyword stuffing ('{name}', not '{name} Best {business_type} {city}')"),
            ("P0", "Address / service area correct; pin dropped on actual entrance; hide address if service-area business"),
            ("P0", "Phone = local number answered in hours; website link = location/service page, not just homepage if multi-location"),
            ("P0", "Hours incl. holidays + special hours; 'open now' accuracy is a ranking + trust factor"),
            ("P1", f"Services list filled with prices/descriptions: {', '.join(services)}"),
            ("P1", "Attributes set truthfully (wheelchair, payments, appointments, women-owned etc. only if true)"),
            ("P1", "Photos: exterior, interior, team, work — real photos, geotagged not required; add monthly"),
            ("P1", "Products/menu section if applicable with real prices"),
            ("P2", "GBP posts weekly (offer/event/update) with photo + CTA; Q&A seeded with real customer questions"),
            ("P2", "Messaging/booking link enabled and actually monitored"),
        ],
        "Website": [
            ("P0", f"Location page: '{business_type} in {city}' title/H1, unique content, embedded map, NAP matching GBP exactly"),
            ("P0", f"JSON-LD {schema} schema: name, address, geo, phone, openingHours, sameAs (GBP/socials) — only real data"),
            ("P0", "Click-to-call tel: links, contact form tested, mobile CWV passing (run cwv_parser.py)"),
            ("P1", "One service page per core service: " + ", ".join(f"'{s} {city}'" for s in services)),
            ("P1", "Service-area pages only where genuinely served + unique content per area: " + ", ".join(areas)),
            ("P1", "Proof assets on site: " + "; ".join(proof)),
            ("P2", "Local content: neighbourhood guides, local FAQs, community involvement (real, not spun)"),
            ("P2", "Internal links: homepage -> location -> services; descriptive anchors (run internal_link_graph.py)"),
        ],
        "Reviews": [
            ("P0", "Ask every happy customer at point of delight; QR/short link; never buy/incentivise reviews (policy ban risk)"),
            ("P1", "Reply to every review within 48h, specific not copy-paste; handle negatives offline, never argue"),
            ("P1", "Review velocity steady (a few/week beats 50 in a day); mention service+city naturally — never script keywords"),
        ],
        "Citations & consistency": [
            ("P0", "NAP (name/address/phone) byte-identical on GBP, website footer, schema, Facebook, directories"),
            ("P1", "Core citations: Google, Bing Places, Apple Maps, Facebook, Yelp/industry directory for the niche"),
            ("P2", "Fix duplicate/old listings; merge or remove, keep one canonical GBP per location"),
        ],
        "Measurement": [
            ("P0", "Search Console + GA4 installed; GBP performance (calls, directions, searches) reviewed monthly"),
            ("P1", "Track map-pack presence manually for top 5 service+city queries monthly; no rank guarantees to client"),
            ("P2", "Call tracking number only if it does not break NAP consistency (use GBP call history first)"),
        ],
    }
    items = [{"section": s, "priority": p, "task": t, "done": False}
             for s, rows in sections.items() for p, t in rows]
    return {"tool": "local_seo_checklist", "business": name, "type": business_type,
            "city": city, "schema_type": schema, "gbp_primary_category": category,
            "item_count": len(items), "items": items,
            "warning": "No fake reviews, no keyword-stuffed names, no fake locations — GBP suspension risk."}


def to_markdown(r):
    lines = [f"# Local SEO Checklist — {r['business']} ({r['type']}, {r['city']})", "",
             f"Schema: `{r['schema_type']}` · GBP primary category: {r['gbp_primary_category']} · {r['item_count']} items",
             f"> {r['warning']}", ""]
    current = None
    for item in r["items"]:
        if item["section"] != current:
            current = item["section"]
            lines += [f"## {current}", ""]
        lines.append(f"- [ ] **{item['priority']}** {item['task']}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Generate GBP + website local SEO checklist.")
    ap.add_argument("--type", default="generic", choices=sorted(BUSINESS_TYPES),
                    help="Business type")
    ap.add_argument("--city", default="Your City")
    ap.add_argument("--name", default="Your Business")
    ap.add_argument("--areas", default="", help="Comma-separated service areas")
    ap.add_argument("--format", choices=["json", "markdown", "both"], default="both")
    ap.add_argument("--out", help="Write output to this file")
    args = ap.parse_args(argv)
    result = build(args.type, args.city, args.name,
                   [a.strip() for a in args.areas.split(",") if a.strip()] or None)
    out = {"json": json.dumps(result, indent=2), "markdown": to_markdown(result),
           "both": to_markdown(result) + "\n```json\n" + json.dumps(result, indent=2) + "\n```\n"}[args.format]
    if args.out:
        open(args.out, "w", encoding="utf-8").write(out)
    else:
        print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
