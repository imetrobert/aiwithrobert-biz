#!/usr/bin/env python3
"""build_pages.py — generates the service pages and articles from scripts/pages_data.py.

Outputs (committed; do not hand-edit):
  services/<slug>/ and articles/<slug>/            English
  fr/services/<slug>/ and fr/articles/<slug>/      Quebec French
and refreshes the PAGES block in sitemap.xml and the "## More pages" section of llms.txt.
Run:  python3 scripts/build_pages.py
"""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pages_data import PAGES
from page_visuals import VISUALS, UI as VUI

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://biz.aiwithrobert.com"
PERSON = "https://www.imetrobert.com/#robert-simon"
BIZ = BASE + "/#business"
PUBLISHED = "2026-11-10"   # default first-publication date; a page can override it with "published" in pages_data.py (verified Toronto-local go-live date); never changes
DATE = "2026-12-01"
EMAIL = "biz@aiwithrobert.com"
E = html.escape

UI = {
 "en": dict(lang="en", home="/", tag="for Business", back="← Back to the main page", related="Related reading",
            switch="Français", sitename="AI With Robert for Business", contact="/#contact",
            cta="Want to know whether your current AI plan can do this? Start with a free feasibility check.", book="Get a free feasibility check", write="Write",
            indep="AI With Robert for Business is an independent practice of Robert Simon. It is not affiliated with, sponsored by or endorsed by any employer, including Bell Canada.",
            byline="By Robert Simon · Greater Montréal", home_label="AI With Robert for Business — home", bc_home="Home",
            area="Greater Montréal", area_primary="Montréal’s West End, from Côte-Saint-Luc to Pointe-Claire", audience="Independent professionals, solo business owners and small businesses of up to 20 people", kinds={"service": "Service", "article": "Article"}),
 "fr": dict(lang="fr", home="/fr/", tag="pour entreprises", back="← Retour à la page principale", related="À lire aussi",
            switch="English", sitename="AI With Robert pour entreprises", contact="/fr/#contact",
            cta="Envie de savoir si votre forfait d’IA actuel peut le faire? Commencez par une évaluation gratuite de faisabilité.", book="Obtenir une évaluation gratuite de faisabilité", write="Écrire",
            indep="AI With Robert pour entreprises est une pratique indépendante de Robert Simon. Elle n’est affiliée à aucun employeur, ni commanditée ou approuvée par aucun d’eux, y compris Bell Canada.",
            byline="Par Robert Simon · Grand Montréal", home_label="AI With Robert pour entreprises — accueil", bc_home="Accueil",
            area="Grand Montréal", area_primary="L’ouest de Montréal, de Côte-Saint-Luc à Pointe-Claire", audience="Professionnels autonomes, propriétaires d’entreprise en solo et petites entreprises de 20 personnes ou moins", kinds={"service": "Service", "article": "Article"}),
}
CSS = """*{box-sizing:border-box}body{margin:0;font:18px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:#11304c;background:#fff}
a{color:#8a6d0b}header{background:#fbf6e3;border-bottom:1px solid #eadfae}.bar{max-width:46rem;margin:0 auto;padding:.7rem 1.1rem;display:flex;align-items:center;justify-content:space-between;gap:1rem}
.brand{display:flex;align-items:center;gap:.6rem;text-decoration:none;color:#11304c;font-weight:700}.brand img{width:44px;height:44px}.brand small{display:block;color:#8a6d0b;font-weight:600;font-size:.8rem}
.lang{font-size:.95rem;font-weight:600}main{max-width:46rem;margin:0 auto;padding:1.6rem 1.1rem 2.5rem}
h1{font-size:1.9rem;line-height:1.25;margin:.2rem 0 .8rem}h2{font-size:1.3rem;margin:1.8rem 0 .5rem;color:#11304c}.meta{color:#5b6b7b;font-size:.9rem;margin:0 0 1rem}
.lead{font-size:1.15rem}li{margin:.3rem 0}.cta{background:#fbf6e3;border:1px solid #eadfae;border-radius:12px;padding:1.1rem 1.2rem;margin:2rem 0}
.cta p{margin:0 0 .7rem;font-weight:600}.btn{display:inline-block;background:#c9a227;color:#11304c;text-decoration:none;font-weight:700;padding:.65rem 1.1rem;border-radius:8px;margin:.2rem .4rem .2rem 0}
.btn.alt{background:#fff;color:#11304c;border:2px solid #c9a227}.rel ul{padding-left:1.1rem}footer{border-top:1px solid #eadfae;background:#fdfaf0;padding:1.2rem 1.1rem;text-align:center;font-size:.85rem;color:#5b6b7b}footer p{max-width:40rem;margin:.3rem auto}
.flow{list-style:none;margin:1rem 0 .4rem;padding:0;display:grid;gap:.7rem;counter-reset:s}
.flow li{position:relative;margin:0;padding:.75rem .9rem .8rem 3.1rem;background:#fff;border:1.5px solid #d9cf9f;border-radius:12px;counter-increment:s}
.flow li:before{content:counter(s);position:absolute;left:.8rem;top:.7rem;width:1.7rem;height:1.7rem;border-radius:50%;background:#11304c;color:#fff;font-weight:700;font-size:.95rem;line-height:1.7rem;text-align:center}
.flow li.hi{background:#fbf6e3;border-color:#c9a227;border-width:2px}.flow li.hi:before{background:#c9a227;color:#11304c}
.flow b{display:block;font-size:1rem;line-height:1.3}.flow span{display:block;font-size:.92rem;line-height:1.4;color:#33485d;margin-top:.15rem}
.flow li+li:after{content:"";position:absolute;left:1.4rem;top:-.72rem;width:2px;height:.72rem;background:#c9a227}
.glance{margin:1rem 0 1.4rem;padding:.8rem 1rem .4rem;background:#fbf6e3;border:2px solid #c9a227;border-radius:12px}.glance h2{font-size:1rem;margin:0 0 .5rem;color:#11304c}.glance dl{margin:0}.glance dt{font-size:.78rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#8a6d0b;margin:.5rem 0 0}.glance dd{margin:.1rem 0 .5rem;font-size:.98rem;line-height:1.45;color:#11304c}
.vnote{font-size:.8rem;color:#5b6b7b;margin:.2rem 0 1.2rem}
.keep{display:grid;gap:.8rem;margin:1rem 0 1.4rem}.keep>div{border-radius:12px;padding:.8rem 1rem .5rem;border:1.5px solid #d9cf9f;background:#fff}
.keep .no{border-color:#b9674a;background:#fdf5f2}.keep h3,.pairs h3{font-size:1rem;margin:0 0 .4rem}
.keep ul{list-style:none;margin:0;padding:0}.keep li{position:relative;padding-left:1.7rem;margin:.35rem 0;font-size:.98rem;line-height:1.45}
.keep li:before{content:"";position:absolute;left:0;top:.28rem;width:1.05rem;height:1.05rem;background:center/contain no-repeat url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Ccircle cx='10' cy='10' r='10' fill='%2311304c'/%3E%3Cpath d='M5.5 10.5l3 3 6-6.5' fill='none' stroke='%23fff' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")}
.keep .no li:before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Ccircle cx='10' cy='10' r='10' fill='%23b9674a'/%3E%3Cpath d='M6.5 6.5l7 7M13.5 6.5l-7 7' fill='none' stroke='%23fff' stroke-width='2.2' stroke-linecap='round'/%3E%3C/svg%3E")}
.pairs{margin:1rem 0 1.4rem;border:1.5px solid #d9cf9f;border-radius:12px;overflow:hidden}.pairs h3{padding:.7rem 1rem 0;margin:0}
.pairs dl{margin:0;padding:.3rem 1rem .8rem}.pairs dt{font-weight:700;margin-top:.6rem;font-size:.95rem}.pairs dd{margin:.1rem 0 0;color:#33485d;font-size:.95rem}.pairs .lab{font-size:.8rem;color:#8a6d0b;font-weight:700;text-transform:uppercase;letter-spacing:.03em;margin:.3rem 0 0}
.prompt{margin:1rem 0 1.4rem;border:1.5px solid #c9a227;border-radius:12px;background:#fbf6e3;padding:.9rem 1rem}.prompt h3{font-size:1rem;margin:0 0 .3rem}.prompt .hint{font-size:.88rem;color:#5b6b7b;margin:0 0 .6rem}
.prompt pre{white-space:pre-wrap;word-wrap:break-word;margin:0 0 .7rem;padding:.7rem .8rem;background:#fff;border:1px solid #eadfae;border-radius:8px;font:.92rem/1.5 ui-monospace,Menlo,Consolas,monospace;color:#11304c}
.prompt button{font:inherit;font-weight:700;font-size:.95rem;background:#c9a227;color:#11304c;border:0;border-radius:8px;padding:.55rem 1rem;cursor:pointer}
@media(min-width:640px){.flow{grid-template-columns:repeat(4,1fr)}.flow li{padding:2.9rem .8rem .8rem}.flow li:before{left:.8rem;top:.75rem}
.flow li+li:after{left:-.72rem;top:1.45rem;width:.72rem;height:2px}.keep{grid-template-columns:1fr 1fr}}
@media(max-width:480px){body{font-size:17px}h1{font-size:1.6rem}}"""

def folder(p, lang):   # services/<slug>/ or articles/<slug>/
    return {"service": "services", "article": "articles"}[p["kind"]]

def url(lang, p):
    d = p[lang]
    return f"{BASE}/{folder(p, lang)}/{d['slug']}/" if lang == "en" else f"{BASE}/fr/{folder(p, lang)}/{d['slug']}/"

COPY_JS = ("<script>document.querySelectorAll('.prompt button').forEach(function(b){b.addEventListener('click',function(){"
  "var t=b.parentNode.querySelector('pre').textContent,d=b.getAttribute('data-done'),o=b.textContent;"
  "function ok(){b.textContent=d;setTimeout(function(){b.textContent=o},1800)}"
  "try{navigator.clipboard.writeText(t).then(ok,function(){})}catch(e){var r=document.createRange();"
  "r.selectNodeContents(b.parentNode.querySelector('pre'));var s=getSelection();s.removeAllRanges();s.addRange(r)}})});</script>")

FLOW3_CSS = "@media(min-width:720px){.flow3{grid-template-columns:repeat(3,1fr);gap:1.2rem}.flow3 li{padding:2.8rem .9rem .9rem}.flow3 li:before{left:.9rem;top:.75rem}.flow3 li+li:after{left:-1.2rem;top:1.6rem;width:1.2rem;height:2px}}"  # only emitted on pages that use the three-stage diagram

LABEL_CSS = ".svc-label{color:#8a6d0b;font-size:.9rem;font-weight:700;letter-spacing:.02em;margin:0 0 .2rem}"  # only emitted on pages that set the optional `label` field

def visual_blocks(lang, pid):
    """Return ({token: html}, needs_copy_script) for one page and language."""
    v = VISUALS.get(pid, {}).get(lang)
    if not v:
        return {}, False
    u = VUI[lang]
    out = {}
    if "glance" in v:
        gt, rows = v["glance"]
        dl = "".join(f"<dt>{E(a)}</dt><dd>{E(b)}</dd>" for a, b in rows)
        out["[[GLANCE]]"] = f'<aside class="glance"><h2>{E(gt)}</h2><dl>{dl}</dl></aside>'
    if "steps" in v:
        hi = v.get("hi", 2)
        cls = lambda i: ' class="hi"' if i == hi else ""
        li = "".join(f'<li{cls(i)}><b>{E(a)}</b><span>{E(b)}</span></li>' for i, (a, b) in enumerate(v["steps"]))
        ft = f'<h2>{E(v["flow_title"])}</h2>\n' if v.get("flow_title") else ""
        fa = f' aria-label="{E(v["flow_label"])}"' if v.get("flow_label") else ""
        out["[[FLOW]]"] = ft + f'<ol class="{"flow " + v["flow_cls"] if v.get("flow_cls") else "flow"}"{fa}>{li}</ol>' + (f'\n<p class="vnote">{E(v.get("note", u["note"]))}</p>' if v.get("note", u["note"]) else '')
    if "fine" in v:
        fl, ol = v.get("fine_label", u["fine"]), v.get("out_label", u["out"])
        f = "".join(f"<li>{E(x)}</li>" for x in v["fine"])
        o = "".join(f"<li>{E(x)}</li>" for x in v["out"])
        out["[[KEEP]]"] = (f'<h2>{E(v["keep_title"])}</h2>\n<div class="keep"><div class="yes"><h3>{E(fl)}</h3><ul>{f}</ul></div>'
                           f'<div class="no"><h3>{E(ol)}</h3><ul>{o}</ul></div></div>')
    if "rows" in v:
        rows = "".join(f'<dt>{E(a)}</dt><dd>{E(b)}</dd>' for a, b in v["rows"])
        out["[[PAIRS]]"] = f'<div class="pairs"><h3>{E(v["pairs_title"])}</h3><p class="lab" style="padding:0 1rem">{E(v["left"])} → {E(v["right"])}</p><dl>{rows}</dl></div>'
    if "prompt" in v:
        out["[[PROMPT]]"] = (f'<div class="prompt"><h3>{E(v["prompt_title"])}</h3><p class="hint">{E(v["prompt_hint"])}</p>'
                             f'<pre>{E(v["prompt"])}</pre><button type="button" data-done="{E(u["copied"])}">{E(u["copy"])}</button></div>')
    return out, "[[PROMPT]]" in out


def render(lang, p):
    d, u = p[lang], UI[lang]
    vis, copy_js = visual_blocks(lang, p['id'])
    body = d['body']
    for tok in ('[[GLANCE]]', '[[FLOW]]', '[[KEEP]]', '[[PAIRS]]', '[[PROMPT]]'):
        body = body.replace(tok, vis.get(tok, ''))
    other = "fr" if lang == "en" else "en"
    here, there = url(lang, p), url(other, p)
    by_id = {x["id"]: x for x in PAGES}
    rel = "".join(f'<li><a href="{url(lang, by_id[i])}">{E(by_id[i][lang].get("name", by_id[i][lang]["h1"]))}</a></li>' for i in p["related"])
    label_html = f'<p class="svc-label">{E(d["label"])}</p>\n' if d.get("label") else ""
    faq = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in d["faq"]]
    if p["kind"] == "service":
        main = {"@type": "Service", "@id": here + "#service", "name": d.get("name", d["h1"]), "description": d["desc"], "url": here,
                "provider": {"@id": BIZ}, "areaServed": [{"@type": "Place", "name": u["area_primary"]}, {"@type": "AdministrativeArea", "name": u["area"]}],
                "audience": {"@type": "BusinessAudience", "audienceType": u["audience"]}, "inLanguage": "en-CA" if lang == "en" else "fr-CA"}
    else:
        main = {"@type": "Article", "@id": here + "#article", "headline": d["h1"], "description": d["desc"],
                "inLanguage": "en-CA" if lang == "en" else "fr-CA", "datePublished": p.get("published", PUBLISHED), "dateModified": DATE,
                "mainEntityOfPage": here, "author": {"@id": PERSON}, "publisher": {"@id": BIZ}, "about": {"@id": BIZ}}
    graph = [main,
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": u["bc_home"], "item": BASE + u["home"]},
        {"@type": "ListItem", "position": 2, "name": d.get("name", d["h1"]), "item": here}]},
      {"@type": "FAQPage", "mainEntity": faq}]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    og_type = "article" if p["kind"] == "article" else "website"
    return f"""<!DOCTYPE html>
<html lang="{u['lang']}">
<head>
<script>try{{var q=location.search;if(/[?&]countme=1/.test(q)||(!/[?&]countme=0/.test(q)&&localStorage.getItem("hits-off")==="1"))window["ga-disable-G-DM4EY880K2"]=true}}catch(e){{}}</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-DM4EY880K2"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-DM4EY880K2',{{site:'business'}});</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#11304c">
<title>{E(d['title'])}</title>
<meta name="description" content="{E(d['desc'])}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="{here}">
<link rel="alternate" hreflang="{lang}" href="{here}">
<link rel="alternate" hreflang="{other}" href="{there}">
<link rel="alternate" hreflang="x-default" href="{url('en', p)}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{E(u['sitename'])}">
<meta property="og:title" content="{E(d['title'])}">
<meta property="og:description" content="{E(d['desc'])}">
<meta property="og:url" content="{here}">
<meta property="og:image" content="{BASE}/og-share-1200x630.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{ld}
</script>
<style>{CSS}{FLOW3_CSS if 'flow flow3' in body else ''}{LABEL_CSS if d.get('label') else ''}</style>
</head>
<body>
<header><div class="bar">
<a class="brand" href="{u['home']}" aria-label="{E(u['home_label'])}"><img src="/logo.PNG" alt="" width="44" height="44"><span>AI With Robert<small>{u['tag']}</small></span></a>
<a class="lang" href="{there}" hreflang="{other}" lang="{other}">{u['switch']}</a>
</div></header>
<main>
<p class="meta">{u['byline']}</p>
{label_html}<h1>{E(d['h1'])}</h1>
<p class="lead">{d['intro']}</p>
{body}
<div class="cta" data-cap="swap"><p>{u['cta']}</p>
<a class="btn" href="{u['contact']}">{u['book']}</a><a class="btn alt" href="mailto:{EMAIL}">{u['write']} {EMAIL}</a></div>
<nav class="rel" aria-label="{u['related']}"><h2>{u['related']}</h2><ul>{rel}</ul></nav>
<p><a href="{u['home']}">{u['back']}</a></p>
</main>
<footer><p>{u['indep']}</p><p data-cap="hide"><a href="mailto:{EMAIL}">{EMAIL}</a></p></footer>
<script defer src="/js/capacity.js?v=4060d069"></script>
<script defer src="/js/hits.js?v=f5526bc8"></script>
{COPY_JS if copy_js else ''}
</body>
</html>
"""

def write_pages():
    for p in PAGES:
        for lang in ("en", "fr"):
            d = p[lang]
            base = ROOT if lang == "en" else ROOT / "fr"
            out = base / folder(p, lang) / d["slug"] / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(render(lang, p), encoding="utf-8")
            assert len(d["desc"]) <= 175, (d["slug"], len(d["desc"]))

def sitemap():
    f = ROOT / "sitemap.xml"; s = f.read_text(encoding="utf-8")
    s = re.sub(r"\n?\s*<!-- PAGES:START -->.*?<!-- PAGES:END -->\n?", "\n", s, flags=re.S)
    blocks = []
    for p in PAGES:
        for lang in ("en", "fr"):
            blocks.append(f"""  <url>
    <loc>{url(lang, p)}</loc>
    <xhtml:link rel="alternate" hreflang="en" href="{url('en', p)}"/>
    <xhtml:link rel="alternate" hreflang="fr" href="{url('fr', p)}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{url('en', p)}"/>
    <lastmod>{DATE}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>""")
    block = "\n  <!-- PAGES:START -->\n" + "\n\n".join(blocks) + "\n  <!-- PAGES:END -->\n"
    s = s.replace("</urlset>", block + "\n</urlset>")
    f.write_text(s, encoding="utf-8")

def llms():
    f = ROOT / "llms.txt"; s = f.read_text(encoding="utf-8")
    s = re.sub(r"\n## More pages\n.*?<!-- PAGES:END -->\n", "\n", s, flags=re.S)
    s = re.sub(r"\n{3,}", "\n\n", s)  # keep reruns idempotent (no blank-line creep)
    lines = ["\n## More pages", "Dedicated pages for each service and common question, each in English and in French:"]
    for p in PAGES:
        lines.append(f"- {p['en'].get('name', p['en']['h1'])}: {url('en', p)} (French: {url('fr', p)})")
    lines.append("<!-- PAGES:END -->")
    marker = "\n## Independence"
    assert marker in s
    s = s.replace(marker, "\n".join(lines) + "\n" + marker, 1)
    f.write_text(s, encoding="utf-8")

if __name__ == "__main__":
    write_pages(); sitemap(); llms()
    print("OK — wrote", len(PAGES) * 2, "pages, sitemap.xml and llms.txt updated")
