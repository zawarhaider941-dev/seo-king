# GEO / AI Citation Readiness — https://zawar.me/

**Score: 90/100** · raw-HTML words: 411 · schema: Person, WebPage, WebSite

| Category | Score |
|---|---|
| indexable | 20/20 |
| ssr_content | 15/20 |
| structure | 5/10 |
| schema | 15/15 |
| entity | 15/15 |
| sourced_stats | 15/15 |
| bot_access | 5/5 |

## Checks
- [PASS] (indexable) No noindex meta
- [PASS] (indexable) Canonical present
- [PASS] (ssr_content) >=300 words in raw HTML (SSR)
- [FAIL] (ssr_content) Content not JS-shell (text > script bytes) — Fix: Page looks like a JS shell; prerender/SSR the article body.
- [PASS] (structure) Single clear H1
- [FAIL] (structure) H2/H3 question-style subheadings — Fix: Add question-form H2s matching how users ask AI; answer in first 2 sentences under each.
- [PASS] (schema) Valid JSON-LD present
- [PASS] (schema) Entity schema type (Org/Person/Article/Product/FAQ)
- [PASS] (entity) Schema name appears in title/H1/OG (entity consistency)
- [PASS] (entity) Author/date signals (meta or schema)
- [PASS] (sourced_stats) Statistics present
- [PASS] (sourced_stats) Stats attributed + outbound citations
- [PASS] (bot_access) AI bots allowed in robots.txt

_Readiness score only — no tool can guarantee AI citation. llms.txt is optional, not a ranking factor._

```json
{
  "tool": "geo_readiness",
  "url": "https://zawar.me/",
  "score": 90,
  "visible_words_raw_html": 411,
  "schema_types": [
    "Person",
    "WebPage",
    "WebSite"
  ],
  "ai_bot_access": {
    "GPTBot": true,
    "OAI-SearchBot": true,
    "ClaudeBot": true,
    "PerplexityBot": true,
    "Google-Extended": true,
    "CCBot": true,
    "ChatGPT-User": true
  },
  "categories": {
    "indexable": {
      "earned": 20,
      "total": 20
    },
    "ssr_content": {
      "earned": 15,
      "total": 20
    },
    "structure": {
      "earned": 5,
      "total": 10
    },
    "schema": {
      "earned": 15,
      "total": 15
    },
    "entity": {
      "earned": 15,
      "total": 15
    },
    "sourced_stats": {
      "earned": 15,
      "total": 15
    },
    "bot_access": {
      "earned": 5,
      "total": 5
    }
  },
  "checks": [
    {
      "category": "indexable",
      "check": "No noindex meta",
      "passed": true,
      "weight": 15,
      "fix": ""
    },
    {
      "category": "indexable",
      "check": "Canonical present",
      "passed": true,
      "weight": 5,
      "fix": ""
    },
    {
      "category": "ssr_content",
      "check": ">=300 words in raw HTML (SSR)",
      "passed": true,
      "weight": 15,
      "fix": ""
    },
    {
      "category": "ssr_content",
      "check": "Content not JS-shell (text > script bytes)",
      "passed": false,
      "weight": 5,
      "fix": "Page looks like a JS shell; prerender/SSR the article body."
    },
    {
      "category": "structure",
      "check": "Single clear H1",
      "passed": true,
      "weight": 5,
      "fix": ""
    },
    {
      "category": "structure",
      "check": "H2/H3 question-style subheadings",
      "passed": false,
      "weight": 5,
      "fix": "Add question-form H2s matching how users ask AI; answer in first 2 sentences under each."
    },
    {
      "category": "schema",
      "check": "Valid JSON-LD present",
      "passed": true,
      "weight": 10,
      "fix": ""
    },
    {
      "category": "schema",
      "check": "Entity schema type (Org/Person/Article/Product/FAQ)",
      "passed": true,
      "weight": 5,
      "fix": ""
    },
    {
      "category": "entity",
      "check": "Schema name appears in title/H1/OG (entity consistency)",
      "passed": true,
      "weight": 10,
      "fix": ""
    },
    {
      "category": "entity",
      "check": "Author/date signals (meta or schema)",
      "passed": true,
      "weight": 5,
      "fix": ""
    },
    {
      "category": "sourced_stats",
      "check": "Statistics present",
      "passed": true,
      "weight": 5,
      "fix": ""
    },
    {
      "category": "sourced_stats",
      "check": "Stats attributed + outbound citations",
      "passed": true,
      "weight": 10,
      "fix": ""
    },
    {
      "category": "bot_access",
      "check": "AI bots allowed in robots.txt",
      "passed": true,
      "weight": 5,
      "fix": ""
    }
  ],
  "note": "Readiness score only \u2014 no tool can guarantee AI citation. llms.txt is optional, not a ranking factor."
}
```
