#!/usr/bin/env python3
"""build_law25_pdfs.py — builds the Law 25 one-page overview PDFs (English and French).

Outputs (committed; the workflow Build Law 25 PDFs rebuilds them when this file or logo.PNG changes):
  downloads/law-25-overview-en.pdf
  downloads/law-25-apercu-fr.pdf
The wording lives in the dict C below (EN and FR side by side). Edit the text there, push to main,
and the workflow rebuilds both PDFs. The Law 25 guide links to them (scripts/pages_data.py, id law25).
Needs: python3 -m pip install playwright && python3 -m playwright install chromium
Run locally:  python3 scripts/build_law25_pdfs.py
Each PDF must stay ONE letter page: the script stops with an error if a page runs over.
General information, not legal advice; no compliance claim. Check wording against cai.gouv.qc.ca.
"""
import base64, html, sys
from pathlib import Path
E = html.escape
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "downloads"
LOGO = "data:image/png;base64," + base64.b64encode((ROOT / "logo.PNG").read_bytes()).decode()

C={
"en":dict(lang="en",title="Law 25 one-pager, English",tag="FOR BUSINESS",lab="QUÉBEC · LAW 25",h1="Law 25, in plain words",
 intro=("<b>What is Law 25?</b> Québec’s updated privacy law for businesses. Its main rule: if you collect, use or keep personal information about people in Québec, you must protect it, be open about how you use it, and answer for it. "
        "<b>Why you’re hearing about AI:</b> typing a client’s or employee’s details into an AI tool is using that information, and the tool may send it outside Québec. It applies to private-sector enterprises in Québec; there is no general exemption for small businesses, and sole proprietorships can be covered."),
 sub="What the law requires, and what to do about it",
 boxes=[("Be accountable","Name someone in charge of privacy (the owner, by default) and publish their title and contact details on your website."),
        ("Ask clearly, collect less","Tell people what you collect, why, and who gets it, including AI and other outside services. Get their consent and collect only what you need."),
        ("Write it down","Write down how you handle personal information and publish the key points, in plain language, on your website. If you collect it by email, website or app, post a privacy policy too."),
        ("Handle incidents","Keep a register of every incident, such as an email to the wrong person or a hacked account. If serious harm is a real risk, notify the CAI and the people affected."),
        ("Assess before data goes out","Before personal information leaves Québec, or you adopt a new system that handles it, do a privacy impact assessment. An AI tool hosted outside Québec counts."),
        ("Be open about automated decisions","If a decision about a person is made only by automated processing, tell them, and let a human review it.")],
 band="<b style=\"color:#c9a227\">Using AI at work? Three habits.</b> Keep real personal information out of AI tools; use fictional examples or blank templates. Use a business plan and check its privacy settings. Write a one-page rule for staff and train them on it. <b style=\"color:#c9a227\">Penalties:</b> up to $25 million or 4% of worldwide turnover (maximums, not typical).",
 cta="Not sure your AI plan fits these habits? Get a free feasibility check.",site="biz.aiwithrobert.com · biz@aiwithrobert.com",
 fine="General information, not legal advice and not a compliance certification. CAI = Commission d’accès à l’information; official guidance: cai.gouv.qc.ca. AI With Robert for Business is an independent practice of Robert Simon, Greater Montréal."),
"fr":dict(lang="fr",title="Aperçu d’une page sur la Loi 25, français",tag="POUR ENTREPRISES",lab="QUÉBEC · LOI 25",h1="La Loi 25, en mots simples",
 intro=("<b>C’est quoi, la Loi 25?</b> La loi québécoise modernisée sur la protection des renseignements personnels dans le secteur privé. Sa règle principale : si vous recueillez, utilisez ou conservez des renseignements personnels sur des personnes au Québec, vous devez les protéger, être transparent sur leur usage et en répondre. "
        "<b>Pourquoi on vous parle d’IA :</b> inscrire les détails d’un client ou d’un employé dans un outil d’IA, c’est utiliser ces renseignements, et l’outil peut les envoyer hors Québec. Aucune exemption générale pour les petites entreprises; les entreprises individuelles peuvent être visées."),
 sub="Ce que la loi exige, et quoi faire",
 boxes=[("Soyez responsable","Désignez un responsable de la protection des renseignements personnels (le dirigeant, par défaut) et publiez son titre et ses coordonnées sur votre site."),
        ("Soyez clair, recueillez peu","Dites aux gens ce que vous recueillez, pourquoi et qui y a accès, y compris l’IA et les autres services externes. Obtenez leur consentement et ne recueillez que le nécessaire."),
        ("Mettez-le par écrit","Consignez votre façon de gérer les renseignements personnels et publiez l’essentiel sur votre site, en langage simple. Si vous en recueillez par courriel, site ou application, ajoutez une politique de confidentialité."),
        ("Gérez les incidents","Tenez un registre de chaque incident, comme un courriel envoyé à la mauvaise personne ou un compte piraté. Si un préjudice sérieux est un risque réel, avisez la CAI et les personnes concernées."),
        ("Évaluez d’abord les risques","Avant que des renseignements quittent le Québec, ou que vous adoptiez un nouveau système qui les traite, faites une évaluation des facteurs relatifs à la vie privée. Un outil d’IA hébergé hors Québec compte."),
        ("Décisions automatisées","Si une décision sur une personne est prise uniquement par traitement automatisé, informez-la et permettez un examen par un humain.")],
 band="<b style=\"color:#c9a227\">L’IA au travail? Trois habitudes.</b> Gardez les vrais renseignements personnels hors des outils d’IA; utilisez des exemples fictifs ou des modèles vierges. Utilisez un forfait pour entreprise et vérifiez ses paramètres de confidentialité. Rédigez une règle d’une page pour le personnel et formez-le. <b style=\"color:#c9a227\">Sanctions :</b> jusqu’à 25 M$ ou 4 % du chiffre d’affaires mondial (maximums, non habituels).",
 cta="Votre forfait d’IA convient-il à ces habitudes? Obtenez une évaluation gratuite de faisabilité.",site="biz.aiwithrobert.com/fr/ · biz@aiwithrobert.com",
 fine="Information générale, et non un avis juridique ni une attestation de conformité. CAI = Commission d’accès à l’information; consultez cai.gouv.qc.ca. AI With Robert pour entreprises est une pratique indépendante de Robert Simon, Grand Montréal."),
}
def box(i,t,b):
    hi = i in (3,5)
    st = "border:1.5px solid #c9a227;background:#fbf6e3" if hi else "border:1.5px solid #d9cf9f"
    bd = "background:#c9a227;color:#11304c" if hi else "background:#11304c;color:#fff"
    return (f'<div style="{st};border-radius:12px;padding:11px 14px;display:flex;gap:11px">'
            f'<div style="flex:none;width:28px;height:28px;border-radius:50%;{bd};font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center">{i+1}</div>'
            f'<div><div style="font-weight:700;font-size:15px;line-height:1.25;margin-bottom:3px">{E(t)}</div>'
            f'<div style="font-size:13px;line-height:1.45;color:#33485d">{E(b)}</div></div></div>')

def page(c):
    boxes = "\n".join(box(i, t, b) for i, (t, b) in enumerate(c["boxes"]))
    return f'''<!doctype html><html lang="{c["lang"]}"><head><meta charset="utf-8"><title>{E(c["title"])}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>@page{{size:8.5in 11in;margin:0}}html,body{{margin:0;padding:0;font-family:Inter,system-ui,sans-serif}}</style></head><body>
<div style="width:816px;height:1056px;box-sizing:border-box;background:#ffffff;color:#11304c;display:flex;flex-direction:column;font-family:Inter,system-ui,sans-serif">
<div style="background:#11304c;padding:18px 48px;display:flex;align-items:center;justify-content:space-between">
<div style="display:flex;align-items:center;gap:12px">
<div style="width:52px;height:52px;border-radius:10px;background:#ffffff;display:flex;align-items:center;justify-content:center"><img src="{LOGO}" alt="AI With Robert for Business logo" style="width:44px;height:44px;object-fit:contain"></div>
<div style="color:#ffffff;font-weight:700;font-size:17px;line-height:1.15">AI With Robert<div style="color:#c9a227;font-weight:600;font-size:12px;letter-spacing:.04em">{c["tag"]}</div></div>
</div>
<div style="color:#c9a227;font-weight:700;font-size:12px;letter-spacing:.08em">{c["lab"]}</div>
</div>
<div style="padding:28px 48px 0 48px"><h1 style="margin:0;font-size:34px;line-height:1.12;font-weight:800;letter-spacing:-.01em">{E(c["h1"])}</h1></div>
<div style="margin:14px 48px 0 48px;background:#fbf6e3;border:1.5px solid #c9a227;border-radius:12px;padding:14px 18px;font-size:14px;line-height:1.45;color:#11304c">{c["intro"]}</div>
<div style="padding:18px 48px 0 48px;font-weight:700;font-size:13px;letter-spacing:.06em;color:#8a6d0b">{E(c["sub"]).upper()}</div>
<div style="padding:8px 48px 0 48px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px">
{boxes}
</div>
<div style="margin:14px 48px 0 48px;background:#11304c;border-radius:12px;padding:12px 18px;color:#ffffff;font-size:13px;line-height:1.45">{c["band"]}</div>
<div style="flex:1"></div>
<div style="background:#fbf6e3;border-top:2px solid #c9a227;padding:14px 48px 16px 48px;display:flex;flex-direction:column;gap:5px">
<div style="font-weight:700;font-size:14.5px">{E(c["cta"])}</div>
<div style="font-size:13.5px;font-weight:600;color:#8a6d0b">{c["site"]}</div>
<div style="font-size:10.5px;line-height:1.4;color:#5b6b7b">{E(c["fine"])}</div>
</div></div></body></html>'''

def main():
    from playwright.sync_api import sync_playwright
    OUT.mkdir(exist_ok=True)
    names = {"en": "law-25-overview-en.pdf", "fr": "law-25-apercu-fr.pdf"}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for k, c in C.items():
            pg = b.new_page(viewport={"width": 816, "height": 1056})
            pg.set_content(page(c), wait_until="networkidle")
            pg.wait_for_timeout(500)
            h = pg.evaluate("document.body.scrollHeight")
            if h > 1056:
                sys.exit(f"ERROR: the {k} page is {h}px tall (max 1056). Shorten the text in C.")
            pg.pdf(path=str(OUT / names[k]), width="8.5in", height="11in", print_background=True,
                   margin=dict(top="0", right="0", bottom="0", left="0"))
            print("wrote", names[k])
        b.close()

if __name__ == "__main__":
    main()
