# Checklist: Technical Audit

Site: __________  Date: ______  Auditor: ______  GSC access? Y/N

## Indexation gate (P0)
- [ ] robots.txt reviewed: money paths not blocked, sitemap URL listed
- [ ] Sitemap: only canonical, indexable, 200 URLs; no noindex/redirect/404 entries
- [ ] GSC Pages report reviewed: indexed count vs site size, exclusion reasons noted
- [ ] Canonicals self-referencing on money pages; no canonical to wrong domain/version
- [ ] No accidental noindex on money pages (meta robots + X-Robots-Tag)
- [ ] http→https single hop; www/non-www single hop; one canonical host
- [ ] Mobile rendering checked (viewport, tap targets, content parity with desktop)

## Crawl findings
- [ ] 4xx/5xx list exported; internal links to dead URLs fixed at source
- [ ] Redirect chains/loops listed
- [ ] Missing/duplicate titles; missing/duplicate meta descriptions
- [ ] Missing/multiple H1s
- [ ] Thin pages flagged (review, not auto-delete)
- [ ] Orphan pages (sitemap, zero inlinks) listed
- [ ] Money pages >3 clicks from home listed
- [ ] Images: missing alt, oversized files, descriptive filenames on new uploads

## Intent & content
- [ ] One intent per money page mapped; cannibalisation pairs listed
- [ ] Services/products sold but missing a page listed
- [ ] Titles match intent; rewrites drafted from `templates/title-meta.md`

## Schema & entity
- [ ] JSON-LD present on home/service/product/article templates, validates clean
- [ ] Facts match visible page + GBP exactly; no self-serving aggregateRating
- [ ] Organization/Person/LocalBusiness entity consistent; sameAs profiles linked

## Performance (sample templates, mobile)
- [ ] Home / category / product-or-service / article / contact tested in PSI
- [ ] Field CWV (LCP/CLS/INP) recorded separately from lab score
- [ ] LCP image weight, CLS sources, unused apps/plugins noted

## GSC join
- [ ] High impressions + low CTR → title/meta fix list
- [ ] Position 4–15 → internal-link/content push list
- [ ] Indexed, zero impressions → intent/quality review list

## Output
- [ ] Findings table: severity / URL / evidence / fix / owner
- [ ] Unverified list written (what could not be checked and why)
