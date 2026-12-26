# Workflow: Local SEO (GBP + Website)

Get a real local business found on Maps and local search, then turn that visibility into calls and WhatsApp messages — without fake reviews or a stuffed business name.

## Inputs
- Verified business facts from the owner: exact signboard name, address/pin or service area, hours, phone/WhatsApp, services actually offered, photos of the real premises/team/work
- GBP access (owner account) or owner present for verification
- Website or landing page URL (or agreement to build one)
- Review link once GBP is live

## Tools in this repo
- `checklists/gbp-launch.md`
- `templates/schema-localbusiness.json`
- `templates/review-ask-roman-urdu.md`
- `templates/title-meta.md` (service/location pages)
- `templates/client-report.md` (monthly numbers)

## Steps
1. **Fact lock (30 min with owner).** Confirm every field; mark unknowns `[VERIFY]`. Nothing publishes with invented hours, prices, staff names or qualifications.
2. **GBP setup (60–90 min).** Name = signboard name only. Most specific primary category available, plus only true secondary categories. Accurate pin or honest service area (never a fake address). Hours incl. special hours, phone, website, services list (real services only), attributes that are true, description written for humans with services + area naturally included.
3. **Photos (30 min).** 15–25 real photos: exterior/signboard, interior, team at work, products/results (consent for faces). No stock photos passed off as the business.
4. **Website alignment (2–4 hrs).** Home + one page per core service + contact/location page. Name/address/phone identical everywhere. Sticky Call + WhatsApp buttons on mobile, prefilled WhatsApp message naming the service. Embedded map, directions/landmark, hours. LocalBusiness schema from template with verified facts; most specific subtype (Dentist, Restaurant, Store…); no self-serving star rating markup.
5. **Review system (30 min setup).** Generate review link + QR for counter/receipt. Owner script: ask every real customer, neutral wording, no incentive, no pressure, no dictating text. Reply to every review, including negative ones, calmly and specifically.
6. **Local content (weekly, 30 min).** One GBP post/week (real offer, real work, useful tip), one Roman Urdu FAQ answered on site per fortnight, short video answering one customer question (see `youtube.md`).
7. **Citations sanity (30 min).** Facebook/Instagram/website/GBP name-phone-address match. Fix mismatches; do not buy citation blasts.
8. **Monthly loop (30 min).** GBP Insights: searches, calls, direction requests; new reviews + rating; WhatsApp enquiries the owner logged. Report with `client-report.md`; adjust services/photos/posts from what people actually searched.

## Decision rules
- No physical location customers visit → service-area business setup; never invent a storefront address to rank in a richer area.
- Category choice: pick the most specific true category, not the highest-volume one. Wrong category = wrong searches + suspension risk.
- Review ask: every customer, same neutral ask. Selectively asking only happy customers ("review gating") is prohibited — do not build it.
- New location → separate GBP + separate location page + separate schema entry. One entry per location.
- Ranking promise: relevance, distance and prominence decide local rank; distance you cannot fake. Sell the work and the numbers you control, never "#1 in Maps".

## Deliverable
Live, verified GBP; aligned website pages with schema validated; review QR + owner script handed over; 30-day content/posting plan; first monthly report baseline.

## Time estimate
Launch: 1 day spread over verification wait. Ongoing: ~2–3 hrs/month per business.

## Pakistan / US notes
- **Pakistan:** WhatsApp is the booking desk — prefilled message, fast owner reply habit, and click-to-chat above the fold beat any form. Roman Urdu queries ("daant ka dard ilaj", "salon Gulgasht") belong in FAQ/service copy naturally. Price-anchor searches ("root canal price Multan") are common: publish starting prices only if the owner will honour them. Cash/JazzCash/Easypaisa acceptance is a real attribute to state if true.
- **US:** review count/velocity and photo freshness are more competitive; call tracking numbers must not break NAP consistency (use GBP call tracking properly, keep the real number in citations); service-area trades need service pages per core service, not per city spam.

## Black-hat rejects
Fake/paid reviews, review incentives, keyword-stuffed business names ("Best Dentist in Multan | …"), fake addresses/virtual offices to game distance, competitor review bombing, GBP suspension-appeal scams, "guaranteed Map Pack" packages.
