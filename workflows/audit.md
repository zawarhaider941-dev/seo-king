# Workflow: SEO Audit

Find what is actually blocking a site — indexation first, cosmetics last — and hand over a prioritised fix list with evidence per issue.

## Inputs
- Live site URL + CMS/platform (WordPress, Shopify, static, React/Next)
- Search Console access (client-verified property) or a manual export; GA4 if available
- Business facts sheet: services/products, service area, contact details as the owner confirms them
- Competitor names the client actually loses work to (max 3)
- Access level: read-only advice, or you can edit? (changes what you promise)

## Tools in this repo
- `checklists/technical-audit.md` — tick as you go
- `templates/title-meta.md` — for the rewrite list
- `templates/schema-localbusiness.json` / `schema-person.json` — schema gap fixes
- `templates/client-report.md` — audit summary format

Free external tools: Search Console, PageSpeed Insights, Rich Results Test, Schema Markup Validator, an open-source crawler (e.g. advertools/pyseoanalyzer-style Python crawl, or Screaming Frog free tier ≤500 URLs), lychee/linkinator for broken links.

## Steps
1. **Indexation gate (30 min).** GSC → Pages report: indexed vs excluded reasons. Check `robots.txt` (blocked money paths? sitemap line present?), sitemap (only canonical, indexable, 200 URLs?), canonicals (self-referencing on money pages?), `noindex` accidents, http→https and www/non-www single-hop redirects. A page Google cannot index has no other SEO problem worth fixing first.
2. **Crawl (30–60 min).** Full crawl export: status, title, meta description, H1, canonical, meta robots, word count, internal inlinks, depth from home, images missing alt. Flag: 4xx/5xx, redirect chains, missing/duplicate titles, missing/multiple H1, canonical ≠ self, thin pages (flag, not verdict), orphans (in sitemap, zero inlinks), money pages deeper than 3 clicks.
3. **Intent map (45 min).** One intent per URL. List every money page and the query class it should win; find cannibalisation (two pages, same intent) and gaps (service sold, no page). Check titles against intent, not keywords alone.
4. **Schema pass (30 min).** Extract JSON-LD on home, service/product, contact, article templates. Required fields per type present? Facts match the page and GBP exactly? Remove self-serving `aggregateRating` and any markup for content not visible on the page.
5. **Performance sample (30 min).** PageSpeed Insights on 4–5 templates (home, category/service, product, article, contact), mobile first. Record field Core Web Vitals separately from lab score — never sell a lab score as a ranking factor. Note LCP image weight, CLS sources, render-blocking bloat.
6. **Internal links (30 min).** From crawl data: inlink count per money page, orphan clusters, anchor-text variety. Every money page should be reachable in ≤3 clicks with descriptive anchors from relevant pages.
7. **GSC join (30 min).** Pages export × crawl: high impressions + low CTR → title/meta rewrite list; position 4–15 → internal-link + content push list; indexed, zero impressions → intent or quality problem; clicks on unexpected queries → content opportunity.
8. **Local/entity check (20 min, if local).** GBP exists? Name/address/phone identical across GBP, site, schema, socials? `sameAs` profiles linked? Reviews present and replied to?
9. **Write the deliverable (60 min).** P0 (indexation, broken money pages) → P1 (titles, canonical, schema, cannibalisation) → P2 (internal links, performance, polish). Every issue: URL, evidence value, fix, owner (you/client/dev).

## Decision rules
- Not indexed → fix indexation before any content or link work. No exceptions.
- Two pages, one intent → merge into the stronger (links/clicks), 301 the weaker, unless intents genuinely differ (informational vs transactional).
- Thin page with clicks → expand; thin page, no impressions in 6 months, no business value → merge or remove with 301. Never mass-delete on word count alone.
- Lab performance poor but field CWV passing → deprioritise; field failing → fix the specific metric, not "speed" in general.
- No GSC access → audit still runs, but every traffic claim is marked unverified and getting access becomes P0 action #1.

## Deliverable
`audit.md` (or PDF): one-line verdict, scores per area, findings table (severity/URL/evidence/fix), keyword-intent map, paste-ready title/meta rewrites for money pages, unverified list. Plus `issues.csv` if crawled programmatically.

## Time estimate
Small site (≤100 pages): 4–6 hours. Store/medium (≤2,000 URLs): 1–2 days. Migration-scale: see `migration.md`.

## Pakistan / US notes
- **Pakistan:** assume mobile-first, mid-range Android, variable connections — weight and image size matter more than in lab conditions. WhatsApp click-to-chat is a conversion path; audit it like a checkout button. Roman Urdu queries appear in GSC — map them, do not "correct" them away.
- **US:** review volume and GBP prominence weigh heavier; accessibility and ADA basics get asked about; competitor sets are usually stronger on content depth — benchmark honestly before promising timelines.

## Black-hat rejects
Buying backlink packages to "fix authority"; doorway/geo pages with swapped city names; cloaking or hidden text; fake schema ratings; guaranteeing positions or traffic in the audit to win the contract; reporting third-party "DA/DR" as a Google metric.
