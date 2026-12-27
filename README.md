# seo-king

Original, zero-budget SEO operating system for a small Pakistan-based freelancer/agency serving local (Multan/Pakistan) and US clients. Workflows, templates and checklists you can run with free tools — no paid suite required, no guaranteed-ranking promises, no black-hat shortcuts.

## What / Why

Most SEO advice fails a small operator in two ways: it assumes a $100+/month tool stack, or it sells tactics that risk a client's account. seo-king fixes both:

- **Evidence first.** Every workflow starts from what Google, Shopify, YouTube and TikTok document officially, then adds practitioner judgement — labelled as judgement, not fact.
- **Free-tool native.** Search Console, GA4, PageSpeed Insights, Rich Results Test, and open-source crawlers carry the load. Paid data (keyword volume, backlink indexes) is flagged where it genuinely cannot be replaced for free.
- **Two markets, honestly separated.** Pakistan local search (WhatsApp-first contact, Roman Urdu queries, mobile-heavy, price-anchored) behaves differently from US search (card checkout, English long-tail, review volume). Each workflow has explicit Pakistan / US notes instead of one-size advice.
- **Deliverable per workflow.** You finish with a client-ready artifact — an issues sheet, a launch pack, a report — not a pile of screenshots.

## Structure

```
seo-king/
├── README.md                  <- you are here
├── CHANGELOG.md               <- version history (v1 now)
├── ROADMAP.md                 <- never-stop improvement loop + v2 plan
├── workflows/                 <- step-by-step operating procedures
│   ├── audit.md               <- full technical + on-page audit
│   ├── local-seo.md           <- Google Business Profile + local pages
│   ├── ecommerce.md           <- Shopify / store SEO
│   ├── youtube.md             <- YouTube + TikTok search SEO
│   ├── ai-search-geo.md       <- AI Overviews / ChatGPT / Perplexity visibility
│   ├── programmatic.md        <- data-driven pages at scale, safely
│   ├── migration.md           <- domain / CMS / URL migrations without traffic loss
│   └── client-reporting.md    <- monthly reporting clients actually read
├── templates/                 <- fill-in artifacts
│   ├── title-meta.md
│   ├── content-brief.md
│   ├── schema-localbusiness.json
│   ├── schema-person.json
│   ├── client-report.md
│   ├── outreach-digital-pr.md
│   └── review-ask-roman-urdu.md
└── checklists/                <- tick-box launch / QA lists
    ├── technical-audit.md
    ├── gbp-launch.md
    ├── shopify-launch.md
    ├── youtube-upload.md
    └── migration.md
```

## Quickstart

1. **New client site?** Run `workflows/audit.md` with `checklists/technical-audit.md`. Output: prioritised issues sheet (P0 indexation → P1 metadata/schema → P2 internal links/performance).
2. **Local business (clinic, salon, shop)?** Run `workflows/local-seo.md` + `checklists/gbp-launch.md`, paste `templates/schema-localbusiness.json` with verified facts only, hand the owner `templates/review-ask-roman-urdu.md`.
3. **Shopify store?** `workflows/ecommerce.md` + `checklists/shopify-launch.md`.
4. **Video channel?** `workflows/youtube.md` + `checklists/youtube-upload.md` before every upload.
5. **Writing a page?** Brief it first with `templates/content-brief.md`, title it with `templates/title-meta.md`.
6. **Month end?** `workflows/client-reporting.md` + `templates/client-report.md` — numbers, actions, next month. No vanity metrics.

Rule that overrides everything: **never invent a fact to fill a template.** Unknown hours, prices, qualifications, ratings or addresses stay blank or marked `[VERIFY]` until the owner confirms them.

## Push to GitHub

The GitHub integration available to the author cannot create repositories, so the repo owner creates it manually — no token is asked for or needed here.

1. On github.com, create a new empty repository named `seo-king` (no README/license auto-init, to avoid a merge conflict).
2. Then, from this folder:

```bash
cd ~/workspace/seo-king
git init
git add .
git commit -m "seo-king v1: workflows, templates, checklists"
git branch -M main
git remote add origin https://github.com/<your-username>/seo-king.git
git push -u origin main
```

Replace `<your-username>` with your own GitHub username. If `git init` was already run, skip it and start from `git add .`.

## License

MIT. All content in this repo is original work written for seo-king. Use it, adapt it for clients, ship it in your own products — keep the copyright/license notice. See `LICENSE` note in CHANGELOG v1; add a standard MIT `LICENSE` file with your name/year before publishing if you want the grant machine-readable.

## Roadmap (v2 highlights)

Full loop in `ROADMAP.md`. Next: Python audit script (crawl → issues.csv), Search Console API puller, schema validator script, Roman Urdu keyword starter lists per niche, US local (service-area business) variant, Urdu/English bilingual page guidance, and worked examples from real (anonymised) audits.

## Changelog

See `CHANGELOG.md`. Current: **v1.0.0** — 8 workflows, 7 templates, 5 checklists.

## Tools (`tools/`)

Original clean-room Python tools, **stdlib only** — no pip installs, no API
keys. Every tool: `--help`, `--format json|markdown|both` (keyword_cluster
also `csv`), `--out FILE`. Sample outputs in `examples/`, including live
runs on https://zawar.me (meta/schema 88/100, GEO readiness 90/100,
sitemap+robots 100/100, 2026-12-26).

| Tool | What it does | Example |
|---|---|---|
| `tools/meta_schema_auditor.py` | Fetch URL or read HTML file; title/meta/H1/canonical/OG/Twitter/JSON-LD types, scored issues with fixes | `python3 tools/meta_schema_auditor.py --url https://zawar.me/` |
| `tools/sitemap_robots_checker.py` | robots.txt rules (longest-match, Allow wins) + sitemap.xml(.gz); flags sitemap URLs blocked by robots, non-HTTPS, dupes, bad lastmod; AI-bot access | `python3 tools/sitemap_robots_checker.py --site https://zawar.me` |
| `tools/internal_link_graph.py` | Local HTML dir or source/target/anchor rows; orphans, BFS depth, broken targets, generic/empty anchors | `python3 tools/internal_link_graph.py --dir ./site` |
| `tools/keyword_cluster.py` | Keyword CSV/text -> token+intent clusters, pillar/spoke map (CSV/JSON/Markdown) | `python3 tools/keyword_cluster.py --file keywords.csv --cities Multan --format csv` |
| `tools/local_seo_checklist.py` | GBP + website + reviews + citations checklist per business type/city | `python3 tools/local_seo_checklist.py --type dentist --city Multan --name "Acme Dental"` |
| `tools/cwv_parser.py` | PageSpeed/Lighthouse JSON -> field CrUX p75 LCP/INP/CLS verdicts + fixes + opportunities | `python3 tools/cwv_parser.py --file psi.json` |
| `tools/geo_readiness.py` | AI-search citation readiness: indexable, SSR content, schema, entity consistency, sourced stats, AI-bot robots access | `python3 tools/geo_readiness.py --url https://zawar.me/` |

Tests: `python3 -m unittest discover -s tests -v` (fixtures in
`tests/fixtures/`). Honest limits: scores are triage heuristics, not ranking
or citation guarantees; keyword volumes are user-supplied (no paid data
bundled); CWV pass/fail needs field p75 data, lab is diagnosis only.

### Tool credits / licenses

Clean-room: all tool code written from scratch; **no code copied** from any
project below, and nothing from GPL/AGPL projects (Yoast, Rank Math, Matomo,
Plausible — use as-is only, never copy). Concepts inspired by research notes
(`seo-mastery/github-repos.md`), crediting: eliasdabbas/advertools (MIT),
sethblack/python-seo-analyzer, scrapinghub/extruct (BSD-3),
GoogleChrome/lighthouse (Apache-2.0), searchsolved/search-solved-public-seo,
IgorOdaryuk/site-architecture-mri (MIT), sakibsphere/GBP-Sphere (MIT),
awesome-seo lists. Inspiration only; their licenses remain theirs.

## Humility rule
Sabse bara jahil wo ha jo khud ko sabse bara alim samajhta ha.
This repo is a learning system, not a mastery claim. Skill v0.1 draft. Gates before v1: scenario exams, tool outputs verified on real sites, audit accuracy vs official docs, measured results. SEO King is a goal to earn, not a proven title. Never stop learning loop: observe, verify, decide, ship small, measure, repeat.

## Expert tools reverse engineering

41 expert tools, 11 categories: keyword, content, technical, links, local, rank, analytics, speed, schema, AI search, digital PR. Clean-room methods, implemented modules aur roadmap gaps: [expert-tools-reverse.md](expert-tools-reverse.md)

## Data honesty rule (v3)

Tool kabhi estimated ya galat data exact number bana kar nahi dega. Har metric teen halaton mein se ek hai:

- **LIVE REAL** — asal source + timestamp. Google/YouTube Suggest, Wikipedia pageviews, Hacker News, GitHub API, PageSpeed Insights, Common Crawl, live site fetch (meta/robots/sitemap), Search Console CSV import (apni site ka asal clicks/impressions/position).
- **RANGE ESTIMATE** — band + confidence. Volume, KD, CPC, score hamesha range mein, exact kabhi nahi.
- **NO DATA** — source missing hai to number banaya hi nahi jayega.

Sach: exact search volume, KD aur CPC paid tools ke clickstream panel aur Google Ads data se ate hain. Free mein exact mumkin nahi, jo tool exact free number de woh jhoot hai. Apni site ka asal data Search Console se ayega, CSV import module tayyar hai.

## Site Analyzer + Backlink Analyzer

Site link dalo: monetize hai ya nahi (AdSense/Ezoic/Mediavine/affiliate/Shopify/Woo/Stripe/PayPal/donation signals live fetch), monthly traffic, monthly earning, backlinks aur referral traffic.

Sach: Search Console sirf owner ki verified site ka data deta hai, dusri site ka GSC nahi mil sakta. Apni site GSC CSV + Links export import = LIVE REAL. Dusri site traffic/backlinks/earning = RANGE ESTIMATE, exact kabhi nahi. Exact backlink count Ahrefs index bhi estimate hai, asal referral traffic sirf owner GA4 mein hai.

## Related project

[PriceMyService](https://pricemyservice.app/) — free pricing calculators for local service businesses, built by Zawar Haider.
