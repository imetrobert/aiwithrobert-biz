# Common edits — recipes (biz.aiwithrobert.com)

Every recipe ends the same way: run `python3 scripts/check_site.py` and `python3 scripts/check_content_sync.py`
(or just push to `main`: CI rebuilds the bundle, CSS, versions, French page and generated pages, runs both checks and
commits the result). Never hand-edit `fr/index.html`, `js/bundle.js`, `css/styles.css`, `services/`, `articles/`, `fr/services/`,
`fr/articles/`, and never touch the `?v=` numbers.

Rule for any visible text with `data-i18n="key"`: change the SAME English text in `index.html` AND in `js/i18n.js` (en),
and write the French in `js/i18n.js` (fr). Find a key fast: `grep -n "key-name" index.html js/i18n.js`.

## Swap a photo (profile.jpg, hero-business.jpg)
Two photos sit in the repo root: `profile.jpg` (your portrait, About section, 892x910) and `hero-business.jpg` (hero picture, 1600x900). Each has copies the page uses first: `profile.webp`, `hero-business.webp`, and for phones `hero-business-800.jpg` and `hero-business-800.webp`. On GitHub: open the file, Upload files, upload the new photo with the SAME name, same proportions, under about 300 KB. The "Make WebP and smaller copies" workflow rebuilds every other copy in about a minute; never upload those by hand. Alt text: English in `index.html` (`grep -n 'profile.jpg\|hero-business.jpg' index.html`); the French hero alt is set in `scripts/build_fr_page.py` (search `hero-business`), so a changed hero description needs both. The social share image is `og-share-1200x630.png` (separate file).

## Change a price
Keys: `price1-amt` to `price4-amt` (Assessment, Workflow Setup, Team Training, Starter Bundle), `pricing-also` (talks, monthly
support, extra help), `pricing-note`. Edit in `index.html` + `js/i18n.js` (en + fr), then ALSO:
- `llms.txt` Pricing line
- FAQ answer `faq-a-cost` (if it quotes the number)
- `ba-math-text` (before/after section) if the Workflow Setup price ($2,000) changes
- JSON-LD `"price"` / offer fields near the top of `index.html` (and `FR_SUBS` in `scripts/build_fr_page.py` if you reword a JSON-LD string)
- the toolkit's `FX_PRICE` (repo aiwithrobert-toolkit) and the invoicing app's `BUSINESS_SERVICES` (`src/lib/services.js`) must stay equal.
`check_site.py` fails if a home-page price is missing from `llms.txt`.

Fastest way (no line copying): one replace-everywhere block per written form. Example, Workflow Setup $2,000 to $2,500
(English `$2,000`, French `2 000 $` with a plain space):
```
@@@ REPLACE ALL IN: index.html, js/i18n.js, llms.txt
@@@ FIND
$2,000
@@@ REPLACE
$2,500
@@@ END
@@@ REPLACE ALL IN: index.html, js/i18n.js, llms.txt
@@@ FIND
2 000 $
@@@ REPLACE
2 500 $
@@@ END
```
Then check by reading the text map pages `pricing.md` and `price1.md` to `price4.md`
(https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/text/aiwithrobert-biz/INDEX.md) for anything the
blocks miss: the Starter Bundle (`price4-amt`) is a discounted total of the others, so changing one price may mean changing
the bundle price too (ask Robert). Separate change files, one per repo: toolkit `FX_PRICE` (FIND `workflow: 2000,`) and
invoicing `src/lib/services.js` (FIND `rate: 2000.00,`); their own price recipes say more.

## Add or change a before/after example (`#examples`)
Cards use keys `ba1-` to `ba6-` (`-title`, `-before`, `-after`, `-worth`). To add card 7: copy one `<div class="ba-card">` in
`index.html`, add four `ba7-*` keys in `js/i18n.js` (en + fr), keep the "Illustration: N a week, M minutes saved on each, is X hours a week" line
(hours stay inside the "two to three hours" in `ba-math-text`). Examples are illustrations, never client results, and must be doable
on a low-cost plan (no "runs by itself" claims). The grid is three columns, so keep the count a multiple of three. Subtitle key `ba-subtitle` says how many.
Each card has a picture in `img/`: `ba-quote.webp`, `ba-updates.webp`, `ba-followup.webp`, `ba-advisor.webp`, `ba-documents.webp`, `ba-maintenance.webp` (800 px wide WebP, each under 25 KB, `alt=""` because they are decorative, class `ba-img`). To change one, Robert uploads a new WebP on GitHub with the SAME file name and about the same size; free Claude cannot upload images. A new card needs its own picture file and an `<img class="ba-img" ...>` copied from a neighbouring card. No pictures of people or invented clients.

## Add an FAQ
Add `faq-q-<name>` and `faq-a-<name>` in `index.html` (the FAQ section), `js/i18n.js` (en + fr) and the FAQPage JSON-LD in `index.html`
(the French JSON-LD is rebuilt from i18n by `build_fr_page.py`).

## Reword the hero, a section title or a button
`grep -n 'data-i18n="hero-' index.html` (prefixes: `nav-`, `hero-`, `stat-`, `opp-`, `ba-`, `pricing-`/`price1-4-`, `service1-4-`, `process-`/`step1-3-`, `speaking-`,
`about-`/`exp-`, `feas-`/`contact-`, `faq-q-`/`faq-a-`, `footer-`). Meta title/description also live in `js/language.js` and must match `<head>`.

## Change the feasibility check (the one form)
All in `js/feascheck.js`: wording EN/FR (`T`), the booking link and the 3-need limit (`CONFIG`), the verdict fallback table (`SNAPSHOT`).
Live verdicts come from the toolkit ("Publish this table to the website"); only the heading and intro are i18n keys (`feas-title`, `feas-intro`).
The result shows verdicts only, never how-to, conditions, plan comparison or prices.

## Change the booking link / email / phone
Booking link: `BOOKING` in `js/feascheck.js`. Email `biz@aiwithrobert.com` and phone 514-250-8491 repeat in `index.html` (meta, JSON-LD,
asides, contact line, footer NAP), `js/i18n.js`, `js/language.js`, `llms.txt`. `check_site.py` fails on any other phone or email.

## Add or edit a service page or a guide
Edit sources only, never the generated `services/`, `articles/`, `fr/services/`, `fr/articles/` pages: copy in `scripts/pages_data.py`, visuals in `scripts/page_visuals.py`. The shared template `scripts/build_pages.py` serves all 28 pages: do not change it without Robert's approval.
Free Claude cannot run the build. CI runs `build_pages.py` after the merge and rewrites the pages, the `PAGES:START/END` block in `sitemap.xml` and `## More pages` in `llms.txt`; describe the exact lines you changed and ask Robert to open the Build Assets run after merging.
- One entry per page in `PAGES`: `"id"`, `"kind"` (`"service"` or `"article"`), optional `"published": "YYYY-MM-DD"` (becomes datePublished; without it the fallback 2026-11-10 applies, so a NEW guide needs its own go-live date), `"related"` (ids), then `en=dict(...)` and `fr=dict(...)`.
- Each language dict has `slug`, `title`, `desc` (175 characters or fewer or the build fails), `h1`, `intro`, `body`, `faq=[(question, answer), ...]`, plus optional `name` (short name in related links, JSON-LD and llms.txt) and `label` (small gold line above the H1; only the two Training pages use it).
- English and French in the same edit, same structure. The visible FAQ is hand-written HTML inside `body` (under "Frequently asked questions" / "Questions fréquentes") and the FAQPage JSON-LD comes from `faq`: change BOTH, in EN and FR, with identical question and answer text, or the page and its markup disagree. A title, desc or FAQ change is metadata and structured data too.
- Body tokens: `[[GLANCE]]` (At a glance box at the top of an article), `[[FLOW]]` (step strip), `[[KEEP]]` (fine / keep-out card) or `[[PAIRS]]` (two-column card), `[[PROMPT]]` (starter prompt with a Copy button). Each token reads `VISUALS[id][lang]` in `page_visuals.py` (`flow_title`, `steps`, `keep_title`, `fine`, `out`, `prompt_title`, `prompt_hint`; `glance` is set near the end of the file). The nine guides and the Workflow Automation page use these entries: a new guide needs its own VISUALS and `glance` for EN and FR, so copy a similar guide's. The other four service pages (consulting, platforms, agents, training) have no entries: change their wording in the body text in `pages_data.py`.
- Adding, renaming or removing a page id: also update `TARGETS` in `scripts/promo_kit.py` (and `RELATED_PAGES` in `scripts/utils.py` if it is one of the three related links) in `imetrobert/imetrobert.github.io`. Keep slugs, canonical URLs and the redirect folders as they are unless Robert approves a rename.
- Rules unchanged: no prices beyond the home-page starting prices, no invented clients or results, the independence note naming Bell Canada. `dateModified` and the sitemap `lastmod` move by themselves from git history (any merged `pages_data.py` change moves them on every page).

## Capacity (waitlist) mode wording
Inside `js/capacity.js` (CONFIG/COMMON, EN + FR). On/off and schedule are in the toolkit's Site availability. A new inbound button or phone link needs a `data-cap` attribute.

## Logo / colours
Brand navy #11304c, gold #c9a227, gold text #8a6d0b. `logo.svg` is the source, `logo.PNG` the 512x512 export, icons from `scripts/build_favicons.py`
(re-check the 16px icon after re-running it).

## The Briefing (Insights) section

`#insights` (nav item "The Briefing") links to the blog at www.imetrobert.com/blog/, which is branded as this site's newsletter since 2026-11-17.
Wording: `nav-insights`, `insights-*` keys (EN + FR, same rule as everything else). The latest issue title, date and link between
`<!-- INSIGHTS:START/END -->` are baked every 30 minutes from the blog's RSS feed by `scripts/sync_insights.py` (workflow `sync-insights.yml`,
every 30 minutes, or Actions > Sync insights > Run workflow right after an issue is approved). Never edit that block by hand. The blog is English only, so the
FR page shows the English title (its label and note are French). If the blog moves or is renamed: change `FEED` / links in the script and the `utm_source=biz-site` links.

## Change the Law 25 one-page overview (PDFs)
The two PDFs (`downloads/law-25-overview-en.pdf`, `downloads/law-25-apercu-fr.pdf`) are built from `scripts/build_law25_pdfs.py`. Edit the wording in the dict `C` at the top of that file (English and French side by side: `intro`, the six `boxes`, `band`, `cta`, `fine`). Commit to main: the workflow **Build Law 25 PDFs** rebuilds both PDFs and commits them (about 2 minutes; or Actions > Build Law 25 PDFs > Run workflow). Each PDF must stay ONE page: if the text is too long the workflow fails with "page is ... px tall"; shorten the text. Keep it general information, not legal advice, no compliance claim, and check wording against cai.gouv.qc.ca. The guide links to the PDFs from `scripts/pages_data.py` (id `law25`). The logo comes from `logo.PNG`.

## After any content change
Do not edit `<lastmod>` in `sitemap.xml`: `scripts/stamp_dates.py` (CI) sets it from git history. The IndexNow workflow pings search engines on push.

### Published testimonials (added from the toolkit)
`js/testimonials.js` (separate file, NOT in bundle.js, home page only) calls the public Supabase RPC `public_testimonials(site)` and appends the testimonials Robert published in the toolkit's "Testimonials" screen as extra cards in the existing testimonials container (same classes, so styling is inherited).
Only consented, approved wording is ever returned (checked by the database). To remove one, unpublish it in the toolkit, not here. The hand-written testimonial cards in index.html and i18n.js are unchanged. The `?v=` stamp is automatic (scripts/stamp_assets.py).

### Testimonials are no longer hand-written here (2026-11-17)
The hand-written testimonial cards and their i18n keys were removed. The section starts hidden (`display:none` in index.html) and `js/testimonials.js` reveals it when at least one testimonial is published in the toolkit's Testimonials screen. Do not add testimonial text to index.html or i18n.js; add it in the toolkit.
Still hand-written on purpose (AI-facing copies): the Review JSON-LD and the quote in llms.txt on the Seniors site; update them if the wording of a published testimonial changes.

### Testimonials are baked into the page every morning (2026-11-17)
`scripts/sync_testimonials.py` (workflow "Sync testimonials", daily 09:27 UTC and on demand) reads the public RPC `public_testimonials` and writes the cards between `<!-- TESTIMONIALS:START/END -->` in index.html (own "Testimonials" section after Speaking, with a nav link), showing or hiding the section; `fr/index.html` is rebuilt from it. No Review JSON-LD or llms.txt quote here (no Google profile for Business).
Right after publishing or unpublishing in the toolkit: Actions > Sync testimonials > Run workflow. Until then `js/testimonials.js` adds new ones live and skips quotes already in the page. Never edit the baked cards by hand. Offline test: `TESTIMONIALS_JSON=rows.json python3 scripts/sync_testimonials.py`.

### Testimonial language (2026-11-17)
Each testimonial says which language it was written in (`lang`) and may carry an approved translation (`text_alt`, `context_alt`), both set in the toolkit's Testimonials screen. The English page shows English wording and /fr/ shows French. With no translation the original is shown with a small label ("Testimonial in its original language (French)" / "Témoignage dans sa langue d’origine (anglais)", CSS `.testimonial-original`). Same rule in `js/testimonials.js` (`wording()`) and `scripts/sync_testimonials.py` (`pick()`); the sync stores the French cards in a comment after `TESTIMONIALS:END` and `scripts/build_fr_page.py` (`swap_testimonials`) moves them into /fr/. Never edit those by hand; change the label wording in both files.

### Feasibility check: "Something else" (2026-11-17)
Tenth choice with a free-text box (`need_other` + `need_other_text`). The plan question also has "Other (tell me which)" (`plan` = other, name in `plan_other_text`, result says the plan is not in the table yet and shows the common plans). No verdict; the result row says it will be read, with the 1 to 2 business days reply promise only when the site is open (`sOtherOpen`) and no promise at capacity (`sOtherCap`). Reword in the `T` table of `js/feascheck.js` (EN and FR). The typed text is saved on the lead (`extra.need_other_text`) and shown in the toolkit lead note.

## Place names: Montréal leads, Côte Saint-Luc is the home base
Visible area lines (`hero-area-note`, `footer-serving`, `about-summary`) lead with Montréal / le Grand Montréal and mention Côte Saint-Luc only as where Robert is based (the address in the JSON-LD stays Côte Saint-Luc to match the Google Business Profile). Keep that order in new copy, in both languages, and update `llms.txt` and the sitemap `lastmod` when it changes.

## Fix how a page looks on a phone
Styles are split by part of the page; never edit `css/styles.css` (generated from these on push).
- Layout at phone or tablet width: `css/responsive.css` (about 7 KB; breakpoints 1200, 1024 and 768 px). Most phone fixes go here.
- Cards, pricing, testimonials, FAQ, contact and other sections: `css/sections.css` (about 17 KB).
- Top menu and language switch: `css/nav.css`; hero: `css/hero.css`; fonts and shared spacing: `css/base.css`.
All are small enough to open whole: `https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/css/FILE.css`.
Ask Robert for the page address, the phone (iPhone model is enough) and a screenshot or a description of what is wrong.
Prefer adding a rule inside the existing `@media (max-width: 768px)` block of `responsive.css` over changing a desktop rule.
The robot rebuilds `css/styles.css` before its checks. After it is green, Robert force-reloads the page on the phone.
