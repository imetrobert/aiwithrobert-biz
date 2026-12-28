#!/usr/bin/env python3
"""
build_fr_page.py — generates fr/index.html from index.html + the `fr` table
in js/i18n.js.

WHY THIS EXISTS
───────────────
Until now the French "page" was a JavaScript redirect stub pointing at
`/?lang=fr`, and the French text only ever existed inside js/i18n.js, applied
to the DOM at runtime. That meant:

  * No crawler ever saw a single word of French. Googlebot renders JS, but it
    renders the DEFAULT state — nothing in the page tells it to click the
    language selector, so it indexed the English text and nothing else.
  * ChatGPT/OAI-SearchBot, PerplexityBot and most AI answer engines do not
    execute JavaScript at all. They saw a redirect stub with zero content.
  * `/?lang=fr` canonicalised to `/`, so even if it had been crawled it would
    have been folded into the English page as a duplicate.

Net effect: a bilingual business in a bilingual city had no French search
presence whatsoever. This script fixes that by emitting a real, static,
fully-French HTML page at /fr/ that needs no JavaScript to be readable.

DESIGN
──────
The generated page is a faithful translation of index.html, not a rewrite:
for every element carrying data-i18n="key", the element's inner HTML is
replaced with translations.fr[key] — exactly what language.js does at runtime,
just done ahead of time. So the French page can never drift from the French a
JS visitor sees; both come from the same source strings.

Run after any content change:  python3 scripts/build_fr_page.py
The build-assets GitHub workflow runs this automatically on push to main.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "index.html"
I18N_JS = ROOT / "js" / "i18n.js"
OUT_HTML = ROOT / "fr" / "index.html"

# Void elements have no inner HTML to replace.
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}

ENTRY_RE = re.compile(
    r"""'([a-z0-9-]+)':\s*(?:'((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)"|`((?:[^`\\]|\\.)*)`)"""
)

# Keep FR_TITLE <= 60 chars and FR_DESC <= 155. Both are hard SERP limits:
# past them Bing/Google truncate mid-sentence, and Bing Webmaster Tools raises
# them as SEO errors. The originals (83 and 221 chars) predate this file — they
# lived only in js/language.js, where no crawler ever saw them because /fr/ was
# a redirect stub. Making /fr/ a real page exposed them. check_metadata_agrees()
# keeps these byte-identical to the copies in js/language.js.
FR_TITLE = "AI With Robert pour entreprises — IA pour PME, Montréal"
FR_DESC = ("L’IA concrète pour professionnels indépendants et petites entreprises de Montréal. Commencez par une évaluation gratuite de faisabilité.")
FR_KEYWORDS = ("consultant en intelligence artificielle pour PME, automatisation IA petites entreprises Montréal, intelligence artificielle PME, automatisation des processus d'affaires, formation IA entreprises, optimisation ChatGPT Gemini Copilot Claude, Loi 25 IA")
FR_OG_TITLE = ("AI With Robert pour entreprises — Rentabilisez l’IA")
FR_OG_DESC = ("Consultation en IA et automatisation des flux de travail pour les professionnels indépendants et les petites entreprises de Montréal. Des flux de travail documentés, bâtis autour de votre travail. Commencez par une évaluation gratuite de faisabilité.")

# Strings that live outside data-i18n elements (alt text, aria-labels, skip link,
# JSON-LD). Each (english_as_it_appears_in_index.html, french) pair must match
# exactly once or more — the build fails loudly if index.html drifts.
FR_SUBS = [
    ('src="/img/ba-quote.webp" alt="A hard hat, handwritten site notes, a tape measure and a finished quote with a checkmark"', 'src="/img/ba-quote.webp" alt="Un casque de chantier, des notes manuscrites prises sur place, un ruban à mesurer et une soumission terminée avec une coche"'),
    ('src="/img/ba-updates.webp" alt="A week highlighted in a calendar beside a checklist, with emails going out to clients"', 'src="/img/ba-updates.webp" alt="Une semaine mise en évidence dans un calendrier, à côté d’une liste de tâches, et des courriels envoyés aux clients"'),
    ('src="/img/ba-followup.webp" alt="A phone call turned into a follow-up email and a completed to-do list"', 'src="/img/ba-followup.webp" alt="Un appel téléphonique transformé en courriel de suivi et en liste de tâches complétée"'),
    ('src="/img/ba-advisor.webp" alt="Notes, a bar chart and an open ledger turned into a one-page report"', 'src="/img/ba-advisor.webp" alt="Des notes, un graphique à barres et un registre ouvert réunis en un rapport d’une page"'),
    ('src="/img/ba-documents.webp" alt="A magnifying glass over a stack of documents, with one document checked and sent"', 'src="/img/ba-documents.webp" alt="Une loupe au-dessus d’une pile de documents, dont un est vérifié et envoyé"'),
    ('src="/img/ba-maintenance.webp" alt="A building with one unit highlighted, notes coming in, and a maintenance checklist with a wrench"', 'src="/img/ba-maintenance.webp" alt="Un immeuble dont une unité est mise en évidence, des notes entrantes et une liste d’entretien avec une clé à molette"'),
    ('<a href="#home" class="skip-link">Skip to main content</a>', '<a href="#home" class="skip-link">Passer au contenu principal</a>'),
    ('aria-label="AI With Robert for Business — back to top"', 'aria-label="AI With Robert pour entreprises — retour en haut de la page"'),
    ('aria-label="Language"', 'aria-label="Langue"'),
    ('alt="AI With Robert for Business logo"', 'alt="Logo d’AI With Robert pour entreprises"'),
    ('aria-label="Quick facts — AI With Robert for Business"', 'aria-label="En bref — AI With Robert pour entreprises"'),
    ('aria-label="About AI With Robert for Business — full summary"', 'aria-label="À propos d’AI With Robert pour entreprises — résumé complet"'),
    ('aria-label="Robert Simon quick facts"', 'aria-label="Robert Simon en bref"'),
    ('alt="Robert Simon — AI consultant and trainer for businesses in Montréal"', 'alt="Robert Simon — consultant et formateur en IA pour les entreprises de Montréal"'),
    ('>AI With Robert for Business — Robert Simon</p>', '>AI With Robert pour entreprises — Robert Simon</p>'),
    # JSON-LD
    ('"description": "AI With Robert for Business is an independent AI consulting and automation practice for small businesses and professional practices in Montréal. It helps beginners choose AI tools that fit their needs and budget, and helps owners who already pay for AI subscriptions get more value from them, through opportunity assessments, workflow automation, AI agents and practical training. Bilingual English/French, in person or online."',
     '"description": "AI With Robert pour entreprises est un cabinet indépendant de consultation et d’automatisation en IA pour les petites entreprises et les cabinets professionnels de Montréal. Il aide les débutants à choisir des outils d’IA adaptés à leurs besoins et à leur budget, et aide les dirigeants qui paient déjà des abonnements d’IA à en tirer plus de valeur, grâce à l’évaluation des occasions, à l’automatisation des flux de travail, aux agents IA et à la formation pratique. Bilingue français/anglais, en personne ou en ligne."'),
    ('"disambiguatingDescription": "The business-services branch of AI With Robert, founded by Robert Simon in Côte-Saint-Luc, Quebec. Separate from AI with Robert for Seniors. Unaffiliated with any similarly named AI newsletter or online community."',
     '"disambiguatingDescription": "La branche de services aux entreprises d’AI With Robert, fondée par Robert Simon à Côte-Saint-Luc (Québec). Distincte d’AI with Robert pour aînés. Sans lien avec une infolettre ou une communauté en ligne portant un nom semblable."'),
    ('"name": "AI With Robert for Business — AI Consulting and Automation for Small Businesses in Montréal"', '"name": "AI With Robert pour entreprises — Consultation et automatisation en IA pour petites entreprises à Montréal"'),
    ('"description": "AI consulting and workflow automation for independent professionals and small businesses in Montréal: documented workflows built around your work. Start with a free feasibility check. 514-250-8491."',
     '"description": "Consultation en IA et automatisation des flux de travail pour les professionnels indépendants et les petites entreprises de Montréal : des flux de travail documentés, bâtis autour de votre travail. Commencez par une évaluation gratuite de faisabilité. 514-250-8491."'),
    ('"description": "Review of the AI subscriptions and processes a business already has, to find and prioritize repetitive tasks, estimate time savings and outline a practical roadmap."',
     '"description": "Examen des abonnements d’IA et des processus déjà en place afin de repérer et de prioriser les tâches répétitives, d’estimer les gains de temps et de tracer une feuille de route pratique."'),
    ('"description": "Automation of recurring administrative work, such as incoming documents, quotes and proposals, customer inquiries, reports and follow-ups, using existing subscriptions and affordable tools. Conditions that need extra setup on your plan are quoted up front at $500 each."',
     '"description": "Automatisation du travail administratif récurrent, comme les documents reçus, les soumissions et propositions, les demandes de clients, les rapports et les suivis, à l’aide des abonnements existants et d’outils abordables. Les conditions qui exigent une configuration supplémentaire dans votre forfait sont soumissionnées d’avance à 500 $ chacune."'),
    ('"description": "AI agents and multi-step workflows for defined tasks, with human approval where appropriate; limited to what the client\'s own AI plan supports."',
     '"description": "Agents IA et flux de travail à plusieurs étapes pour des tâches définies, avec approbation humaine au besoin; limité à ce que le forfait d’IA du client permet."'),
    ('"description": "Practical training for teams on the AI tools and workflows in use, including responsible use and Quebec Law 25 awareness. Practical guidance, not legal advice."',
     '"description": "Formation pratique des équipes sur les outils d’IA et les flux de travail en place, y compris l’utilisation responsable et la sensibilisation à la Loi 25 du Québec. Conseils pratiques, et non un avis juridique."'),
    ('"audienceType": "Independent professionals, solo business owners and small businesses of up to 20 people"', '"audienceType": "Professionnels autonomes, propriétaires d’entreprise en solo et petites entreprises de 20 personnes ou moins"'),
    ('"name": "Montréal’s West End, from Côte-Saint-Luc to Pointe-Claire"', '"name": "L’ouest de Montréal, de Côte-Saint-Luc à Pointe-Claire"'),
    ('"name": "Greater Montréal"', '"name": "Grand Montréal"'),
    ('"name": "AI consulting for small businesses in Montréal"', '"name": "Conseil en IA pour petites entreprises à Montréal"'),
    ('"name": "ChatGPT, Gemini and Copilot consulting"', '"name": "Conseil ChatGPT, Gemini et Copilot"'),
    ('"name": "AI workflow automation for small businesses"', '"name": "Automatisation des flux de travail par l’IA"'),
    ('"name": "AI agents for small teams"', '"name": "Agents IA pour petites équipes"'),
    ('"name": "Practical AI staff training"', '"name": "Formation pratique en IA pour les employés"'),
    ('"alternateName": ["AI Opportunity Assessment"]', '"alternateName": ["Évaluation des occasions d’IA"]'),
    ('"alternateName": ["AI Workflow Automation", "AI Workflow Setup"]', '"alternateName": ["Mise en place d’un flux de travail IA"]'),
    ('"url": "https://biz.aiwithrobert.com/services/ai-consulting-small-business-montreal/"', '"url": "https://biz.aiwithrobert.com/fr/services/conseil-ia-petite-entreprise-montreal/"'),
    ('"url": "https://biz.aiwithrobert.com/services/chatgpt-gemini-copilot-consulting/"', '"url": "https://biz.aiwithrobert.com/fr/services/conseil-chatgpt-gemini-copilot/"'),
    ('"url": "https://biz.aiwithrobert.com/services/workflow-automation-small-business/"', '"url": "https://biz.aiwithrobert.com/fr/services/automatisation-flux-de-travail-ia/"'),
    ('"url": "https://biz.aiwithrobert.com/services/ai-agents-for-small-teams/"', '"url": "https://biz.aiwithrobert.com/fr/services/agents-ia-petites-equipes/"'),
    ('"url": "https://biz.aiwithrobert.com/services/practical-ai-staff-training/"', '"url": "https://biz.aiwithrobert.com/fr/services/formation-pratique-ia-employes/"'),
    ('"alternateName": ["AI Agents & Advanced Automation"]', '"alternateName": ["Agents IA et automatisation avancée"]'),
    ('"alternateName": ["Practical AI Training & Enablement", "Team Training Session"]', '"alternateName": ["Formation pratique et accompagnement en IA", "Séance de formation d’équipe"]'),
    ('"description": "Get more value from the affordable AI subscriptions you already pay for, and find out which tool fits which task."', '"description": "Tirez plus de valeur des abonnements d’IA abordables que vous payez déjà et découvrez quel outil convient à quelle tâche."'),
    ('"description": "Practical, hands-on AI sessions for networking groups, chambers and associations.",\n            "url": "https://biz.aiwithrobert.com/"', '"description": "Séances d’IA pratiques pour réseaux d’affaires, chambres de commerce et associations.",\n            "url": "https://biz.aiwithrobert.com/fr/"'),
    ('"name": "Speaking for Business Groups"', '"name": "Conférences pour groupes d’affaires"'),
    ('"jobTitle": "Founder, AI With Robert; AI and digital transformation consultant"', '"jobTitle": "Fondateur, AI With Robert; consultant en IA et en transformation numérique"'),
    ('"name": "One-on-One AI Consult"', '"name": "Consultation individuelle en IA"'),
    ('"description": "Per hour. For a sole proprietor or the single owner of a small business, when you want targeted help instead of a full package."', '"description": "Par heure. Pour un travailleur autonome ou le propriétaire unique d’une petite entreprise, qui veut une aide ciblée plutôt qu’un forfait complet."'),
    ('"name": "Starter Bundle"', '"name": "Forfait de démarrage"'),
    ('"description": "An assessment for up to 5 people, one workflow set up and tested, and one training session for up to 10 people. Instead of $4,400 when bought separately."', '"description": "Une évaluation pour jusqu’à 5 personnes, un flux de travail mis en place et testé, et une séance de formation pour jusqu’à 10 personnes. Au lieu de 4 400 $ si acheté séparément."'),
    ('"name": "Monthly support"', '"name": "Soutien mensuel"'),
    ('"description": "Monthly support, about 2 hours a month."', '"description": "Soutien mensuel, environ 2 heures par mois."'),
    ('"name": "Follow-up help"', '"name": "Aide de suivi"'),
    ('"description": "Hourly follow-up help for clients who already have a package."', '"description": "Aide de suivi à l’heure pour les clients qui ont déjà un forfait."'),
    ('"url": "https://biz.aiwithrobert.com/#pricing"', '"url": "https://biz.aiwithrobert.com/fr/#pricing"'),
    ('"unitText": "workflow"', '"unitText": "flux de travail"'),
    ('"unitText": "hour"', '"unitText": "heure"'),
    ('"unitText": "month"', '"unitText": "mois"'),
    ('"priceRange": "$150 - $3,950 CAD"', '"priceRange": "150 $ à 3 950 $ CAD"'),
]


# ── HTML scanning helpers (stdlib only — no bs4/lxml dependency) ────────────

def tag_end(s: str, i: int) -> int:
    """Index just past the '>' closing the tag that starts at s[i] == '<'.
    Quote-aware so a '>' inside an attribute value doesn't end the tag early."""
    quote = None
    j = i
    while j < len(s):
        c = s[j]
        if quote:
            if c == quote:
                quote = None
        elif c in "\"'":
            quote = c
        elif c == ">":
            return j + 1
        j += 1
    raise ValueError(f"unterminated tag at offset {i}")


def matching_close(s: str, tag: str, pos: int) -> tuple:
    """(start, end) of the </tag> matching an open tag whose content starts at
    pos. Tracks nesting of the same tag name."""
    depth = 1
    i = pos
    open_re = re.compile(r"<" + re.escape(tag) + r"(?=[\s/>])", re.I)
    close_re = re.compile(r"</" + re.escape(tag) + r"\s*>", re.I)
    while i < len(s):
        mo = open_re.search(s, i)
        mc = close_re.search(s, i)
        if not mc:
            raise ValueError(f"no closing </{tag}> after offset {pos}")
        if mo and mo.start() < mc.start():
            depth += 1
            i = tag_end(s, mo.start())
        else:
            depth -= 1
            if depth == 0:
                return mc.start(), mc.end()
            i = mc.end()
    raise ValueError(f"unbalanced <{tag}> after offset {pos}")


def open_tag_start(s: str, attr_pos: int) -> int:
    """Walk back from an attribute position to the '<' that opens its tag."""
    i = s.rfind("<", 0, attr_pos)
    if i == -1:
        raise ValueError("attribute outside any tag")
    return i


def parse_fr_table(js: str) -> dict:
    fr_start = js.index("\n  fr: {")
    out = {}
    for m in ENTRY_RE.finditer(js[fr_start:]):
        val = next(g for g in (m.group(2), m.group(3), m.group(4)) if g is not None)
        out[m.group(1)] = (val.replace("\\'", "'")
                              .replace('\\"', '"')
                              .replace("\\`", "`"))
    return out


# ── Translation pass ───────────────────────────────────────────────────────

def apply_translations(doc: str, fr: dict) -> tuple:
    """Replace inner HTML of every [data-i18n] element with its French string.
    Returns (translated_doc, missing_keys)."""
    edits = []
    missing = []

    for m in re.finditer(r'data-i18n="([a-z0-9-]+)"', doc):
        key = m.group(1)
        if key not in fr:
            missing.append(key)
            continue
        start = open_tag_start(doc, m.start())
        name = re.match(r"<([a-zA-Z][a-zA-Z0-9]*)", doc[start:]).group(1)
        if name.lower() in VOID:
            continue
        inner_start = tag_end(doc, start)
        inner_end, _ = matching_close(doc, name, inner_start)
        edits.append((inner_start, inner_end, fr[key]))

    # placeholder attributes are set, not replaced as inner HTML
    for m in re.finditer(r'data-i18n-placeholder="([a-z0-9-]+)"', doc):
        key = m.group(1)
        if key not in fr:
            missing.append(key)
            continue
        start = open_tag_start(doc, m.start())
        end = tag_end(doc, start)
        # (?<![\w-]) so we match the real placeholder= attribute, not the tail of data-i18n-placeholder=
        ph = re.search(r'(?<![\w-])placeholder="([^"]*)"', doc[start:end])
        if ph:
            edits.append((start + ph.start(1), start + ph.end(1),
                          html.escape(fr[key], quote=True)))

    edits.sort()
    for (a1, b1, _), (a2, _, _) in zip(edits, edits[1:]):
        if b1 > a2:
            raise ValueError("overlapping/nested data-i18n elements — "
                             "generator cannot safely rewrite these")

    for a, b, text in reversed(edits):
        doc = doc[:a] + text + doc[b:]

    return doc, sorted(set(missing))


# ── Head / metadata rewrites ───────────────────────────────────────────────

def rewrite_head(doc: str) -> str:
    def sub1(pattern, repl, s, what):
        # repl is literal text unless it is a callable taking the match. Never put
        # \\1-style backreferences in a string repl: it is inserted verbatim (that
        # is how a literal "\\1" once ended up in the French hero image).
        s2, n = re.subn(pattern, (lambda m: repl(m)) if callable(repl) else (lambda _: repl),
                        s, count=1)
        if n != 1:
            raise ValueError(f"head rewrite failed ({n} matches): {what}")
        return s2

    doc = sub1(r'<html lang="en">', '<html lang="fr">', doc, "html lang")
    doc = sub1(r"<title>.*?</title>",
               f"<title>{FR_TITLE}</title>", doc, "title")
    doc = sub1(r'<meta name="description" content="[^"]*">',
               f'<meta name="description" content="{FR_DESC}">', doc, "description")
    doc = sub1(r'<meta name="keywords" content="[^"]*">',
               f'<meta name="keywords" content="{FR_KEYWORDS}">', doc, "keywords")
    doc = sub1(r'<link rel="canonical" href="[^"]*">',
               '<link rel="canonical" href="https://biz.aiwithrobert.com/fr/">',
               doc, "canonical")

    doc = sub1(r'<meta property="og:url" content="[^"]*">',
               '<meta property="og:url" content="https://biz.aiwithrobert.com/fr/">',
               doc, "og:url")
    doc = sub1(r'<meta property="og:title" content="[^"]*">',
               f'<meta property="og:title" content="{FR_OG_TITLE}">', doc, "og:title")
    doc = sub1(r'<meta property="og:description" content="[^"]*">',
               f'<meta property="og:description" content="{FR_OG_DESC}">',
               doc, "og:description")
    doc = sub1(r'<meta property="og:locale" content="[^"]*">',
               '<meta property="og:locale" content="fr_CA">', doc, "og:locale")
    doc = sub1(r'<meta property="og:locale:alternate" content="[^"]*">',
               '<meta property="og:locale:alternate" content="en_CA">',
               doc, "og:locale:alternate")

    doc = sub1(r'<meta property="twitter:url" content="[^"]*">',
               '<meta property="twitter:url" content="https://biz.aiwithrobert.com/fr/">',
               doc, "twitter:url")
    HERO_ALT_FR = "Propriétaire d’une petite entreprise souriant devant un portable, avec des icônes de temps gagné, d’automatisation, de rapports, de listes de tâches et d’équipe reliées par l’IA"
    doc = sub1(r'(<img src="hero-business\.jpg"[^>]*? alt=")[^"]*(")',
               lambda m: m.group(1) + HERO_ALT_FR + m.group(2),
               doc, "hero alt")
    # alt text, aria-labels, skip link and JSON-LD that live outside data-i18n elements
    for en_s, fr_s in FR_SUBS:
        if en_s not in doc:
            raise ValueError(f"FR_SUBS entry not found in index.html (update FR_SUBS or index.html): {en_s[:80]!r}")
        doc = doc.replace(en_s, fr_s)
    doc = sub1(r'<meta property="og:site_name" content="[^"]*">',
               '<meta property="og:site_name" content="AI With Robert pour entreprises">',
               doc, "og:site_name")
    doc = sub1(r'<meta property="twitter:title" content="[^"]*">',
               f'<meta property="twitter:title" content="{FR_OG_TITLE}">',
               doc, "twitter:title")
    doc = sub1(r'<meta property="twitter:description" content="[^"]*">',
               f'<meta property="twitter:description" content="{FR_OG_DESC}">',
               doc, "twitter:description")

    # WebPage schema: this URL, in French.
    doc = sub1(r'"@type": "WebPage",\n      "@id": "https://biz\.aiwithrobert\.com/",\n'
               r'      "url": "https://biz\.aiwithrobert\.com/",',
               '"@type": "WebPage",\n      "@id": "https://biz.aiwithrobert.com/fr/",\n'
               '      "url": "https://biz.aiwithrobert.com/fr/",',
               doc, "WebPage @id/url")
    doc = sub1(r'"inLanguage": "en",', '"inLanguage": "fr",', doc, "WebPage inLanguage")

    # Footer cross-language anchor points the other way on this page.
    doc = sub1(r'<p style="margin-top:0\.75rem;font-size:0\.95rem;" id="lang-alternate-link">.*?</p>',
               '<p style="margin-top:0.75rem;font-size:0.95rem;" id="lang-alternate-link">'
               '<a href="/" rel="alternate" hreflang="en" lang="en" '
               'style="color:rgba(255,255,255,0.85);">This page in English</a></p>',
               doc, "footer language link")

    # Footer link to the hub opens the French hub page on this page.
    doc = sub1(r'<a data-hub-link href="https://aiwithrobert\.com/"',
               '<a data-hub-link href="https://aiwithrobert.com/fr/"',
               doc, "footer hub link")
    return doc


def rewrite_paths(doc: str) -> str:
    """The French page lives one directory down, so document-relative asset
    references would resolve to /fr/... and 404. Make them root-absolute."""
    # The ?v= on styles/bundle is stamped by scripts/stamp_assets.py: read it from the page.
    versioned = re.findall(r'(?:href|src)="((?:css/styles\.css|js/bundle\.js)\?v=[A-Za-z0-9]+)"', doc)
    assets = versioned + ["logo.PNG", "hero-business.jpg", "hero-business.webp", "hero-business-800.jpg", "hero-business-800.webp", "profile.jpg", "profile.webp", "favicon.ico",
              "favicon-32x32.png", "favicon-16x16.png", "apple-touch-icon.png",
              "icon-192.png", "icon-512.png", "manifest.json"]
    for a in assets:
        # srcset included deliberately: a <picture><source srcset> that 404s
        # fails silently (the browser just falls back to <img src>), so a miss
        # here costs the WebP optimisation without any visible breakage.
        doc = re.sub(r'((?:href|src|srcset)=")' + re.escape(a) + r'(")',
                     r"\1/" + a + r"\2", doc)

    # srcset values with width descriptors ("a.webp 800w, b.webp 1600w"): root-absolute each URL
    def _srcset(m):
        parts = []
        for item in m.group(2).split(","):
            item = item.strip()
            if item and not item.startswith(("/", "http")):
                item = "/" + item
            parts.append(item)
        return m.group(1) + ", ".join(parts) + '"'
    doc = re.sub(r'(srcset=")([^"]*)"', _srcset, doc)

    leftover = set(re.findall(r'(?:href|src|srcset)="((?!https?:|/|#|tel:|mailto:|data:)[^"]+)"', doc))
    if leftover:
        raise ValueError(
            "relative asset path(s) would 404 from /fr/ — add to the assets "
            f"list in rewrite_paths(): {sorted(leftover)}")
    return doc


def build_fr_faq_schema(doc: str, fr: dict) -> str:
    """Rebuild the FAQPage block in French, using the same question order the
    page itself uses so the markup matches the visible content (a Google
    requirement for FAQ structured data)."""
    order = []
    for m in re.finditer(r'data-i18n="faq-q-([a-z0-9-]+)"', doc):
        if m.group(1) not in order:
            order.append(m.group(1))
    if not order:
        raise ValueError("no faq-q-* keys found in page")

    def plain(s: str) -> str:
        s = re.sub(r"<[^>]+>", "", s)
        return html.unescape(s).replace('"', "'").strip()

    items = []
    for slug in order:
        q, a = fr.get(f"faq-q-{slug}"), fr.get(f"faq-a-{slug}")
        if not q or not a:
            continue
        items.append(
            '        {\n'
            '          "@type": "Question",\n'
            f'          "name": "{plain(q)}",\n'
            '          "acceptedAnswer": {\n'
            '            "@type": "Answer",\n'
            f'            "text": "{plain(a)}"\n'
            '          }\n'
            '        }'
        )

    block = (
        '    <script type="application/ld+json">\n'
        '    {\n'
        '      "@context": "https://schema.org",\n'
        '      "@type": "FAQPage",\n'
        '      "inLanguage": "fr",\n'
        '      "mainEntity": [\n'
        + ",\n".join(items) + "\n"
        '      ]\n'
        '    }\n'
        '    </script>'
    )

    pattern = re.compile(
        r'<script type="application/ld\+json">\s*\{\s*"@context": "https://schema\.org",'
        r'\s*"@type": "FAQPage".*?</script>', re.S)
    doc, n = pattern.subn(lambda _: block, doc, count=1)
    if n != 1:
        raise ValueError(f"FAQPage schema block not found (matches={n})")
    return doc


def insert_hreflang_and_banner(doc: str) -> str:
    """Reciprocal hreflang (each page must list the whole set, itself included)
    plus a generated-file warning at the very top."""
    doc = re.sub(
        r'<link rel="alternate" hreflang="en"[^>]*>\s*'
        r'<link rel="alternate" hreflang="fr"[^>]*>\s*'
        r'<link rel="alternate" hreflang="x-default"[^>]*>',
        '<link rel="alternate" hreflang="en" href="https://biz.aiwithrobert.com/">\n'
        '    <link rel="alternate" hreflang="fr" href="https://biz.aiwithrobert.com/fr/">\n'
        '    <link rel="alternate" hreflang="x-default" href="https://biz.aiwithrobert.com/">',
        doc, count=1)

    banner = (
        "<!--\n"
        "  ╔══════════════════════════════════════════════════════════════════╗\n"
        "  ║  GENERATED FILE — DO NOT EDIT BY HAND.                           ║\n"
        "  ║  Built from index.html + the `fr` table in js/i18n.js by         ║\n"
        "  ║  scripts/build_fr_page.py. Edit the French strings in            ║\n"
        "  ║  js/i18n.js and re-run the script; hand edits here are lost on   ║\n"
        "  ║  the next build.                                                 ║\n"
        "  ╚══════════════════════════════════════════════════════════════════╝\n"
        "-->\n"
    )
    return doc.replace("<!DOCTYPE html>\n", "<!DOCTYPE html>\n" + banner, 1)


def check_metadata_agrees(lang_js: str) -> list:
    """language.js swaps <title>/<meta description> at runtime. Those strings
    must match what this script bakes into /fr/ and what sits in index.html's
    <head>, otherwise JS-rendering crawlers and plain-HTML crawlers see two
    different sets of metadata for the same page."""
    problems = []
    for label, expected in (("French title", FR_TITLE), ("French description", FR_DESC)):
        if expected not in lang_js:
            problems.append(
                f"{label} in scripts/build_fr_page.py does not appear in "
                f"js/language.js — update whichever is stale:\n      {expected!r}")

    head = INDEX_HTML.read_text(encoding="utf-8")
    en_title = re.search(r"<title>(.*?)</title>", head).group(1)
    en_desc = re.search(r'<meta name="description" content="([^"]*)">', head).group(1)
    for label, expected in (("English title", en_title), ("English description", en_desc)):
        if expected not in lang_js:
            problems.append(
                f"{label} in index.html <head> does not appear in "
                f"js/language.js — they must match exactly:\n      {expected!r}")

    # Hard SERP limits. Past these, engines truncate mid-sentence and Bing
    # Webmaster Tools reports an SEO error — which is exactly how the original
    # 83-char French title and 221-char description were caught.
    for label, text, limit in (("English title", en_title, 60),
                               ("English description", en_desc, 160),
                               ("French title", FR_TITLE, 60),
                               ("French description", FR_DESC, 160)):
        if len(text) > limit:
            problems.append(
                f"{label} is {len(text)} chars, over the {limit}-char limit — "
                f"search engines will truncate it:\n      {text!r}")
    return problems


def swap_testimonials(doc: str) -> str:
    """Use the French testimonial cards that scripts/sync_testimonials.py stored in a comment after the TESTIMONIALS:END marker."""
    m = re.search(r"<!--TESTIMONIALS_FR:(.*?):TESTIMONIALS_FR-->", doc, re.S)
    if not m:
        return doc
    fr_html = m.group(1).replace("-&#45;", "--")
    doc = doc.replace(m.group(0), "", 1)
    a, b = doc.find("<!-- TESTIMONIALS:START -->"), doc.find("<!-- TESTIMONIALS:END -->")
    if a < 0 or b < a:
        return doc
    return doc[:a + len("<!-- TESTIMONIALS:START -->")] + fr_html + doc[b:]


def drop_english_video(doc: str) -> str:
    """The intro video is English only: leave it off the French page until a French version exists.
    To restore it on /fr/, delete this function and its call in main()."""
    doc = re.sub(r'    <section id="video">.*?</section>\n\n', '', doc, count=1, flags=re.S)
    doc = re.sub(r'    <script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "VideoObject".*?</script>\n', '', doc, count=1, flags=re.S)
    return doc


def french_briefing_month(doc: str) -> str:
    """The Briefing date is written in English by scripts/sync_insights.py ("December 2026");
    show it in French on /fr/ ("décembre 2026")."""
    months = ["January", "February", "March", "April", "May", "June", "July", "August",
              "September", "October", "November", "December"]
    fr = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
          "septembre", "octobre", "novembre", "décembre"]
    def sub(m):
        word, year = m.group(1), m.group(2)
        return f'<span class="insights-date">{fr[months.index(word)]} {year}</span>' if word in months else m.group(0)
    return re.sub(r'<span class="insights-date">([A-Z][a-z]+) (\d{4})</span>', sub, doc)


def main() -> int:
    doc = INDEX_HTML.read_text(encoding="utf-8")
    i18n_src = I18N_JS.read_text(encoding="utf-8")
    fr = parse_fr_table(i18n_src)

    meta_problems = check_metadata_agrees(
        (ROOT / "js" / "language.js").read_text(encoding="utf-8"))
    if meta_problems:
        print("METADATA DRIFT:\n")
        for p in meta_problems:
            print("  - " + p)
        return 1

    doc = drop_english_video(doc)
    doc = swap_testimonials(doc)
    doc = french_briefing_month(doc)
    doc = build_fr_faq_schema(doc, fr)
    doc, missing = apply_translations(doc, fr)
    doc = rewrite_head(doc)
    doc = rewrite_paths(doc)
    doc = insert_hreflang_and_banner(doc)

    if missing:
        print("ERROR — no French translation for: " + ", ".join(missing))
        return 1

    # Guard against replacement artifacts: a stray regex backreference (\\1, \\2 ...)
    # in visible markup, or an <img> that was swallowed by a bad substitution.
    visible = re.sub(r"<script\b.*?</script>", "", doc, flags=re.S)
    artifacts = re.findall(r".{0,30}\\[0-9].{0,30}", visible)
    if artifacts:
        print("ERROR — regex backreference artifacts in output: " + repr(artifacts[:3]))
        return 1
    src_imgs = len(re.findall(r"<img\b", INDEX_HTML.read_text(encoding="utf-8")))
    out_imgs = len(re.findall(r"<img\b", doc))
    if src_imgs != out_imgs:
        print(f"ERROR — <img> count differs (index.html {src_imgs}, fr {out_imgs})")
        return 1

    OUT_HTML.parent.mkdir(exist_ok=True)
    OUT_HTML.write_text(doc, encoding="utf-8")
    print(f"OK — wrote {OUT_HTML.relative_to(ROOT)} "
          f"({len(doc):,} bytes, {len(fr)} French strings applied)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
