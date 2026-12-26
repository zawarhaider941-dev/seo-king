# Workflow: Programmatic SEO

Generate many pages from structured data — only where each page answers a real, distinct query with data a human would find useful. Scale multiplies quality and garbage equally.

## Inputs
- Structured dataset you have rights to use (your catalogue, locations, listings, computed data) with fields per page
- Query pattern with proven demand (GSC, autocomplete, keyword data — labelled by source)
- Template page design + unique-value element per page (data, tool, map, price, availability)
- Indexation budget reality check: current indexed pages, crawl behaviour in GSC

## Tools in this repo
- `workflows/audit.md` — pre/post indexation checks
- `templates/content-brief.md` — template-page brief (one brief per page type)
- `templates/title-meta.md` — title/meta patterns with variables
- `workflows/ecommerce.md` — if pages are catalogue-driven

## Steps
1. **Demand proof (2 hrs).** Validate the query pattern on a sample: search the pattern for 10 variants; are results satisfying? Is there volume evidence or only hope? No proof → build 5 pages manually first, measure, then scale.
2. **Data quality gate (2 hrs).** Every field that will appear on pages checked for accuracy, freshness and rights. Missing data = page does not publish. Define minimum-data threshold per page (e.g. ≥5 real data points + unique element).
3. **Template design (half day).** One intent per page type; title/H1/meta patterns; body structure: direct answer/data first, explanation, related links (siblings, parent hub), conversion path. Write the template copy so variables slot into genuinely different sentences, not Mad-Libs keyword swaps.
4. **Internal linking architecture (2 hrs).** Hub pages link to children; children link to hub + relevant siblings; sitemap includes only published, indexable pages; depth ≤3 clicks for pages that matter. Orphan programmatic pages do not rank.
5. **Pilot batch (1 day).** Publish 20–50 pages, submit sitemap, watch GSC: indexed %, impressions, queries matched. Fix template/data issues before scaling.
6. **Scale in tranches.** 100–500 at a time with indexation checks between tranches. If indexed % collapses or crawled-not-indexed spikes, stop and fix quality — more pages will not help.
7. **Prune loop (quarterly).** Pages with zero impressions after a fair window (3–6 months) and no business value: improve data, merge, or remove + 301 to hub. Keep the index lean.

## Decision rules
- If swapping the variable (city/product/name) is the only difference between pages, they are doorway pages — do not publish.
- Unique data or a useful tool per page is mandatory; rewritten boilerplate at scale is spam at scale.
- Faceted/filter combinations are not programmatic SEO; default them out of the index (see `ecommerce.md`).
- Location pages only for places you genuinely serve with location-specific facts (staff, prices, photos, reviews) — not a city list.
- Thin pilot results kill the project cheaply; that is the pilot working, not failing.

## Deliverable
Query-pattern evidence sheet, dataset + data-quality rules, template brief, pilot results (indexed %, impressions), tranche plan, prune criteria.

## Time estimate
Pilot: 2–3 days. Scale: depends on data pipeline; budget equal time for QA as for generation.

## Pakistan / US notes
- **Pakistan:** city/area patterns (Multan, Lahore, Karachi + service) have real demand but thin competition — quality local data wins; Roman Urdu variants can be a distinct, genuinely useful page type, not a duplicate.
- **US:** zip/city patterns are saturated and policed; without unique data (pricing, availability, inventory) you will not index, let alone rank.

## Black-hat rejects
Doorway city pages, spun/AI-mass pages with no unique data, scraping competitor data to republish, auto-generated fake reviews/listings, cloaking programmatic pages, buying expired domains to host page farms.
