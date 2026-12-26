# Internal Link Graph (root: index.html)

- Pages: 4, internal edges: 5
- Orphans: ['orphan.html']
- Deep (>3 clicks): none
- Broken targets: ['missing.html']

| Page | In | Out | Depth | Top anchors |
|---|---|---|---|---|
| about.html | 2 | 1 | 1 | About our dental clinic (1); Meet the team (1) |
| index.html | 1 | 3 | 0 | Home (1) |
| orphan.html | 0 | 0 | unreachable | - |
| services/implants.html | 1 | 1 | 1 | Dental implants in Multan (1) |

## Issues
- **[critical] orphan_pages** — 1 orphan page(s) with zero internal inlinks: ['orphan.html']. Fix: Link each from a relevant hub/category page with descriptive anchor text, or remove/noindex.
- **[critical] broken_internal_targets** — Links point to missing pages: ['missing.html']. Fix: Fix hrefs or restore/redirect targets.
- **[warning] generic_anchors** — 1 generic anchor(s) e.g. [('index.html', 'missing.html', 'click here')]. Fix: Use descriptive anchors naming the destination topic.

```json
{
  "tool": "internal_link_graph",
  "root": "index.html",
  "page_count": 4,
  "edge_count": 5,
  "pages": [
    {
      "page": "about.html",
      "inlinks": 2,
      "outlinks": 1,
      "depth": 1,
      "top_anchors": [
        [
          "About our dental clinic",
          1
        ],
        [
          "Meet the team",
          1
        ]
      ]
    },
    {
      "page": "index.html",
      "inlinks": 1,
      "outlinks": 3,
      "depth": 0,
      "top_anchors": [
        [
          "Home",
          1
        ]
      ]
    },
    {
      "page": "orphan.html",
      "inlinks": 0,
      "outlinks": 0,
      "depth": null,
      "top_anchors": []
    },
    {
      "page": "services/implants.html",
      "inlinks": 1,
      "outlinks": 1,
      "depth": 1,
      "top_anchors": [
        [
          "Dental implants in Multan",
          1
        ]
      ]
    }
  ],
  "orphans": [
    "orphan.html"
  ],
  "unreachable_from_root": [
    "orphan.html"
  ],
  "deep_pages": {},
  "broken_targets": [
    "missing.html"
  ],
  "generic_anchor_count": 1,
  "issues": [
    {
      "severity": "critical",
      "code": "orphan_pages",
      "message": "1 orphan page(s) with zero internal inlinks: ['orphan.html']",
      "fix": "Link each from a relevant hub/category page with descriptive anchor text, or remove/noindex."
    },
    {
      "severity": "critical",
      "code": "broken_internal_targets",
      "message": "Links point to missing pages: ['missing.html']",
      "fix": "Fix hrefs or restore/redirect targets."
    },
    {
      "severity": "warning",
      "code": "generic_anchors",
      "message": "1 generic anchor(s) e.g. [('index.html', 'missing.html', 'click here')]",
      "fix": "Use descriptive anchors naming the destination topic."
    }
  ]
}
```
