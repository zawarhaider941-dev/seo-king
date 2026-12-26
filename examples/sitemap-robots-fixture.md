# Sitemap + Robots Check — (files)

**Score: 67/100**
- Sitemap: urlset, 5 URLs
- Declared sitemaps: ['https://acme-dental.example/sitemap.xml']
- AI bot access to /: GPTBot=BLOCKED, ClaudeBot=allowed, PerplexityBot=allowed, Google-Extended=allowed, CCBot=allowed, OAI-SearchBot=allowed, ChatGPT-User=allowed, anthropic-ai=allowed, Bytespider=allowed

## Issues
- **[warning] sitemap_duplicates** — Duplicate URLs: ['https://acme-dental.example/']. Fix: Dedupe sitemap.
- **[critical] sitemap_url_blocked_by_robots** — In sitemap but blocked by robots.txt: https://acme-dental.example/admin/secret/. Fix: Contradiction: remove from sitemap or unblock. Blocked URLs can't be indexed properly.
- **[warning] sitemap_non_https** — Non-HTTPS in sitemap: http://acme-dental.example/old/. Fix: Sitemap should list final HTTPS canonical URLs only.
- **[warning] sitemap_bad_lastmod** — Bad lastmod 'not-a-date' for http://acme-dental.example/old/. Fix: Use W3C datetime YYYY-MM-DD; fake/future lastmod gets ignored.

## Hints
- Sitemap URLs must be 200, indexable, self-canonical — verify with meta_schema_auditor per URL.
- robots.txt blocks crawling, not indexing; use noindex (crawlable) to deindex.
- changefreq/priority are ignored by Google; accurate lastmod is the only useful extra field.

```json
{
  "tool": "sitemap_robots_checker",
  "site": "",
  "score": 67,
  "robots": {
    "groups": [
      {
        "agents": [
          "*"
        ],
        "rules": [
          {
            "type": "disallow",
            "path": "/admin/"
          },
          {
            "type": "allow",
            "path": "/admin/public/"
          },
          {
            "type": "disallow",
            "path": "/private$"
          }
        ],
        "crawl_delay": null
      },
      {
        "agents": [
          "GPTBot"
        ],
        "rules": [
          {
            "type": "disallow",
            "path": "/"
          }
        ],
        "crawl_delay": null
      }
    ],
    "sitemaps": [
      "https://acme-dental.example/sitemap.xml"
    ]
  },
  "sitemap_kind": "urlset",
  "sitemap_url_count": 5,
  "sitemap_urls_sample": [
    "https://acme-dental.example/",
    "https://acme-dental.example/implants/",
    "https://acme-dental.example/admin/secret/",
    "http://acme-dental.example/old/",
    "https://acme-dental.example/"
  ],
  "ai_bot_access_root": {
    "GPTBot": false,
    "ClaudeBot": true,
    "PerplexityBot": true,
    "Google-Extended": true,
    "CCBot": true,
    "OAI-SearchBot": true,
    "ChatGPT-User": true,
    "anthropic-ai": true,
    "Bytespider": true
  },
  "hints": [
    "Sitemap URLs must be 200, indexable, self-canonical \u2014 verify with meta_schema_auditor per URL.",
    "robots.txt blocks crawling, not indexing; use noindex (crawlable) to deindex.",
    "changefreq/priority are ignored by Google; accurate lastmod is the only useful extra field."
  ],
  "issues": [
    {
      "severity": "warning",
      "code": "sitemap_duplicates",
      "message": "Duplicate URLs: ['https://acme-dental.example/']",
      "fix": "Dedupe sitemap."
    },
    {
      "severity": "critical",
      "code": "sitemap_url_blocked_by_robots",
      "message": "In sitemap but blocked by robots.txt: https://acme-dental.example/admin/secret/",
      "fix": "Contradiction: remove from sitemap or unblock. Blocked URLs can't be indexed properly."
    },
    {
      "severity": "warning",
      "code": "sitemap_non_https",
      "message": "Non-HTTPS in sitemap: http://acme-dental.example/old/",
      "fix": "Sitemap should list final HTTPS canonical URLs only."
    },
    {
      "severity": "warning",
      "code": "sitemap_bad_lastmod",
      "message": "Bad lastmod 'not-a-date' for http://acme-dental.example/old/",
      "fix": "Use W3C datetime YYYY-MM-DD; fake/future lastmod gets ignored."
    }
  ]
}
```
