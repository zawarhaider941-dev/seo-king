# Expert SEO Tools Reverse Engineering Library (Clean-Room)

Zawar order: sab tools jo bade bade SEO experts use karte hain sab reverse engineer karo.

Method: public docs, help centers, observable outputs, industry knowledge se har tool ka *tareeqa* samjha. Code/UI/branding copy nahi, paywall bypass nahi, login scraping nahi. Jo free data se nahi banta woh ESTIMATE/ROADMAP label ke saath hai.

**Total tools: 41** across 11 categories. Status: module = original code implemented, partial = proxy implemented, roadmap = gap labelled.

| Category | Tools |
|---|---|
| Keyword | Ahrefs, SEMrush, Moz, Mangools, Ubersuggest, SpyFu |
| Content | Clearscope, SurferSEO, MarketMuse, Frase, NeuronWriter |
| Technical | Screaming Frog, Sitebulb, DeepCrawl/Lumar, Botify |
| Links | Majestic, Ahrefs Links, Moz Link Explorer, LinkResearchTools |
| Local | BrightLocal, Whitespark, Local Falcon, GMB Everywhere |
| Rank tracking | AccuRanker, SE Ranking, ProRankTracker |
| Analytics | Google Search Console, GA4, Looker Studio |
| Speed | PageSpeed Insights, GTmetrix, WebPageTest |
| Schema | Schema Validator, Rich Results Test |
| AI search/GEO | Profound, Peec AI, Otterly |
| Digital PR | BuzzSumo, HARO/Connectively, Featured, Qwoted |

## Keyword

### Ahrefs — `partial`
- **Data source:** Own crawler AhrefsBot + clickstream panel + SERP scrape
- **Algorithm logic:** KD = median referring domains of top-10 on log scale; DR/UR = PageRank-like link graph; Traffic Potential = sum all keywords page ranks for
- **Signals:** RD, DR, traffic, parent topic
- **Expert use case:** Competitor/backlink intelligence
- **Free approximation (hamara):** Suggest depth demand proxy + KD estimate + backlinks-needed range

### SEMrush — `partial`
- **Data source:** Clickstream panel + Google Ads Keyword Planner + SERP DB
- **Algorithm logic:** Volume calibrated panel; KD weighted authority/backlinks/content; Competitive Density = ads competition 0-1
- **Signals:** Volume, KD%, CPC, intent
- **Expert use case:** All-in-one growth OS
- **Free approximation (hamara):** Suggest proxy volume/KD/CPC labelled estimate

### Moz — `partial`
- **Data source:** Link Explorer crawl + clickstream
- **Algorithm logic:** DA/PA = ML model predicting rank from link graph features, log scale; Spam Score = % similar to penalized sites
- **Signals:** DA, PA, Spam Score
- **Expert use case:** Beginner suite, DA checks
- **Free approximation (hamara):** Authority proxy + risk flags, no DA claim

### Mangools — `partial`
- **Data source:** Third-party keyword/SERP APIs bundled
- **Algorithm logic:** KWFinder difficulty from DA/PA/CF/TF of top results averaged
- **Signals:** KD, SERPChecker metrics
- **Expert use case:** Budget keyword research
- **Free approximation (hamara):** Same KD estimator, SERP table proxy

### Ubersuggest — `partial`
- **Data source:** Clickstream + Ads data (Neil Patel suite)
- **Algorithm logic:** SD/PD difficulty from domain authority of ranking pages; content ideas from social shares
- **Signals:** SD, PD, CPC
- **Expert use case:** Beginner content ideas
- **Free approximation (hamara):** Difficulty + questions miner

### SpyFu — `roadmap`
- **Data source:** Historical SERP + ads scrape since 2006
- **Algorithm logic:** Competitor keyword overlap, ad history, estimated ad spend from position x CPC x volume
- **Signals:** Overlap, ad spend est
- **Expert use case:** PPC/competitor spying
- **Free approximation (hamara):** Overlap from suggest sets; spend = roadmap

## Content

### Clearscope — `module`
- **Data source:** Top-30 SERP crawl + NLP (Watson/Google/OpenAI)
- **Algorithm logic:** Grade F-A++ from salient concept coverage, salience 0-1 weighting
- **Signals:** Term coverage, readability
- **Expert use case:** Editorial content grading
- **Free approximation (hamara):** content_score(): term coverage vs competitor text

### SurferSEO — `module`
- **Data source:** Top-50 SERP, 500+ on-page signals
- **Algorithm logic:** Content Score 0-100 composite: NLP terms, headings, length, paragraphs, images vs ranking model
- **Signals:** Content Score, structure targets
- **Expert use case:** Content editor workflow
- **Free approximation (hamara):** content_score() structure+terms

### MarketMuse — `partial`
- **Data source:** Topic graph from SERP + own crawl
- **Algorithm logic:** Topic authority = coverage depth vs competitors; content inventory gaps
- **Signals:** Authority score, gaps
- **Expert use case:** Enterprise content planning
- **Free approximation (hamara):** Gap = missing terms list

### Frase — `partial`
- **Data source:** SERP scrape + NLP summarization
- **Algorithm logic:** Brief from top results headings/questions; topic score vs SERP average
- **Signals:** Brief, topic score
- **Expert use case:** Briefs + AI writing
- **Free approximation (hamara):** Questions miner + brief generator

### NeuronWriter — `module`
- **Data source:** SERP + NLP entities
- **Algorithm logic:** Content score from term/entity usage ranges of competitors
- **Signals:** NLP terms, score
- **Expert use case:** Budget Surfer alternative
- **Free approximation (hamara):** content_score()

## Technical

### Screaming Frog — `module`
- **Data source:** Desktop crawler, renders JS optional
- **Algorithm logic:** Crawl graph: status, canonical, meta, hreflang, redirect chains, orphan detection vs sitemap/GA/GSC
- **Signals:** Issues by type, crawl depth
- **Expert use case:** Technical audits, migrations
- **Free approximation (hamara):** seo-king site_crawler local dir + meta auditor

### Sitebulb — `partial`
- **Data source:** Crawler + hint engine
- **Algorithm logic:** Prioritized hints with importance scoring, client-ready audit narrative
- **Signals:** Hint priority
- **Expert use case:** Agency audits
- **Free approximation (hamara):** Issue priority scoring in crawler

### DeepCrawl/Lumar — `roadmap`
- **Data source:** Cloud crawler at scale
- **Algorithm logic:** Segment crawl, change monitoring, log file + crawl merge
- **Signals:** Segment health
- **Expert use case:** Enterprise monitoring
- **Free approximation (hamara):** Roadmap: scheduled crawl diff

### Botify — `roadmap`
- **Data source:** Crawler + log files + GSC
- **Algorithm logic:** Crawl budget analysis: bot hits vs indexation vs traffic per segment
- **Signals:** Crawl waste %
- **Expert use case:** Enterprise crawl budget
- **Free approximation (hamara):** Roadmap: log parser

## Links

### Majestic — `module`
- **Data source:** Own link index, historic + fresh
- **Algorithm logic:** Trust Flow = quality seed-distance; Citation Flow = link quantity influence; TF/CF ratio health
- **Signals:** TF, CF, topical TF
- **Expert use case:** Link quality checks
- **Free approximation (hamara):** link_quality(): TF/CF-style ratio from supplied links

### Ahrefs Links — `partial`
- **Data source:** AhrefsBot index near-daily
- **Algorithm logic:** RD growth, anchor distribution, link intersect gap
- **Signals:** RD, anchors, intersect
- **Expert use case:** Link gap analysis
- **Free approximation (hamara):** Anchor diversity in link_quality

### Moz Link Explorer — `partial`
- **Data source:** Moz crawl index
- **Algorithm logic:** DA/PA, spam score, linking domains
- **Signals:** DA, spam %
- **Expert use case:** Quick DA checks
- **Free approximation (hamara):** Risk flags

### LinkResearchTools — `partial`
- **Data source:** Multiple link APIs aggregated
- **Algorithm logic:** DTOX toxic link scoring, link velocity anomaly
- **Signals:** Toxic score
- **Expert use case:** Link audit/disavow
- **Free approximation (hamara):** Toxic heuristics in link_quality

## Local

### BrightLocal — `partial`
- **Data source:** GBP + citation directories + SERP scrape
- **Algorithm logic:** Local audit vs competitors: GBP, citations, reviews; rank tracker local pack+organic
- **Signals:** Citation score, review velocity
- **Expert use case:** Local agency platform
- **Free approximation (hamara):** local_grid_score + citation checklist

### Whitespark — `roadmap`
- **Data source:** Citation sources DB + grid scans
- **Algorithm logic:** Citation finder from competitor citations; local rank grid
- **Signals:** Citation gaps
- **Expert use case:** Citations + local tracking
- **Free approximation (hamara):** Citation gap list roadmap

### Local Falcon — `module`
- **Data source:** Geo-grid Maps scans per GPS point
- **Algorithm logic:** SoLV = % grid points top-3; ARP top-20 avg; ATRP all points avg
- **Signals:** SoLV, ARP, ATRP
- **Expert use case:** Geo-grid visibility
- **Free approximation (hamara):** local_grid_score() SoLV/ARP/ATRP exact formula

### GMB Everywhere — `partial`
- **Data source:** Chrome extension GBP scrape
- **Algorithm logic:** GBP category/audit overlay, review analysis
- **Signals:** Categories, audit flags
- **Expert use case:** GBP quick audit
- **Free approximation (hamara):** GBP checklist existing

## Rank tracking

### AccuRanker — `module`
- **Data source:** SERP scrape on demand, geo/device
- **Algorithm logic:** Share of Voice = CTR-curve weighted positions; SERP feature tracking
- **Signals:** SoV, feature presence
- **Expert use case:** Rank tracking at scale
- **Free approximation (hamara):** rank_share_of_voice() CTR curve

### SE Ranking — `module`
- **Data source:** SERP DB + tracker
- **Algorithm logic:** Visibility score weighted by volume x CTR position
- **Signals:** Visibility %
- **Expert use case:** Budget all-in-one
- **Free approximation (hamara):** Visibility in rank module

### ProRankTracker — `partial`
- **Data source:** SERP scrape, local grids
- **Algorithm logic:** Rank + local map pack tracking, white label
- **Signals:** Positions
- **Expert use case:** Agency reporting
- **Free approximation (hamara):** Rank module

## Analytics

### Google Search Console — `roadmap`
- **Data source:** First-party Google data
- **Algorithm logic:** Queries/clicks/impressions/position, index coverage, CWV field data
- **Signals:** CTR, position, coverage
- **Expert use case:** Truth layer, indexing
- **Free approximation (hamara):** Manual import roadmap; audit uses live GSC checks

### GA4 — `roadmap`
- **Data source:** First-party event tracking
- **Algorithm logic:** Event/session attribution, engagement, conversions
- **Signals:** Sessions, conversions
- **Expert use case:** Traffic behaviour
- **Free approximation (hamara):** Roadmap import

### Looker Studio — `partial`
- **Data source:** Connector dashboards
- **Algorithm logic:** Blended GSC+GA4 reporting templates
- **Signals:** Dashboards
- **Expert use case:** Client reporting
- **Free approximation (hamara):** HTML dashboard export existing

## Speed

### PageSpeed Insights — `module`
- **Data source:** Lighthouse lab + CrUX field
- **Algorithm logic:** LCP/INP/CLS p75 field; lab opportunities weighted
- **Signals:** CWV pass/fail
- **Expert use case:** Speed audits
- **Free approximation (hamara):** cwv_parser existing seo-king

### GTmetrix — `roadmap`
- **Data source:** Lighthouse + waterfall
- **Algorithm logic:** Performance/structure grades, waterfall bottlenecks
- **Signals:** Grade, TBT
- **Expert use case:** Waterfall debugging
- **Free approximation (hamara):** Roadmap waterfall

### WebPageTest — `roadmap`
- **Data source:** Real browser multi-location
- **Algorithm logic:** Filmstrip, waterfall, repeat view, CPU
- **Signals:** Start render, bytes
- **Expert use case:** Deep perf testing
- **Free approximation (hamara):** Roadmap

## Schema

### Schema Validator — `module`
- **Data source:** Schema.org spec validation
- **Algorithm logic:** JSON-LD parse, type/property required checks
- **Signals:** Errors/warnings
- **Expert use case:** Structured data QA
- **Free approximation (hamara):** schema_validator seo-king

### Rich Results Test — `module`
- **Data source:** Google eligibility rules
- **Algorithm logic:** Rich result eligibility per type, required properties
- **Signals:** Eligible types
- **Expert use case:** Rich result QA
- **Free approximation (hamara):** Eligibility map in schema_validator

## AI search/GEO

### Profound — `module`
- **Data source:** Prompt runs across AI engines + bot analytics
- **Algorithm logic:** Share of voice across prompts/engines, prompt volumes estimate
- **Signals:** AI SoV, citations
- **Expert use case:** Enterprise AI visibility
- **Free approximation (hamara):** geo_visibility() citation share from supplied runs

### Peec AI — `module`
- **Data source:** Prompt runs, source attribution
- **Algorithm logic:** Citation share by URL, sentiment, competitor gap
- **Signals:** Citation share
- **Expert use case:** AI citation gap
- **Free approximation (hamara):** geo_visibility()

### Otterly — `module`
- **Data source:** Prompt list tracking
- **Algorithm logic:** Mention/citation frequency, sentiment buckets
- **Signals:** Mention rate
- **Expert use case:** Solo AI tracking
- **Free approximation (hamara):** geo_visibility()

## Digital PR

### BuzzSumo — `partial`
- **Data source:** Social share + web mention index
- **Algorithm logic:** Content discovery by shares/engagement, journalist finder
- **Signals:** Shares, engagement
- **Expert use case:** PR/content research
- **Free approximation (hamara):** pr_opportunity() scoring supplied data

### HARO/Connectively — `roadmap`
- **Data source:** Journalist query marketplace
- **Algorithm logic:** Query matching, pitch deadlines
- **Signals:** Queries
- **Expert use case:** Earn editorial links
- **Free approximation (hamara):** Pitch template existing; feed roadmap

### Featured — `roadmap`
- **Data source:** Expert Q&A marketplace
- **Algorithm logic:** Answer prompts, publisher picks
- **Signals:** Placements
- **Expert use case:** Expert quotes
- **Free approximation (hamara):** Roadmap

### Qwoted — `partial`
- **Data source:** Journalist-expert matching
- **Algorithm logic:** Pitch scoring, source profiles
- **Signals:** Opportunities
- **Expert use case:** PR pitches
- **Free approximation (hamara):** pr_opportunity()

## Implemented original modules
- `content_score()` Surfer/Clearscope/NeuronWriter method: term coverage + structure vs competitor text.
- `local_grid_score()` Local Falcon method: SoLV / ARP / ATRP exact formulas on supplied grid ranks.
- `rank_share_of_voice()` AccuRanker/SE Ranking method: CTR-curve weighted visibility.
- `link_quality()` Majestic/LRT method: trust/citation ratio, anchor diversity, toxic heuristics.
- `geo_visibility()` Profound/Peec/Otterly method: citation share, mention rate, sentiment from supplied AI runs.
- `pr_opportunity()` BuzzSumo/Qwoted method: relevance x authority x freshness scoring.
- seo-king: `site_crawler.py` Screaming Frog method local crawl, `schema_validator.py` Rich Results eligibility.

## Roadmap gaps (honest)
- SpyFu ad spend history, DeepCrawl/Botify log-file crawl budget, Whitespark citation DB, GSC/GA4 API import, GTmetrix/WebPageTest waterfall, HARO/Featured query feeds. In ke liye paid index ya account data chahiye; fake number nahi banaya.

## Expert stack sach
Experts ek tool nahi use karte. Truth layer GSC, research Ahrefs/SEMrush, technical Screaming Frog, content Surfer/Clearscope, local BrightLocal/Local Falcon, rank AccuRanker, AI visibility Profound/Peec. Hamara free stack in sab ke *method* ko approximate karta hai, paid index ko nahi.
