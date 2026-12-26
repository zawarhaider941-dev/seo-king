# Workflow: Ecommerce / Shopify SEO

Make collections and products findable, indexable and buyable — technical hygiene first, then category content, then product detail.

## Inputs
- Store URL + platform (Shopify assumed; adapt for WooCommerce/custom)
- Product catalogue export (titles, handles, prices, stock, images)
- Merchant Center access if running free listings/ads
- Shipping/returns/payment facts as the owner confirms them
- Top 10 products by margin (not just revenue) — SEO effort follows margin

## Tools in this repo
- `checklists/shopify-launch.md`
- `templates/title-meta.md` (collection/product patterns)
- `templates/content-brief.md` (collection guides, buying guides)
- `workflows/audit.md` for the technical pass
- `workflows/programmatic.md` if catalogue is large and data-rich

## Steps
1. **Platform hygiene (60 min).** Confirm what the platform already does (Shopify: auto sitemap, default robots.txt, theme canonicals, redirects on handle change) and what it does not. Never fight defaults without evidence. Check: duplicate product URLs via collection paths canonicalise correctly, filtered/faceted URLs do not flood the index, out-of-stock handling, `seo.hidden` only where deliberate.
2. **Indexation sweep (60 min).** GSC Pages report for `/products/`, `/collections/`, `/blogs/`: excluded reasons, duplicates without user-selected canonical, crawled-not-indexed clusters. Fix templates, not one URL at a time.
3. **Collection architecture (2–3 hrs).** One collection per real search intent ("women's running shoes", not "Sale 2026"). Title/meta per `title-meta.md`, 100–300 words of genuinely useful intro/buying guidance where it helps the shopper, internal links to sub-collections and top products. No collection exists only because a tag exists.
4. **Product pages (batch, 15 min/product for top sellers).** Unique title (product + key attribute + brand), description written for this product (not supplier copy), specs table, real images with descriptive filenames/alt, price/availability/shipping/returns visible, Product + Offer schema with required fields (name, image, offers, price, currency, availability), reviews only if real and collected on-site.
5. **Merchant data (60 min).** Structured data and Merchant Center feed agree: price, availability, shipping, returns. Mismatches suppress listings; fix at source, not per-product patches.
6. **Internal linking (60 min).** Breadcrumbs on, related products relevant (same intent, not random), buying guides link to collections, collections link down to products and across to siblings. Orphan products get links or get removed from sitemap expectations.
7. **Content that sells (ongoing).** Buying guides/comparisons answering pre-purchase queries, briefed with `content-brief.md`, each linked to its collection. No blog filler with no path to a product.
8. **Performance (60 min).** Product/collection templates in PageSpeed Insights, mobile: image weight, app bloat (every installed app is a tax — remove unused), theme JS. Field CWV over lab score.

## Decision rules
- Product discontinued forever → 301 to closest collection/product; temporarily out of stock → keep page, show availability honestly, offer notify-me.
- Duplicate variants → one canonical product URL; variants as options, not separate indexable pages, unless each variant has real distinct search demand.
- Faceted filters → indexable only for proven demand combinations; default noindex/canonicalise the rest.
- Supplier description → rewrite for top sellers; long-tail catalogue may keep specs but titles/meta stay unique.
- Thin collection (<4 products, no demand) → merge into parent; do not keep it for "SEO".

## Deliverable
Launch/fix pack: indexation issues resolved or ticketed, collection title/meta sheet, top-product optimisation sheet, schema validated, Merchant Center mismatches list, internal-link map, monthly report baseline (collection/product clicks, revenue pages from GSC+GA4).

## Time estimate
Small store (≤100 products): 1–2 days setup. Medium (≤2,000): 1 week phased. Ongoing: half day/month + content.

## Pakistan / US notes
- **Pakistan:** COD, JazzCash/Easypaisa, delivery time by city and WhatsApp order option are conversion facts — state them on product pages. Urdu/Roman Urdu product queries exist for local goods; English dominates branded search. Price in PKR, no surprise charges at checkout.
- **US:** shipping speed/cost and returns policy decide conversion and Merchant listing quality; sales-tax/shipping schema fields matter; review volume and UGC photos are competitive table stakes in most niches.

## Black-hat rejects
Fake reviews/star schema, keyword-stuffed titles, cloaked prices, doorway collections per city with swapped text, buying backlink packages for product pages, scraping competitor descriptions/images, hidden text with brand names you do not sell.
