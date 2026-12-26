# Core Web Vitals — https://acme-dental.example/

**CWV verdict: fail** (field p75 LCP+INP+CLS)

| Metric | Value | Source | Verdict | Good <= |
|---|---|---|---|---|
| LCP | 3200ms | CrUX p75 (field) | needs-improvement | 2500ms |
| INP | 150ms | CrUX p75 (field) | good | 200ms |
| CLS | 0.32 | CrUX p75 (field) | poor | 0.1 |
| FCP | 1400ms | CrUX p75 (field) | good | 1800ms |
| TBT | 450ms | Lighthouse lab | needs-improvement | 200ms |

Category scores: performance 62, seo 92

## Fix LCP (needs-improvement)
- Preload hero image / fetchpriority=high; serve AVIF/WebP sized to viewport
- Cut TTFB: caching/CDN, faster hosting, avoid redirect chains
- Inline critical CSS, defer non-critical JS/CSS blocking first render
- No lazy-load on above-fold hero; set width/height to avoid re-layout

## Fix CLS (poor)
- Reserve space: width/height or aspect-ratio on images, video, embeds, ads
- font-display: optional/swap with size-adjust fallback to stop font-swap shift
- Never inject banners/popups above existing content without reserved slot

## Fix TBT (needs-improvement)
- Lab proxy for INP: cut JS execution, third-party scripts, long tasks

## Top opportunities (lab savings)
- Reduce unused JavaScript: ~900ms
- Serve images in next-gen formats: ~600ms

_CWV pass/fail uses field (CrUX) p75 LCP+INP+CLS. Lab numbers diagnose, they do not pass/fail._

```json
{
  "tool": "cwv_parser",
  "url": "https://acme-dental.example/",
  "cwv_verdict": "fail",
  "metrics": {
    "LCP": {
      "value": 3200,
      "source": "CrUX p75 (field)",
      "verdict": "needs-improvement",
      "good_max": 2500,
      "poor_min": 4000,
      "unit": "ms",
      "fixes": [
        "Preload hero image / fetchpriority=high; serve AVIF/WebP sized to viewport",
        "Cut TTFB: caching/CDN, faster hosting, avoid redirect chains",
        "Inline critical CSS, defer non-critical JS/CSS blocking first render",
        "No lazy-load on above-fold hero; set width/height to avoid re-layout"
      ]
    },
    "INP": {
      "value": 150,
      "source": "CrUX p75 (field)",
      "verdict": "good",
      "good_max": 200,
      "poor_min": 500,
      "unit": "ms",
      "fixes": []
    },
    "CLS": {
      "value": 0.32,
      "source": "CrUX p75 (field)",
      "verdict": "poor",
      "good_max": 0.1,
      "poor_min": 0.25,
      "unit": "",
      "fixes": [
        "Reserve space: width/height or aspect-ratio on images, video, embeds, ads",
        "font-display: optional/swap with size-adjust fallback to stop font-swap shift",
        "Never inject banners/popups above existing content without reserved slot"
      ]
    },
    "FCP": {
      "value": 1400,
      "source": "CrUX p75 (field)",
      "verdict": "good",
      "good_max": 1800,
      "poor_min": 3000,
      "unit": "ms",
      "fixes": []
    },
    "TBT": {
      "value": 450,
      "source": "Lighthouse lab",
      "verdict": "needs-improvement",
      "good_max": 200,
      "poor_min": 600,
      "unit": "ms",
      "fixes": [
        "Lab proxy for INP: cut JS execution, third-party scripts, long tasks"
      ]
    }
  },
  "lab_metrics": {
    "LCP": {
      "value": 4100,
      "source": "Lighthouse lab"
    },
    "CLS": {
      "value": 0.31,
      "source": "Lighthouse lab"
    },
    "TBT": {
      "value": 450,
      "source": "Lighthouse lab"
    }
  },
  "field_metrics": {
    "LCP": {
      "value": 3200,
      "source": "CrUX p75 (field)"
    },
    "INP": {
      "value": 150,
      "source": "CrUX p75 (field)"
    },
    "CLS": {
      "value": 0.32,
      "source": "CrUX p75 (field)"
    },
    "FCP": {
      "value": 1400,
      "source": "CrUX p75 (field)"
    }
  },
  "category_scores": {
    "performance": 62,
    "seo": 92
  },
  "opportunities": [
    {
      "audit": "unused-javascript",
      "title": "Reduce unused JavaScript",
      "savings_ms": 900,
      "savings_bytes": 180000
    },
    {
      "audit": "modern-image-formats",
      "title": "Serve images in next-gen formats",
      "savings_ms": 600,
      "savings_bytes": 240000
    }
  ],
  "note": "CWV pass/fail uses field (CrUX) p75 LCP+INP+CLS. Lab numbers diagnose, they do not pass/fail."
}
```
