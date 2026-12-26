# Advanced SEO Master — Skill Playbook

Zawar Haider, Multan. Web designer/developer selling websites + SEO.
Research: ~/workspace/seo-mastery/ (technical-ai, local-ecommerce, content-links, github-repos, zawar-me audit, local demos)
Repo: ~/workspace/seo-king/ original tools/workflows.

## Mental model: 3 gates, in order
1. Crawlable — allowed, discoverable, 200, fast.
2. Renderable — mobile rendered DOM has real content, JS/CSS/img not blocked, SSR for AI bots.
3. Indexable + canonical-correct — no accidental noindex, one preferred URL, snippet-eligible (AI Overviews too).
Only then relevance, E-E-A-T, links/entities, page experience. Most small-site drops = gate failures.

## Hard rules, never sell
PBN, bought links, cloaking, keyword stuffing, doorway city pages, scaled AI content farms, parasite SEO, expired-domain abuse, fake reviews, review gating/incentives, GBP name stuffing, fake lastmod, Indexing API misuse, llms.txt/GEO chunking/AI schema as ranking product (Google: unused), keyword density, DA/DR as Google factor, word-count targets, guaranteed rankings.
FAQ rich results dead (2026), HowTo dead, sitelinks search box dead — do not sell schema for dead features. Schema still for entity clarity.

## Technical checklist
- robots.txt crawl control not indexing; 500KiB; never block render resources; Disallow+noindex useless; sitemap line; AI bots split: allow OAI-SearchBot/PerplexityBot for citations, training bots separate choice.
- Canonical hint: redirect > rel=canonical > sitemap. Self-canonical absolute every indexable page, consistent host/slash/case everywhere.
- Sitemap 50k/50MB, canonical 200 indexable only, priority/changefreq ignored, honest lastmod only, segment by template.
- GSC states: Discovered not indexed = demand/quality/links. Crawled not indexed = thin/duplicate. Soft 404 fix real 404/410.
- Redirects 301/308 permanent, chains ≤1 ideal, update internal links. HTTPS one host.
- CWV p75 mobile/desktop separate 28d: LCP ≤2.5s, INP ≤200ms, CLS ≤0.1. Poor >4s/>500ms/>0.25.
- JS: SSR/prerender money pages, content in initial HTML, canonical not JS-changed, lazy-load below fold only, image dimensions, font swap.
- hreflang only true language/region alternates, self + return tags, x-default. Geo service pages are NOT hreflang alternates.
- Schema that matters: Organization, LocalBusiness, Product+Offer, Article, Person/ProfilePage, BreadcrumbList, VideoObject, Event, JobPosting, SoftwareApplication. Validate, match visible content, no self-serving aggregateRating for LocalBusiness.
- Migration: 1:1 map, single-hop 301, Change of Address domain move, keep redirects ≥1yr, one change at a time, monitor GSC coverage + logs.
- Log analysis: Googlebot hits by template/status, crawl waste parameters/filters, orphan money pages.
- Programmatic: unique data/value per page, purpose test not page count, prune zero-demand templates.

## Content / entity / links
- One intent = one owner URL. SERP diagnosis before writing.
- Entity map: business/person, services, locations, sameAs profiles consistent name/logo/contact. Person+ProfessionalService schema for Zawar.
- Cluster: pillar + 4-8 strong spokes small site, bidirectional descriptive internal links, no orphans, monthly audit.
- E-E-A-T small agency: first-hand case studies with real screenshots/results only, honest Multan base, named author, process/pricing transparent, Who/How/Why. No fake testimonials/stats/credentials.
- On-page 15-min pass: title intent+brand, meta unique promise, H1 keyword semantic (visual slogan can stay separate), intro answer first, headings scannable, internal links 3-5, image alt descriptive, CTA WhatsApp.
- Title templates: Service in City | Brand; Cost of X in Pakistan (2026); X vs Y; Case study result.
- Link earning zero-budget ranked: original local data, free tool/template, expert quotes, broken-link replacement, resource pages, local PR, partner/client mentions. Track, no paid schemes.
- Content audit score: traffic, conversions, links, intent fit, freshness, uniqueness. Keep/refresh/merge/prune thresholds in research notes. Cannibalization = overlap + same intent + same next step; merge or differentiate.

## Local SEO (Multan money)
Ranking: relevance, distance, prominence — no weights published, no paid ranking.
GBP: exact real name, primary category precise + ≤9 secondary, pin/service area honest, hours/special hours, services/menu/products complete, attributes, real photos 720x720 3+/type, posts, Q&A seed real questions, insights monthly.
Reviews: ask every real customer, neutral script Roman Urdu, no incentive/gating/pressure, reply all, steady velocity.
Website: one page per service+city only with unique proof/content, NAP identical everywhere, LocalBusiness schema, sticky WhatsApp, area names Gulgasht/Bosan Road/Model Town in copy naturally, English site + Roman Urdu FAQ/video.
Pitch honesty: no #1/sales guarantee, monthly numbers report (calls, WhatsApp clicks, directions, rankings sample).

## Ecommerce / Shopify
Auto sitemap/robots/canonical platform; owner work: collection SEO unique copy, product titles/unique descriptions, variant/filter duplicate control, redirects on delete, Product+Offer schema + Merchant Center feed match, reviews real, Pakistan COD/WhatsApp trust vs US shipping/returns clarity, speed theme/app bloat audit.

## YouTube / TikTok search
YouTube relevance+engagement+quality: hook 2s, title search phrase front, thumbnail 3 words, description first lines keyword+links, chapters, captions, hashtags 3-5, tags minimal.
TikTok: search relevance > views, Creator Search Insights gaps, say-show-write phrase, no text stacking, caption keyword natural.

## AI search / GEO
Google AI: core ranking rooted, indexed+snippet-eligible, non-commodity first-hand content biggest lever. No llms.txt/chunking/AI schema product.
ChatGPT/Perplexity: allow search bots, SSR content, entity consistency, sourced stats/quotes/citations in content, clear answer blocks, brand mentions earned. Vendor citation stats directional only, never guarantee citations.

## Analytics
GSC weekly: queries/pages CTR position, indexing states, CWV, enhancements. GA4 conversions WhatsApp click/call/form. Report money actions not vanity. API limits 25k rows/req, URL Inspection 2k/day.
Diagnosis order: gates → canonical/index → intent/SERP change → content quality → links/entity → CWV. Never panic-edit everything at once.

## Tools zero-budget (licenses verified in github-repos.md)
Own repo seo-king tools first. External: advertools, LibreCrawl, pyseoanalyzer, extruct, Lighthouse+PSI API free, Unlighthouse sampled, lychee, next-seo/next-sitemap/schema-dts, GoAccess. GPL flagged do-not-copy: Yoast/RankMath/Matomo/Plausible code. No free Ahrefs replacement; GSC is free data route. SerpBear MIT but needs SERP API; open-seo needs paid DataForSEO.

## Client packaging
- Multan website Rs35,000 + SEO launch included basic (meta/schema/sitemap/GBP setup guidance). Bundle Rs49,000 website+GBP+WhatsApp catalog. SEO monthly upsell Rs15,000-25,000: GBP posts/reviews system, 2 content pages, internal links, monthly numbers report. No guarantee clause.
- US site $495 + SEO add-on $149 launch (technical+schema+GBP) or $249/mo content+links reporting. 50% advance.
- Audit product: 1-hour technical audit using seo-king tools, issues.csv + prioritized fixes, sellable standalone / free with bundle.
Decision: if client wants black-hat/guarantee/fake reviews — refuse that part, sell honest version.

## zawar.me immediate P0
Verify GSC indexed vs sitemap 30 URLs, submit sitemap, unique meta every page, semantic keyword H1s, proof layer testimonials/metrics/pricing, React/WordPress/Shopify landing pages, Person+ProfessionalService schema merge, PageSpeed measure. Full audit ~/workspace/seo-mastery/zawar-me-seo-audit.md. Overall 5.5/10.

## Version + humility gate
Version 0.1 DRAFT — not mastery proven. Rule: sabse bara jahil wo ha jo khud ko sabse bara alim samajhta ha.
Gates before v1: scenario exam pass, tool outputs verified real sites, audit checked official docs, zawar.me fixes measured GSC/PageSpeed, first client result. Known gaps: no live GSC data, CWV unmeasured, large-site logs untested, Shopify live audit untested, no ranking case study yet. Never claim SEO King proven; earn with results. Learning loop in seo-king ROADMAP.
