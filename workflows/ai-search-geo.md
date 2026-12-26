# Workflow: AI Search / GEO Visibility

Be the source AI answers cite: clear, factual, well-structured pages from a recognisable entity. Google's own guidance is that AI Overviews/AI Mode build on the same fundamentals as Search — there is no separate secret ranking system to game.

## Inputs
- Site + entity facts (who you are, what you do, where) consistent everywhere
- 10–20 real questions customers ask (sales calls, WhatsApp chats, GSC queries)
- Current GSC data: queries, pages earning clicks
- Access to test prompts in Google AI Overviews/AI Mode, ChatGPT, Perplexity

## Tools in this repo
- `templates/content-brief.md` — answer-first page briefs
- `templates/schema-person.json` / `schema-localbusiness.json` — entity clarity
- `workflows/audit.md` — technical foundation (crawlable, indexable, fast)
- `templates/client-report.md` — citation log reporting

## Steps
1. **Foundation check (30 min).** Pages crawlable and indexable, no accidental blocks on AI/search crawlers you want to welcome, clean headings, canonicals right, mobile usable. AI visibility on a broken technical base is decoration.
2. **Entity lock (45 min).** One name, one description, one logo, linked profiles (`sameAs`), About page with real people/credentials, Organization/Person/LocalBusiness schema matching visible facts. AI systems cite entities they can resolve.
3. **Question inventory (45 min).** List customer questions verbatim; group by intent; map each to an existing page or a planned one. Prioritise questions with buying intent and questions you can answer from first-hand experience.
4. **Answer-first pages (per page, 1–2 hrs).** Direct answer in the first paragraph, then evidence: steps, numbers you measured, photos, examples, caveats. Clear H2/H3 question headings, tables/lists where they genuinely help scanning and extraction, dates and author shown, sources cited for external claims.
5. **Original value layer.** What can only you say? Local prices you honour, process photos, case outcomes (real, permitted), tools/calculators, Roman Urdu explanations for local audiences. Commodity AI-rewritten content gives AI systems no reason to cite you over anyone.
6. **Structured data, honestly.** Schema that matches visible content (Article, Product, LocalBusiness, Person, FAQ only where Q&A is visible and eligible). No markup for invisible or invented content.
7. **Citation tracking (monthly, 45 min).** Fixed prompt set per client (same wording each month) across AI Overviews/ChatGPT/Perplexity; log cited/not, source cited instead, date. Report trends, never a fabricated "GEO score". Note: answers vary by session/location — treat as sampling, not measurement.
8. **Iterate.** Cited competitor page → what does it answer better? Improve your page's completeness/evidence, not its keyword density. Refresh dates only when content genuinely changes.

## Decision rules
- If a tactic's only justification is a guru thread, it does not ship. Documented by Google or measured by you, or it stays out.
- `llms.txt`: cheap to add, unproven as a ranking/citation factor — add if trivial, never sell it as a service line.
- Blocking AI crawlers is a business decision (content protection vs visibility); make it deliberately per client, document it, do not drift into it via copied robots.txt.
- AI-written content is allowed by Google when it is helpful and accurate; mass-produced thin pages are spam regardless of who/what wrote them. Human review for facts, always.

## Deliverable
Entity sheet, question-to-page map, answer-first page briefs, schema validated, monthly citation log with prompt set and honest caveats.

## Time estimate
Setup: half day. Per page: 1–2 hrs. Monthly tracking: 45 min/client.

## Pakistan / US notes
- **Pakistan:** Roman Urdu and Urdu questions are underserved by quality content — a clear Roman Urdu answer page can be the citable source locally. WhatsApp-forwarded misinformation is the competitor; be the verifiable answer.
- **US:** AI Overviews compete directly with blue links on informational queries; transactional/local intent still converts via Maps/listings — do not abandon classic local/ecommerce work for GEO theatre.

## Black-hat rejects
Guaranteed AI citations/"#1 in ChatGPT" packages, fake expert personas, mass AI doorway pages, prompt-injection text hidden in pages to manipulate AI answers, buying mentions in listicles presented as editorial, invented statistics formatted to look citable.
