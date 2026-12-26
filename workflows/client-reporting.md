# Workflow: Client Reporting

A monthly report a busy owner reads in 3 minutes: what changed, what you did, what happens next — numbers from source, no vanity metrics, no invented attribution.

## Inputs
- GSC (clicks, impressions, CTR, position, top pages/queries) — same date range each month, compared to previous period and, once available, same month last year
- GA4 conversions/leads if set up; GBP Insights for local; store revenue pages for ecommerce
- Work log: what you actually shipped this month (pages, fixes, posts, reviews replied)
- Owner-logged offline numbers where relevant (WhatsApp enquiries, calls) — labelled as owner-logged

## Tools in this repo
- `templates/client-report.md` — fill it, do not freestyle
- `workflows/audit.md` — quarterly deeper check feeding the report
- `workflows/ai-search-geo.md` — citation log section if in scope

## Steps
1. **Pull numbers (30 min).** Same sources, same ranges, same definitions every month. Screenshot/export evidence kept on file. Note data caveats (GSC delay, sampling, tracking gaps) in one line.
2. **Interpret before formatting (20 min).** Three questions: What moved? Why (your work, seasonality, algorithm, competitor, tracking change)? What will you do about it? A number without a so-what does not go in.
3. **Wins, honestly (10 min).** Money-page clicks, calls/directions, enquiries, revenue pages. Separate potential (impressions, positions) from actual (clicks, calls, orders). Never present impressions as customers.
4. **Work done (10 min).** Shipped items with URLs. If a month was maintenance/blocked, say so and name the blocker (waiting on owner photos, verification, access).
5. **Problems + fixes (10 min).** Drops named plainly with diagnosis and fix plan. Hiding a drop destroys trust faster than the drop.
6. **Next month (10 min).** 3–5 specific actions with expected effect stated as a hypothesis, not a promise. Include anything needed from the owner, batched into one list.
7. **Send + 15-min call offer.** Report first, call to walk through. Log owner decisions in the work log.

## Decision rules
- Metric definitions never change silently; if a definition/tool changes, restate the baseline and say why.
- Rankings reported as query sets with positions from GSC (average position, labelled as average), not cherry-picked #1 screenshots.
- Attribution: "calls rose after GBP photos + review system launched" is honest; "SEO generated PKR X revenue" needs tracked evidence or it is not claimed.
- Bad month + clear plan retains clients; inflated month + discovered exaggeration loses them.
- Report goes out on schedule even when numbers are flat — silence reads as absence.

## Deliverable
One report per client per month from `templates/client-report.md`, evidence exports filed, owner action list, updated work log.

## Time estimate
45–90 min per client per month once templates/baselines exist. First report: half day (baseline setup).

## Pakistan / US notes
- **Pakistan:** report in plain English or Roman Urdu mix the owner actually reads; lead with calls/WhatsApp enquiries, not impressions. Owner-logged WhatsApp numbers are legitimate if labelled. PKR figures only from owner/store records.
- **US:** expect GA4/CRM attribution questions; define lead quality with the client; report by location/service line for multi-location or trade businesses.

## Black-hat rejects
Fake traffic screenshots, bought "ranking reports" with cherry-picked keywords, presenting third-party DA/DR growth as business results, hiding penalties/drops, billing for work not shipped, guaranteeing next month's numbers to renew a contract.
