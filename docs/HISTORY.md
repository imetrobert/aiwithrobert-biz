# History and decisions (for free Claude)

Read this only to learn WHY something is the way it is, or before reversing a decision. The current rules and recipes are in `CLAUDE.md` and `docs/common-edits.md`; always open the real file before editing. Condensed on 2026-12-01 from Robert's working notes. This repo is public, so no personal, financial or account details are kept here. When a significant change is made, add one dated line at the end.

## What this is
biz.aiwithrobert.com, bilingual static site for AI with Robert for Business (same architecture as the Seniors repo). Edit only `index.html` and `js/i18n.js`; generated files are rebuilt by CI.

## Decisions and why
- Prices (CAD before tax, published 2026-11-11): Assessment from $900 (up to 5 people; $1,800 for 6-20), Workflow Setup from $2,000 per workflow (+$500 per condition), Team Training $1,500 up to 10 people (+$100 each extra), Starter Bundle $3,950, talks from $500, monthly support $300, extra help $150/hour. Keep equal in index.html, i18n.js (en+fr), llms.txt, the FAQ cost answer, ba-math-text, the toolkit's FX_PRICE and the invoicing app's BUSINESS_SERVICES.
- Delivery rule: the client must own or buy a paid AI tool (about $30/month per user) and everything sold must be doable on it; wording is limited to what a low-cost plan supports. No "runs by itself" claims.
- Brand casing (2026-11-29): "AI With Robert", "AI With Robert for Business", French "AI With Robert pour entreprises". "AI with Robert for Seniors" and hub references stay lowercase on purpose. Never a blind replace.
- Free feasibility check (js/feascheck.js) replaced the discovery call on 2026-11-12: the only form on the site, automatic on-screen verdicts, no prices or how-to; saves via submit_inquiry (and join_waitlist at capacity). Booking link appears only on the result. Keep the `#feas-check` anchor, field names and utm tags.
- Phone is not advertised prominently (small grey link; stays in JSON-LD). Service area: Montreal's West End first, Greater Montreal second, never "West Island-only". Directories: city level only, no street address or phone.
- Standing rules: automated functionality must not be disrupted (copy and SEO only unless he approves); nothing pushed or deployed without his approval; protect the blog feed, feasibility logic, capacity mode, testimonials, analytics, Supabase, pricing.
- Testimonials come only from the toolkit (daily sync workflow). The Briefing section is baked from the blog every 30 minutes by scripts/sync_insights.py.
- Guides and service pages are generated from scripts/pages_data.py and page_visuals.py (visible FAQ HTML and FAQPage JSON-LD must both change, EN and FR). Law 25 PDFs are built by scripts/build_law25_pdfs.py.
- Analytics: shared GA4 property with Seniors, split by custom dimension Site; events feasibility_submit, phone_click, email_click, booking_click; anonymous counters via js/hits.js.
- Deliberate quirks: FR real-estate slug contains "condos", FR feasibility slug "verification"; no Google Business Profile for Business.

## Free-Claude notes
Free Claude reads only full raw.githubusercontent.com links; add `?r=N` to bypass a stale cache within about 15 minutes of a merge. pages_data.py is about 233 KB and fetches truncate near 100 KB (still worked). Rehearsal jobs 18-20 in the hub's FREE-CLAUDE-REHEARSAL.md passed on free Claude.

- 2026-12-01: the Briefing section did not show the December issue for hours after it was published, because the sync ran only once a day (09:41 UTC) and the issue was approved later. sync-insights.yml now runs every 30 minutes (cron 11,41); it commits only when the feed title changed. A GitHub token to trigger it from the blog repo was avoided on purpose (phone-only upkeep). To force it: Actions, Sync insights, Run workflow.

- 2026-12-01: French "Accueil" tab was not highlighted as active. Cause: highlightNav in js/ui.js only matched sections with an id, so the id-less quick-facts blocks under the hero left nothing active, and it ran before the page settled. Fix (PR #77): it now falls back to Home, skips id-less and hidden sections, and re-runs on load. Not a known issue any more; do not "fix" it again.
- 2026-12-01 (evening): /fr/ Briefing date now in French ("décembre 2026", french_briefing_month() in scripts/build_fr_page.py; build-assets.yml now also runs when build_fr_page.py changes, PR #80 and follow-up). Every repo-wide change for free Claude: big files (index.html, js/i18n.js, js/feascheck.js, scripts/pages_data.py, scripts/build_fr_page.py) are cut into ~25 KB pieces in docs/chunks/ (index docs/chunks/INDEX.md, workflow "Chunks for free Claude"). SEO pass: four guide titles shortened to 52-60 characters (montreal EN/FR, law25 FR, realestate FR) in scripts/pages_data.py; all other pages pass title, description, one h1, canonical, hreflang, JSON-LD, alt text and llms.txt checks.

## 2026-12-02: change-file robot
- Fixes from free Claude now arrive as change files pasted into changes/ (guide: docs/CHANGE-FILES.md in aiwithrobert-root). .github/workflows/apply-changes.yml calls the shared robot, which runs this repo's checks and restarts its build/deploy workflows. Robert never hand-edits code on the iPhone.
- 2026-12-03: new .github/workflows/red-log.yml: when any workflow here fails, the shared robot in aiwithrobert-root writes its error lines to docs/LAST-RED-RUN.md (free Claude reads that instead of Robert copying logs). Change files may use REPLACE ALL IN (same text in many files). The robot rebuilds the bundle, CSS and French page (scripts/build_bundles.sh) before its checks.
- 2026-12-03: price recipe now uses REPLACE ALL IN blocks (EN $2,000 and FR 2 000 $ forms); check_site.py checks ba-math-text against the current price2-amt instead of a fixed $2,000 (rehearsed $2,000 to $2,500 on a copy: passed).
- 2026-12-03: recipe "Fix how a page looks on a phone" added to docs/common-edits.md.
- 2026-12-05: "Clean merged branches" now also runs by itself every Sunday (same file in every repo) and never deletes restore/* branches; before, it only ran when tapped, so about 30 merged branches had piled up across the repos.
- 2026-12-05: first live change-file robot run in this repo (test from the final audit): applied, checked and committed by the robot.
- 2026-12-27: Business rates now have one labelled home (new heading and a note that Seniors tutoring rates do not apply); the ROI line says $60 an hour is an assumed staff cost, not a consulting fee; llms.txt heading says the same. No amount changed.
- 2026-12-27: added a fifth price card (price5-*), One-on-One AI Consult at $175 an hour for sole proprietors and single-owner businesses, and the same rate in llms.txt (approved by Robert). No other price changed.
- 2026-12-27: removed the GST/QST clause from the pricing subtitle (EN, FR) and llms.txt; gave the twelve content images real alt text in English and French (header logo and hub badge stay alt="" as decoration).
- 2026-12-28: pricing subtitle now says packages are fixed-fee and the one-on-one consult is hourly; the "Also available" line says the $150 help is follow-up for package clients; fifth price card centred on desktop.
- 2026-12-28: every published price is now in the home page's LocalBusiness offers (ten offers, plus priceRange), with French versions in FR_SUBS; llms.txt says follow-up help is for clients with a package.
- 2026-12-28: added two local FAQ questions (Côte-Saint-Luc consulting, West End employee training) in English and French, with matching FAQPage data.
- 2026-12-28: added a FAQ entry explaining the free AI feasibility check, linking to it, in English and French with matching FAQPage data.
