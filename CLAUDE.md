# biz.aiwithrobert.com — content editing guide

Static site, same architecture as seniors.aiwithrobert.com (repo imetrobert/aiwithrobert). Edit only
**`index.html`** and **`js/i18n.js`** for content. Never hand-edit generated files:
`fr/index.html`, `js/bundle.js`, `css/styles.css` (CI rebuilds them on push to `main`;
locally: `python3 scripts/build_fr_page.py`).

**After ANY edit run `python3 scripts/check_site.py` and `python3 scripts/check_content_sync.py`** (both print OK or the exact problem; free Claude cannot run them, so CI does after the merge, see "Protected functionality").
Push to `main` and CI does the rest on its own: rebuilds `js/bundle.js` and `css/styles.css`, stamps the `?v=` cache versions
(`scripts/stamp_assets.py`, content hash, never bump by hand), regenerates `fr/index.html` and all service/guide pages, runs both
checks, and commits the result. Step-by-step recipes for the likely edits (change a price, add an example card, new FAQ, reword a
headline, new service page) are in `docs/common-edits.md`: read that instead of exploring.

**Golden rule:** any element with `data-i18n="key"` must have the same English text in `index.html`
and in `js/i18n.js` (`en`), plus a `fr` entry. Check with `python3 scripts/check_content_sync.py`.

Key prefixes: `nav-`, `hero-`, `stat-`, `opp-` (the "already paying for AI" section), `ba-`/`ba1-6-` (before/after examples), `entity-aside`/`geo-summary`,
`service1-5-` (five service cards, each linked to its service page), `guides-` (Guides by industry band), `pricing-`/`price1-4-`, `process-`/`step1-3-`, `video-`,
`insights-` (The Briefing), `testimonials-`, `speaking-`, `about-`/`exp-`, `contact-` (title, subtitle, other; the old contact-form keys were removed), `faq-q-`/`faq-a-`, `footer-`.

Facts repeated for SEO (update all): phone 514-250-8491, email biz@aiwithrobert.com — in `index.html`
(meta, JSON-LD, aside blocks, contact, footer NAP), `js/i18n.js` (en + fr), `js/language.js` (title/description
strings, must match `<head>` and `scripts/build_fr_page.py`), `llms.txt`.

**Freshness dates are automatic:** `scripts/stamp_dates.py` (run by CI) sets the home-page `lastmod` in `sitemap.xml` and the guide/service pages' `lastmod` and `dateModified` from the date of the last real edit (git history, ignoring the bot's `chore:` commits). `PUBLISHED` in the page builder is the fixed first-publication date. Never edit these dates by hand.

Prices: the home-page Pricing section (`pricing-*`, `price1-4-*` keys) is the one place with prices; also in `llms.txt`. Change a price in index.html + js/i18n.js (en+fr) + llms.txt together. The toolkit's Proposal builder has its own copy (FX_PRICE in imetrobert/aiwithrobert-toolkit index.html): keep them equal. The before/after examples section (`#examples`, `ba-*` keys) quotes the Workflow Setup starting price ($2,000) in `ba-math-text`: update it with any price change. Its examples are labelled illustrations, never client results; keep each one to things a low-cost plan can do (no "runs by itself" claims). There is no discovery call: the free feasibility check (`#feas-check`) is every client's first step. Brand: navy #11304c, gold #c9a227, gold text #8a6d0b.
Version strings: never edit the `?v=` values; `scripts/stamp_assets.py` sets them from file contents (CI runs it).
Logo: `logo.svg` is the source; `logo.PNG` a 512×512 transparent export; icons from `scripts/build_favicons.py`
(note: its 16px bulb-only step was written for the blue/teal seniors bubble — re-check the 16px icon if you re-run it
with the gold logo).

**Indexing (live since launch):** pages are indexable (no `noindex`), `sitemap.xml` lists `/` and `/fr/` with hreflang (`lastmod` is set automatically by CI, never by hand), `robots.txt` advertises it, and `.github/workflows/indexnow.yml` pings IndexNow on every content push (key file `<key>.txt` at the repo root must stay published).

If something breaks (red check, wrong result, no access): `docs/if-something-breaks.md` (open it first).

## PROTECTED FUNCTIONALITY (read before any change)
- Never change feasibility, Supabase, capacity/waitlist, testimonials, Briefing sync, analytics, blog integrations, pricing or shared assets without Robert's explicit approval. These are done, not refused: follow the five steps in `docs/CAREFUL-LANE.md` of imetrobert/aiwithrobert-root (https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CAREFUL-LANE.md).
- Copy edits must not change scripts, forms, navigation, IDs, URLs or page structure.
- Preserve English/French parity, source-generation rules and structured data.
- Never edit generated files when an authoritative source and build process exist.
- Work on a branch; review the complete diff and obtain approval before merging.
- Never merge, deploy or delete branches without Robert's explicit authorization.

**Source, then generated** (edit the left, never the right): `index.html` + `js/i18n.js` (en and fr) -> `fr/index.html`, `js/bundle.js`, `css/styles.css`.
`scripts/pages_data.py` + `scripts/page_visuals.py` (template `scripts/build_pages.py`, shared by all 28 pages) -> `services/`, `articles/`, `fr/services/`, `fr/articles/`,
the `PAGES` block of `sitemap.xml` and `## More pages` in `llms.txt`. `scripts/build_law25_pdfs.py` -> `downloads/*.pdf`. The `faisabilite/`, `feasibility/` and `feasability/` redirect pages are hand-edited.

**English/French parity:** every change is made in both languages in the same edit (page content, FAQs, metadata, JSON-LD via `FR_SUBS`). Never change a page id, slug, canonical URL or redirect;
a new or renamed page id also needs the blog repo's `TARGETS` (details in `docs/common-edits.md`, "Add or edit a service page or a guide").

**Brand and area:** the brand is `AI With Robert` (capital W); French `AI With Robert pour entreprises`. Still lowercase on purpose: "AI with Robert for Seniors" / "pour aînés" and main-site/hub references (separate sites),
the `css/nav.css` comment, `logo.svg`, `og-share-1200x630.png`. Never find-and-replace the word "with". Primary service area is Montréal's West End (Côte-Saint-Luc to Pointe-Claire), secondary Greater Montréal; never "West Island only".
The address in the JSON-LD stays "Côte Saint-Luc".

**Release safety on an iPhone:** Robert edits only through GitHub's web pages. Give the exact repo, file path and replacement text, and say what evidence to bring back (the failing line of the Actions run, the changed lines, a screenshot of the live page).
Never say you ran a check, committed or deployed. Build Assets runs only after a push to `main`, not on pull requests, so a wrong change reaches `main` before CI looks at it: before any merge show Robert the complete diff
(source and generated files), the English/French impact and the one-line risk, and wait for his approval. After the merge, separate what is confirmed (the Actions run and the live page he reports) from what you cannot see.

## Gotchas that break things (detail in the longer notes)
- Photos: portrait `profile.jpg` and hero `hero-business.jpg` in the repo root. Upload the new photo with the SAME file name, same proportions (profile 892x910, hero 1600x900), under about 300 KB; the "Make WebP and smaller copies" workflow rebuilds `profile.webp`, `hero-business.webp` and the 800-wide copies. English alt text is in `index.html`; the French hero alt is `HERO_ALT_FR` in `scripts/build_fr_page.py`. Recipe: `docs/common-edits.md` "Swap a photo".
- Hero: the headline is the `<h1>` with key `hero-title` (`index.html` line ~414, `js/i18n.js` en and fr), then `hero-tagline`, `hero-area-note`, `hero-cta`. Find any key with `grep -n 'hero-title' index.html js/i18n.js`. The headline text appears only in those places.
- Reword a JSON-LD string: update the matching `FR_SUBS` entry in `scripts/build_fr_page.py` too, or the build fails.
- Keep the `#feas-check` anchor, the feasibility form field names and the `utm_` tags; renaming a page in `scripts/pages_data.py` also needs the blog repo's `promo_kit.py` TARGETS and `utils.RELATED_PAGES` updated.
- New inbound button or phone link: add a `data-cap` attribute (at-capacity mode).

## Longer notes: `docs/reference.md`
Read only the section you need (`grep -n '^## ' docs/reference.md`):
- Service pages and articles — generated, edit the data file
- The Briefing section (blog link)
- Contact form: removed (history)
- JSON-LD wording changes
- At-capacity mode (waitlist instead of inbound requests)
- Free feasibility check (main call to action)
- Traffic from the blog and QR (utm tags; do not break)

**Law 25 one-page PDFs:** `downloads/law-25-*.pdf` are generated by `scripts/build_law25_pdfs.py` (workflow Build Law 25 PDFs); edit the text in that script, never the PDFs. Recipe: `docs/common-edits.md` "Change the Law 25 one-page overview (PDFs)". Guide visuals (workflow strip, keep-out card, starter prompts) are in `scripts/page_visuals.py`.

Decisions and history (why things are the way they are; read only when asked why or before reversing a decision): `docs/HISTORY.md`.

## Free Claude (raw links only)
Big files are cut into ~25 KB pieces in `docs/chunks/` (index: `docs/chunks/INDEX.md`, rebuilt on every push by the "Chunks for free Claude" workflow). Never fetch a file over 30 KB whole: open the index, then only the piece you need. Edit the real file, never `docs/chunks/`.

## Handing Robert a fix (change files)
Never ask Robert to hand-edit a file on his iPhone. Give the fix as ONE change file (format and rules:
https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md) and tell him to create it in this
repo as `changes/SHORT-NAME.txt`. The "Apply change file" workflow applies it all-or-nothing, runs this repo's checks
(`python3 scripts/check_site.py && python3 scripts/check_content_sync.py`), commits and restarts the build. Copy FIND text from the current file (or its docs/chunks piece), never from memory.
