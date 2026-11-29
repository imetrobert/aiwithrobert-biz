"""page_visuals.py — the three visual blocks on each industry guide (EN + FR).

Used by build_pages.py. A guide body in pages_data.py marks where each block goes with the
tokens [[FLOW]], [[KEEP]] and [[PROMPT]]. A page id missing from VISUALS shows nothing.
All text here is illustration only: no client results, no prices, no compliance claims.
Edit the wording here, then run:  python3 scripts/build_pages.py
"""

UI = {
 "en": dict(copy="Copy prompt", copied="Copied", fine="Fine to use", out="Keep out", you="You",
            note="Illustration of a typical task, not a client result."),
 "fr": dict(copy="Copier le texte", copied="Copié", fine="Sans problème", out="À garder à l’écart", you="Vous",
            note="Illustration d’une tâche courante, et non un résultat de client."),
}

VISUALS = {
 "clinics": {
  "en": dict(
    flow_title="One front-desk task, step by step",
    steps=[("A request comes in", "A patient asks to move an appointment."),
           ("AI drafts", "A reply from your approved wording, in English or French."),
           ("You check", "Your front desk reads and corrects it."),
           ("You send", "From your own booking or email system.")],
    keep_title="What goes in, what stays out",
    fine=["Your own approved reminder and closure wording", "Hours, services, parking and access notes",
          "Your cancellation and late-arrival policy", "The general questions patients ask most"],
    out=["Real patient information, with or without a name", "Charts, test results and diagnoses",
         "Health insurance (RAMQ) or policy numbers", "Anything a patient told you in confidence"],
    prompt_title="Starter prompt: an appointment reminder",
    prompt_hint="Replace the text in capitals with your own approved wording. Never paste a real patient name or any patient information. The placeholders stay in the draft, and you fill them in yourself from your booking system.",
    prompt="You are helping the front desk of a small clinic in Montréal. Write a short, warm appointment reminder, first in English, then in French. Keep it plain and polite. Use [FIRST NAME] and [DATE AND TIME] as placeholders, do not ask for or use any real patient information, and do not invent any detail. Base it on this wording: [PASTE YOUR APPROVED REMINDER HERE]"),
  "fr": dict(
    flow_title="Une tâche d’accueil, étape par étape",
    steps=[("Une demande arrive", "Un patient demande de déplacer son rendez-vous."),
           ("L’IA rédige", "Une réponse à partir de votre texte approuvé, en français ou en anglais."),
           ("Vous vérifiez", "Votre accueil relit et corrige."),
           ("Vous envoyez", "Depuis votre propre système de rendez-vous ou de courriel.")],
    keep_title="Ce qui entre, ce qui reste dehors",
    fine=["Vos textes approuvés de rappel et de fermeture", "Heures, services, stationnement et accès",
          "Votre politique d’annulation et de retard", "Les questions générales les plus fréquentes"],
    out=["Des renseignements réels sur un patient, avec ou sans nom", "Dossiers, résultats d’examens et diagnostics",
         "Numéros d’assurance maladie (RAMQ) ou de police", "Tout ce qu’un patient vous a confié"],
    prompt_title="Texte de départ : un rappel de rendez-vous",
    prompt_hint="Remplacez le texte en majuscules par votre propre texte approuvé. Ne collez jamais le nom d’un vrai patient ni aucun renseignement sur un patient. Les substituts restent dans le brouillon, et vous les remplissez vous-même depuis votre système de rendez-vous.",
    prompt="Vous aidez l’accueil d’une petite clinique de Montréal. Rédigez un court rappel de rendez-vous chaleureux, d’abord en français, puis en anglais. Gardez un ton simple et poli. Utilisez [PRÉNOM] et [DATE ET HEURE] comme substituts, ne demandez ni n’utilisez aucun renseignement réel sur un patient et n’inventez aucun détail. Appuyez-vous sur ce texte : [COLLEZ ICI VOTRE RAPPEL APPROUVÉ]"),
 },
 "offices": {
  "en": dict(
    flow_title="One busy-season task, step by step",
    steps=[("A request comes in", "A client file is still missing a slip."),
           ("AI drafts", "A request built from your checklist template, with placeholders."),
           ("You check", "Names, dates and figures, against the official source."),
           ("You send", "From your own email.")],
    keep_title="What goes in, what stays out",
    fine=["Your year-end checklist", "Your template letters and reminders",
          "The public wording of a form or notice, never a client’s actual letter", "A fictional or blank-template example of your meeting notes"],
    out=["Social insurance numbers", "Account numbers and financial statements",
         "Real client or matter details, even with names removed", "Anything covered by professional secrecy"],
    prompt_title="Starter prompt: a missing-documents request",
    prompt_hint="Replace the text in capitals with your own blank or fictional checklist. Never paste real client names, initials or details.",
    prompt="You are helping a small professional office in Montréal. Draft a polite email asking a client for the documents still missing from this checklist. Write it in English, then in French. Use [CLIENT FIRST NAME] and [DEADLINE] as placeholders. List only the missing items and do not invent any figure, rate or date. Checklist and what was received (blank or fictional, with no real client details): [PASTE YOUR BLANK OR FICTIONAL CHECKLIST HERE]"),
  "fr": dict(
    flow_title="Une tâche de période chargée, étape par étape",
    steps=[("Une demande arrive", "Il manque encore un feuillet au dossier d’un client."),
           ("L’IA rédige", "Une demande bâtie à partir de votre modèle de liste, avec des substituts."),
           ("Vous vérifiez", "Noms, dates et chiffres, contre la source officielle."),
           ("Vous envoyez", "Depuis votre propre courriel.")],
    keep_title="Ce qui entre, ce qui reste dehors",
    fine=["Votre liste de fin d’année", "Vos lettres et rappels modèles",
          "Le texte public d’un formulaire ou d’un avis, jamais la lettre réelle d’un client", "Un exemple fictif ou un modèle vierge de vos notes de rencontre"],
    out=["Les numéros d’assurance sociale", "Les numéros de compte et les états financiers",
         "Des détails réels de client ou de dossier, même sans les noms", "Tout ce qui est couvert par le secret professionnel"],
    prompt_title="Texte de départ : une demande de documents manquants",
    prompt_hint="Remplacez le texte en majuscules par votre propre liste vierge ou fictive. Ne collez jamais de vrais noms, initiales ou détails de client.",
    prompt="Vous aidez un petit bureau professionnel de Montréal. Rédigez un courriel poli demandant à un client les documents qui manquent encore selon cette liste. Écrivez-le en français, puis en anglais. Utilisez [PRÉNOM DU CLIENT] et [DATE LIMITE] comme substituts. Nommez seulement les éléments manquants et n’inventez aucun chiffre, taux ou date. Liste et documents reçus (vierge ou fictive, sans détails réels de client) : [COLLEZ ICI VOTRE LISTE VIERGE OU FICTIVE]"),
 },
 "realestate": {
  "en": dict(
    flow_title="One property-management task, step by step",
    steps=[("A request comes in", "A resident reports a leak."),
           ("AI drafts", "A short work order and a polite reply from a fictional or template message."),
           ("You check", "You confirm the urgency and the contractor."),
           ("You send", "Both, from your own email or system.")],
    keep_title="What goes in, what stays out",
    fine=["Facts about a listing, which you will check", "Your building rules and notice templates",
          "Fictional or blank-template maintenance messages", "A blank or fictional board-minutes template"],
    out=["Actual resident messages and board minutes, even with names removed", "Owner or resident names, unit numbers or phone numbers", "Arrears and payment history",
         "Co-ownership disputes and legal letters", "Keys, access codes and alarm details"],
    prompt_title="Starter prompt: a maintenance request",
    prompt_hint="Replace the text in capitals with your own. Use a fictional or blank-template message, never an actual resident message.",
    prompt="You are helping a property manager in Montréal. Turn the maintenance message below into (1) a short work order for a contractor and (2) a polite reply to the resident, in English and in French, using [RESIDENT NAME] and [UNIT] as placeholders. Do not invent a time, a price or a cause. Mark anything unclear as a question to confirm. Fictional or blank-template message, with no actual resident information: [PASTE THE SAMPLE MESSAGE HERE]"),
  "fr": dict(
    flow_title="Une tâche de gestion d’immeuble, étape par étape",
    steps=[("Une demande arrive", "Un résident signale une fuite."),
           ("L’IA rédige", "Un court bon de travail et une réponse polie à partir d’un message fictif ou d’un modèle."),
           ("Vous vérifiez", "Vous confirmez l’urgence et l’entrepreneur."),
           ("Vous envoyez", "Les deux, depuis votre courriel ou votre système.")],
    keep_title="Ce qui entre, ce qui reste dehors",
    fine=["Des faits sur une annonce, que vous vérifierez", "Le règlement de l’immeuble et vos avis modèles",
          "Des messages d’entretien fictifs ou des modèles vierges", "Un modèle vierge ou fictif de procès-verbal du conseil d’administration"],
    out=["De véritables messages de résidents et procès-verbaux, même sans les noms", "Les noms de propriétaires ou de résidents, numéros d’unité ou de téléphone", "Les arriérés et l’historique de paiement",
         "Les différends de copropriété et les lettres juridiques", "Les clés, les codes d’accès et les détails d’alarme"],
    prompt_title="Texte de départ : une demande d’entretien",
    prompt_hint="Remplacez le texte en majuscules par le vôtre. Utilisez un message fictif ou un modèle vierge, jamais un véritable message de résident.",
    prompt="Vous aidez un gestionnaire d’immeuble à Montréal. Transformez le message d’entretien ci-dessous en (1) un court bon de travail pour un entrepreneur et (2) une réponse polie au résident, en français et en anglais, en utilisant [NOM DU RÉSIDENT] et [UNITÉ] comme substituts. N’inventez ni heure, ni prix, ni cause. Signalez tout ce qui est flou sous forme de question à confirmer. Message fictif ou modèle vierge, sans renseignements réels sur un résident : [COLLEZ ICI LE MESSAGE D’EXEMPLE]"),
 },
}

# Optional keys per page and language: hi (step to highlight, default 2), fine_label / out_label
# (replace "Fine to use" / "Keep out"), pairs_title + left + right + rows (a two-column match card).
VISUALS.update({
 "law25": {
  "en": dict(
    flow_title="Four questions before you paste", hi=1,
    steps=[("Before you paste", "Does the text identify a real person?"),
           ("Use a stand-in", "Use a fictional example or a blank template, not real information with names swapped."),
           ("Check", "Look at the plan's privacy settings."),
           ("Paste", "Only then. Passwords and access codes: never.")],
    prompt_title="Starter prompt: write your one-page AI rule",
    prompt_hint="This starter prompt contains no personal information. Keep your answers general and do not enter real client, patient or employee details. Replace the text in capitals.",
    prompt="Help me write a one-page rule on using AI tools, for a small business of [NUMBER] people in Québec. Use plain language, in English and in French. Cover what staff may enter, what they must never enter, and who to ask when unsure. Do not claim that this rule makes us compliant with Law 25; end with a reminder to check with a qualified advisor."),
  "fr": dict(
    flow_title="Quatre questions avant de coller", hi=1,
    steps=[("Avant de coller", "Le texte permet-il d’identifier une vraie personne?"),
           ("Prenez un substitut", "Utilisez un exemple fictif ou un modèle vierge, pas de vrais renseignements dont on a changé les noms."),
           ("Vérifiez", "Regardez les paramètres de confidentialité du forfait."),
           ("Collez", "Seulement ensuite. Mots de passe et codes d’accès : jamais.")],
    prompt_title="Texte de départ : rédigez votre règle d’une page sur l’IA",
    prompt_hint="Ce texte de départ ne contient aucun renseignement personnel. Gardez vos réponses générales et n’inscrivez aucun renseignement réel sur des clients, des patients ou des employés. Remplacez le texte en majuscules.",
    prompt="Aidez-moi à rédiger une règle d’une page sur l’utilisation des outils d’IA, pour une petite entreprise de [NOMBRE] personnes au Québec. Utilisez un langage simple, en français et en anglais. Précisez ce que le personnel peut saisir, ce qu’il ne doit jamais saisir et qui consulter en cas de doute. Ne prétendez pas que cette règle nous rend conformes à la Loi 25; terminez par un rappel de consulter un conseiller qualifié."),
 },
 "feasibility": {
  "en": dict(
    flow_title="How the free check works", hi=3,
    steps=[("You describe", "Your AI tools, team size and up to three jobs."),
           ("It looks at", "Your plan, the kind of job and whether personal information is involved."),
           ("You get a verdict", "One for each job."),
           ("You decide", "Whether to go further.")],
    keep_title="What it does, what it does not do", fine_label="It does", out_label="It does not",
    fine=["Say whether your plan can do each job", "Look at plan, connectors, API access and third-party services",
          "Ask whether personal information is involved", "Give a verdict for up to three jobs"],
    out=["Promise savings", "Compare vendors", "Quote a price", "Sell you a platform"]),
  "fr": dict(
    flow_title="Comment fonctionne la vérification gratuite", hi=3,
    steps=[("Vous décrivez", "Vos outils d’IA, la taille de l’équipe et jusqu’à trois tâches."),
           ("Elle examine", "Votre forfait, le genre de tâche et la présence de renseignements personnels."),
           ("Vous recevez un verdict", "Un pour chaque tâche."),
           ("Vous décidez", "D’aller plus loin ou non.")],
    keep_title="Ce qu’elle fait, ce qu’elle ne fait pas", fine_label="Elle fait", out_label="Elle ne fait pas",
    fine=["Dire si votre forfait peut faire chaque tâche", "Examiner le forfait, les connecteurs, l’accès API et les services tiers",
          "Demander si des renseignements personnels sont en jeu", "Donner un verdict pour un maximum de trois tâches"],
    out=["Promettre des économies", "Comparer des fournisseurs", "Donner un prix", "Vous vendre une plateforme"]),
 },
 "briefing": {
  "en": dict(
    flow_title="What you get each month", hi=3,
    steps=[("The month's news", "AI developments that matter to a small business, in plain language."),
           ("Your plan", "What the low-cost plans can and cannot do, before you pay."),
           ("Canadian context", "The news and the brands readers already know."),
           ("One next step", "A free feasibility check of a job you have in mind.")]),
  "fr": dict(
    flow_title="Ce que vous recevez chaque mois", hi=3,
    steps=[("Les nouvelles du mois", "Les avancées de l’IA qui comptent pour une petite entreprise, en mots simples."),
           ("Votre forfait", "Ce que les forfaits abordables peuvent et ne peuvent pas faire, avant de payer."),
           ("Contexte canadien", "Les nouvelles et les marques que les lecteurs connaissent déjà."),
           ("Une prochaine étape", "Une vérification de faisabilité gratuite d’une tâche que vous avez en tête.")]),
 },
 "compare": {
  "en": dict(
    flow_title="Choosing in four steps", hi=2,
    steps=[("Look at your work", "Where does your team already work?"),
           ("Pick two or three tasks", "The ones you want help with first."),
           ("Try them", "In the tools you already have access to."),
           ("Keep what works", "Compare the results, then choose.")],
    pairs_title="Where to look first", left="If your team lives in", right="Look first at",
    rows=[("Microsoft 365", "Copilot, built to work alongside your documents, email and calendar"),
          ("Google Workspace", "Gemini, the natural neighbour"),
          ("A browser and a mix of tools", "A general assistant such as ChatGPT or Claude")]),
  "fr": dict(
    flow_title="Choisir en quatre étapes", hi=2,
    steps=[("Regardez votre travail", "Où votre équipe travaille-t-elle déjà?"),
           ("Choisissez deux ou trois tâches", "Celles pour lesquelles vous voulez de l’aide d’abord."),
           ("Essayez-les", "Dans les outils auxquels vous avez déjà accès."),
           ("Gardez ce qui marche", "Comparez les résultats, puis choisissez.")],
    pairs_title="Par où commencer", left="Si votre équipe vit dans", right="Regardez d’abord",
    rows=[("Microsoft 365", "Copilot, conçu pour travailler avec vos documents, courriels et calendrier"),
          ("Google Workspace", "Gemini, le voisin naturel"),
          ("Un navigateur et un mélange d’outils", "Un assistant généraliste comme ChatGPT ou Claude")]),
 },
 "subs": {
  "en": dict(
    flow_title="Getting more from what you already pay for", hi=3,
    steps=[("List", "Every AI subscription, who uses it and how often."),
           ("Name the tasks", "The ones that repeat every week."),
           ("Share good prompts", "Write down what worked, with a fictional example."),
           ("Keep a person in the loop", "For anything that goes to a client.")],
    prompt_title="Starter prompt: turn a good result into a shared prompt",
    prompt_hint="Paste only the wording of a prompt that worked, never real client, patient or employee information, even with names removed. Replace the text in capitals.",
    prompt="Here is a prompt that gave us a good result: [PASTE THE PROMPT WORDING ONLY, WITH NO REAL CLIENT, PATIENT OR EMPLOYEE INFORMATION]. Rewrite it as a reusable template with [PLACEHOLDERS] for the parts that change. Add one example of a good input and a good output, using invented names, and one line saying what a person should check before using the result."),
  "fr": dict(
    flow_title="Tirer plus de ce que vous payez déjà", hi=3,
    steps=[("Faites la liste", "Chaque abonnement d’IA, qui l’utilise et à quelle fréquence."),
           ("Nommez les tâches", "Celles qui reviennent chaque semaine."),
           ("Partagez les bonnes requêtes", "Notez ce qui a marché, avec un exemple fictif."),
           ("Gardez une personne dans la boucle", "Pour tout ce qui va à un client.")],
    prompt_title="Texte de départ : transformez un bon résultat en requête partagée",
    prompt_hint="Collez uniquement le texte d’une requête qui a bien marché, jamais de vrais renseignements sur des clients, des patients ou des employés, même sans les noms. Remplacez le texte en majuscules.",
    prompt="Voici une requête qui nous a donné un bon résultat : [COLLEZ SEULEMENT LE TEXTE DE LA REQUÊTE, SANS AUCUN RENSEIGNEMENT RÉEL SUR DES CLIENTS, DES PATIENTS OU DES EMPLOYÉS]. Réécrivez-la en modèle réutilisable avec des [SUBSTITUTS] pour les parties qui changent. Ajoutez un exemple de bonne entrée et de bonne sortie, avec des noms inventés, et une ligne disant ce qu’une personne doit vérifier avant d’utiliser le résultat."),
 },
 "montreal": {
  "en": dict(
    flow_title="Where to start, in four steps", hi=0,
    steps=[("Run the free check", "Find out what your current plan can do."),
           ("Read your guide", "Clinics, professional offices, or real estate and condos."),
           ("Try one task", "The message you write most often."),
           ("Keep it if it saves time", "Otherwise drop it and try another.")]),
  "fr": dict(
    flow_title="Par où commencer, en quatre étapes", hi=0,
    steps=[("Faites la vérification gratuite", "Voyez ce que votre forfait actuel peut faire."),
           ("Lisez votre guide", "Cliniques, bureaux professionnels, ou immobilier et copropriétés."),
           ("Essayez une tâche", "Le message que vous écrivez le plus souvent."),
           ("Gardez-la si elle fait gagner du temps", "Sinon, laissez-la et essayez-en une autre.")]),
 },
})

# Service pages: process strips and cards that restate only what each page already says.
# note="" hides the "Illustration..." line (these show a process, not an example).
VISUALS.update({
 "automation": {
  "en": dict(note="", flow_title="", flow_label="Three stages: incoming customer request, AI-assisted preparation and organization, human review and approval", flow_cls="flow3", hi=2,
    steps=[("Incoming customer request", "A customer inquiry, document or request arrives."),
           ("AI-assisted preparation and organization", "Information is organized, missing details are identified and a draft is prepared."),
           ("Human review and approval", "You review and approve before important messages are sent or information is changed or shared.")]),
  "fr": dict(note="", flow_title="", flow_label="Trois étapes : demande d’un client, préparation et organisation avec l’aide de l’IA, vérification et approbation humaines", flow_cls="flow3", hi=2,
    steps=[("Demande d’un client", "Une demande, un document ou une question d’un client arrive."),
           ("Préparation et organisation avec l’aide de l’IA", "Les renseignements sont organisés, les informations manquantes repérées et un brouillon est préparé."),
           ("Vérification et approbation humaines", "Vous vérifiez et approuvez avant d’envoyer des communications importantes ou de modifier ou partager des renseignements.")]),
 },
})

# At a glance box on every article (token [[GLANCE]] at the top of each article body).
VISUALS["compare"]["en"]["glance"] = ('At a glance', [("Who it's for", 'Teams of 5 to 20 choosing between ChatGPT, Gemini and Copilot.'), ("What's inside", 'The questions that matter more than feature lists.'), ('Next step', 'Check what the plan you pick can really do with the free feasibility check.')])
VISUALS["compare"]["fr"]["glance"] = ('En bref', [('Pour qui', 'Équipes de 5 à 20 personnes qui hésitent entre ChatGPT, Gemini et Copilot.'), ('Au menu', 'Les questions qui comptent plus que les listes de fonctions.'), ('Prochaine étape', 'Vérifiez ce que le forfait choisi permet vraiment avec la vérification de faisabilité gratuite.')])
VISUALS["subs"]["en"]["glance"] = ('At a glance', [("Who it's for", 'Small teams already paying for AI that use only a fraction of it.'), ("What's inside", 'Five practical steps to get more from what you already pay for.'), ('Next step', 'List every AI subscription, who uses it and how often.')])
VISUALS["subs"]["fr"]["glance"] = ('En bref', [('Pour qui', 'Petites équipes qui paient déjà pour l’IA et n’en utilisent qu’une fraction.'), ('Au menu', 'Cinq étapes pratiques pour tirer plus de ce que vous payez déjà.'), ('Prochaine étape', 'Dressez la liste de chaque abonnement d’IA, de qui l’utilise et à quelle fréquence.')])
VISUALS["feasibility"]["en"]["glance"] = ('At a glance', [("Who it's for", 'Owners unsure whether their AI plan can do the job they have in mind.'), ("What's inside", 'A verdict for each of up to three jobs, before you spend on another tool.'), ('Next step', 'Take the free check. It is a short check, not a sales call.')])
VISUALS["feasibility"]["fr"]["glance"] = ('En bref', [('Pour qui', 'Propriétaires qui ne savent pas si leur forfait d’IA peut faire le travail visé.'), ('Au menu', 'Un verdict pour chacune de trois tâches au plus, avant de dépenser pour un autre outil.'), ('Prochaine étape', 'Faites la vérification gratuite. C’est une courte vérification, pas un appel de vente.')])
VISUALS["briefing"]["en"]["glance"] = ('At a glance', [("Who it's for", 'Owners and managers of small Canadian businesses.'), ("What's inside", 'What the low-cost AI plans can and cannot do, explained once a month.'), ('Next step', 'Each issue ends with one practical next step.')])
VISUALS["briefing"]["fr"]["glance"] = ('En bref', [('Pour qui', 'Propriétaires et gestionnaires de petites entreprises canadiennes.'), ('Au menu', 'Ce que les forfaits d’IA à faible coût peuvent et ne peuvent pas faire, expliqué une fois par mois.'), ('Prochaine étape', 'Chaque numéro se termine par une prochaine étape pratique.')])
VISUALS["law25"]["en"]["glance"] = ('At a glance', [("Who it's for", 'Quebec small businesses whose staff use ChatGPT, Gemini or Copilot.'), ("What's inside", 'What to paste into AI and what to keep out, plus four habits. General guidance, not legal advice.'), ('Next step', 'Download the one-page overview (PDF) at the top of this page.')])
VISUALS["law25"]["fr"]["glance"] = ('En bref', [('Pour qui', 'Petites entreprises québécoises dont le personnel utilise ChatGPT, Gemini ou Copilot.'), ('Au menu', 'Ce qu’on peut coller dans l’IA et ce qu’il faut garder à l’écart, plus quatre habitudes. Information générale, pas un avis juridique.'), ('Prochaine étape', 'Téléchargez l’aperçu d’une page (PDF) en haut de cette page.')])
VISUALS["clinics"]["en"]["glance"] = ('At a glance', [("Who it's for", 'Independent dental, physio, optometry and wellness practices in Montréal.'), ("What's inside", 'Where a low-cost AI plan can lighten front-desk work, and what to keep out of it.'), ('Next step', 'Check what your plan can do with the free feasibility check.')])
VISUALS["clinics"]["fr"]["glance"] = ('En bref', [('Pour qui', 'Cliniques indépendantes de dentisterie, physiothérapie, optométrie et bien-être à Montréal.'), ('Au menu', 'Où un forfait d’IA à faible coût peut alléger le travail de réception, et ce qu’il faut garder à l’écart.'), ('Prochaine étape', 'Vérifiez ce que votre forfait permet avec la vérification de faisabilité gratuite.')])
VISUALS["offices"]["en"]["glance"] = ('At a glance', [("Who it's for", 'Accountants, notaries, lawyers and advisors in offices of one to ten people.'), ("What's inside", 'Client emails, document chasing and recaps, in English and French.'), ('Next step', 'Check what your plan can do with the free feasibility check.')])
VISUALS["offices"]["fr"]["glance"] = ('En bref', [('Pour qui', 'Comptables, notaires, avocats et conseillers dans des bureaux de une à dix personnes.'), ('Au menu', 'Courriels aux clients, relance de documents et comptes rendus, en français et en anglais.'), ('Prochaine étape', 'Vérifiez ce que votre forfait permet avec la vérification de faisabilité gratuite.')])
VISUALS["realestate"]["en"]["glance"] = ('At a glance', [("Who it's for", 'Independent brokers and small property or condo managers in Montréal.'), ("What's inside", 'Bilingual listings, owner notices and meeting minutes.'), ('Next step', 'Check what your plan can do with the free feasibility check.')])
VISUALS["realestate"]["fr"]["glance"] = ('En bref', [('Pour qui', 'Courtiers indépendants et petits gestionnaires d’immeubles ou de copropriétés à Montréal.'), ('Au menu', 'Annonces bilingues, avis aux copropriétaires et procès-verbaux des réunions du conseil d’administration.'), ('Prochaine étape', 'Vérifiez ce que votre forfait permet avec la vérification de faisabilité gratuite.')])
VISUALS["montreal"]["en"]["glance"] = ('At a glance', [("Who it's for", 'Montréal small businesses wondering where to start with AI.'), ("What's inside", 'A map of the guides: the feasibility check, Law 25 and three industries.'), ('Next step', 'Start with the free feasibility check.')])
VISUALS["montreal"]["fr"]["glance"] = ('En bref', [('Pour qui', 'Petites entreprises montréalaises qui se demandent par où commencer avec l’IA.'), ('Au menu', 'Une carte des guides : la vérification de faisabilité, la Loi 25 et trois secteurs.'), ('Prochaine étape', 'Commencez par la vérification de faisabilité gratuite.')])
