# Sitemap + Robots Check — https://zawar.me

**Score: 100/100**
- Sitemap: urlset, 30 URLs
- Declared sitemaps: ['https://zawar.me/sitemap.xml']
- AI bot access to /: GPTBot=allowed, ClaudeBot=allowed, PerplexityBot=allowed, Google-Extended=allowed, CCBot=allowed, OAI-SearchBot=allowed, ChatGPT-User=allowed, anthropic-ai=allowed, Bytespider=allowed

## Issues
- None. Clean.

## Hints
- Sitemap URLs must be 200, indexable, self-canonical — verify with meta_schema_auditor per URL.
- robots.txt blocks crawling, not indexing; use noindex (crawlable) to deindex.
- changefreq/priority are ignored by Google; accurate lastmod is the only useful extra field.

```json
{
  "tool": "sitemap_robots_checker",
  "site": "https://zawar.me",
  "score": 100,
  "robots": {
    "groups": [
      {
        "agents": [
          "*"
        ],
        "rules": [
          {
            "type": "allow",
            "path": "/"
          }
        ],
        "crawl_delay": null
      },
      {
        "agents": [
          "OAI-SearchBot"
        ],
        "rules": [
          {
            "type": "allow",
            "path": "/"
          }
        ],
        "crawl_delay": null
      },
      {
        "agents": [
          "ChatGPT-User"
        ],
        "rules": [
          {
            "type": "allow",
            "path": "/"
          }
        ],
        "crawl_delay": null
      },
      {
        "agents": [
          "PerplexityBot"
        ],
        "rules": [
          {
            "type": "allow",
            "path": "/"
          }
        ],
        "crawl_delay": null
      },
      {
        "agents": [
          "Claude-SearchBot"
        ],
        "rules": [
          {
            "type": "allow",
            "path": "/"
          }
        ],
        "crawl_delay": null
      },
      {
        "agents": [
          "Claude-User"
        ],
        "rules": [
          {
            "type": "allow",
            "path": "/"
          }
        ],
        "crawl_delay": null
      },
      {
        "agents": [
          "Google-Extended"
        ],
        "rules": [
          {
            "type": "allow",
            "path": "/"
          }
        ],
        "crawl_delay": null
      }
    ],
    "sitemaps": [
      "https://zawar.me/sitemap.xml"
    ]
  },
  "sitemap_kind": "urlset",
  "sitemap_url_count": 30,
  "sitemap_urls_sample": [
    "https://zawar.me/",
    "https://zawar.me/about.html",
    "https://zawar.me/services.html",
    "https://zawar.me/work.html",
    "https://zawar.me/contact.html",
    "https://zawar.me/project-7menusecrets.html",
    "https://zawar.me/project-bareek.html",
    "https://zawar.me/project-cleaningmanchester.html",
    "https://zawar.me/project-inova.html",
    "https://zawar.me/project-ghadeer.html",
    "https://zawar.me/project-o2.html",
    "https://zawar.me/project-pnemo.html",
    "https://zawar.me/project-qanooni.html",
    "https://zawar.me/website-design-development.html",
    "https://zawar.me/ui-ux-design.html",
    "https://zawar.me/ecommerce-development.html",
    "https://zawar.me/seo-services.html",
    "https://zawar.me/website-maintenance.html",
    "https://zawar.me/usa/",
    "https://zawar.me/uk/"
  ],
  "ai_bot_access_root": {
    "GPTBot": true,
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
  "issues": []
}
```
