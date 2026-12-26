# Roadmap — the never-stop loop

seo-king is not a finished document; it is a loop. SEO platforms change rules several times a year, so a static playbook rots. This file defines how the repo keeps improving without waiting for a big rewrite.

## The loop (run every iteration)

1. **Observe** — One real signal per iteration: a Search Console anomaly on a client site, a Google/Shopify/YouTube doc change, a workflow step that took twice its estimate, a client question the templates could not answer.
2. **Verify** — Check the signal against the primary source (official doc, own crawl, own GSC data). Practitioner posts and guru threads are leads, never proof. If it cannot be verified, log it as `unverified` and do not change a workflow on its strength.
3. **Decide** — One of: fix a workflow step, add a decision rule, retire a tactic, add a template field, or explicitly reject the idea with a reason (rejections go in the workflow's black-hat/hype list so they are not re-litigated).
4. **Ship small** — One change, one commit, changelog line. Never batch ten untested changes into a workflow a client depends on.
5. **Measure** — Next time the workflow runs, compare against its time estimate and deliverable definition. If the change did not help, revert it and record why.
6. **Repeat** — Cadence: one iteration per client delivery, plus a scheduled monthly pass over official-doc changelogs (Search Central, GBP, Shopify, YouTube) even in quiet months.

### Loop guardrails
- No tactic enters a workflow because it is trending; it enters because it is documented or measured.
- No workflow may promise rankings, traffic or revenue. Estimates are labelled estimates.
- Every retired tactic stays listed as rejected with its reason — institutional memory beats rediscovering a penalty.
- Templates never gain a field that invites inventing facts.

## v2 backlog (ordered by client value)

1. **Python audit script** — crawl → `issues.csv` (status, title/meta, canonical, H1, schema presence, orphan/deep pages), joining a manual GSC export. Zero-budget, runs on an old laptop.
2. **Search Console API puller** — pages/queries export without manual CSV wrangling; quota-aware.
3. **Schema validator script** — parse JSON-LD per URL, flag missing required fields per type, diff NAP against a GBP input sheet.
4. **Roman Urdu keyword starters** — per-niche query patterns (dentist, salon, electronics, restaurant, boutique) with intent labels; expand from real GSC data only.
5. **US service-area local variant** — plumber/HVAC/cleaner GBP without a storefront, review velocity, citation basics.
6. **Worked examples** — one anonymised audit, one GBP launch, one Shopify launch, end to end with real numbers.
7. **Bilingual page guidance** — English + Roman Urdu FAQ blocks, hreflang only when true language versions exist.
8. **Internal-link graph helper** — inlink counts, depth from home, money-page link deficits from the audit crawl.
9. **AI-visibility tracker (manual)** — fixed prompt set per client, monthly citation log for AI Overviews/ChatGPT/Perplexity; no fake "GEO score".
10. **LICENSE file + contributing note** — machine-readable MIT, how to propose a workflow change with evidence.

## Later / maybe
- Log-file analysis workflow (only when a client is large enough for crawl budget to matter).
- International/hreflang workflow (only with a real multi-country client).
- Paid-data add-on guide (what to buy first, and only when revenue justifies it).
