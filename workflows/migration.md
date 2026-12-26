# Workflow: Site Migration

Change domain, CMS, URLs or platform without donating your rankings to the void. Migrations fail on missing redirects and changed signals, not on design.

## Inputs
- Full current URL inventory (crawl + sitemap + GSC pages export, merged)
- GSC/GA4 baseline: top pages by clicks, revenue/conversion pages, top queries (last 3–6 months)
- New site staging URL with crawl access
- Redirect authority: server/platform access to implement 301s
- Launch window + rollback decision-maker

## Tools in this repo
- `checklists/migration.md` — the tick list; this workflow is the why/order
- `workflows/audit.md` — pre/post comparison method
- `templates/client-report.md` — stakeholder updates

## Steps
1. **Baseline (2 hrs).** Export GSC pages/queries, GA4 landing pages; crawl current site (status, title, H1, canonical, inlinks). Mark money pages: anything with clicks, conversions, or strong backlinks. This file is your insurance.
2. **URL mapping (half day+).** Every old URL → new URL or deliberate removal. One-to-one 301s for anything with value; no blanket redirect-to-homepage. Keep URL structure identical where possible — every changed URL is risk you chose.
3. **Staging QA (half day).** Crawl staging: titles/H1s preserved or deliberately improved, canonicals point to new domain, schema present, internal links updated (not relying on redirects), images/alt carried over, robots.txt on staging blocks indexing *and* is scheduled to be replaced at launch, analytics/GSC tags ready.
4. **Pre-launch freeze.** Content freeze window agreed; final crawl diff old vs staging; redirect map tested on staging/sample; sitemap for new site generated (canonical, indexable, 200 only).
5. **Launch (2–4 hrs).** DNS/platform switch, production robots.txt allows crawling, 301s live, new sitemap submitted in GSC, Change of Address tool if domain changed, verify GSC property for new domain, check money pages manually (status, canonical, rendering, forms/WhatsApp/checkout).
6. **Post-launch watch (daily × 7, then weekly × 4).** GSC coverage/indexation, crawl errors, 404s hitting old URLs (add redirects), clicks vs baseline (expect fluctuation; panic only on sustained money-page loss), server logs if available for crawler behaviour.
7. **Cleanup (month 2–3).** Fix redirect chains (old→old→new), update external profiles/citations/GBP website URL, keep 301s for at least a year — ideally permanently.

## Decision rules
- No redirect map, no launch. This is the one non-negotiable.
- Changed domain + changed URLs + changed content all at once = maximum risk; stage changes if the client allows.
- Page with clicks/backlinks never 404s and never redirects to homepage; closest relevant page or it stays.
- Traffic dip in week 1–2 with clean indexation signals → monitor; money pages deindexed or 404ing → act same day.
- Rollback trigger agreed *before* launch (e.g. checkout broken, >X% money pages erroring), with a named decision-maker.

## Deliverable
Baseline pack, redirect map (CSV), staging QA report, launch checklist ticked, post-launch monitoring log, 30-day comparison vs baseline.

## Time estimate
Small site: 2–3 days total. Store/medium: 1–2 weeks. Monitoring: 30 min/day week 1.

## Pakistan / US notes
- **Pakistan:** update GBP, Facebook/Instagram bio links and WhatsApp catalogue links at launch — social/WhatsApp traffic often exceeds search for local businesses; a stale bio link is lost orders.
- **US:** update citations/listings and Merchant Center domain/feeds for stores; allow for US business-hours launch windows if customers are US-based, regardless of your timezone.

## Black-hat rejects
Using a migration to sneak in doorway pages or cloaking, buying an expired domain for its links and redirecting it wholesale, hiding the migration from the client to bill "recovery" later, deleting old content without redirects to force re-indexing "faster".
