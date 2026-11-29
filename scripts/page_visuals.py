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
    out=["Patient names together with health details", "Charts, test results and diagnoses",
         "Health insurance (RAMQ) or policy numbers", "Anything a patient told you in confidence"],
    prompt_title="Starter prompt: an appointment reminder",
    prompt_hint="Replace the text in capitals with your own. Never paste a real patient name.",
    prompt="You are helping the front desk of a small clinic in Montréal. Write a short, warm appointment reminder, first in English, then in French. Keep it plain and polite. Use [FIRST NAME] and [DATE AND TIME] as placeholders and do not invent any detail. Base it on this wording: [PASTE YOUR APPROVED REMINDER HERE]"),
  "fr": dict(
    flow_title="Une tâche d’accueil, étape par étape",
    steps=[("Une demande arrive", "Un patient demande de déplacer son rendez-vous."),
           ("L’IA rédige", "Une réponse à partir de votre texte approuvé, en français ou en anglais."),
           ("Vous vérifiez", "Votre accueil relit et corrige."),
           ("Vous envoyez", "Depuis votre propre système de rendez-vous ou de courriel.")],
    keep_title="Ce qui entre, ce qui reste dehors",
    fine=["Vos textes approuvés de rappel et de fermeture", "Heures, services, stationnement et accès",
          "Votre politique d’annulation et de retard", "Les questions générales les plus fréquentes"],
    out=["Un nom de patient avec des détails de santé", "Dossiers, résultats d’examens et diagnostics",
         "Numéros d’assurance maladie (RAMQ) ou de police", "Tout ce qu’un patient vous a confié"],
    prompt_title="Texte de départ : un rappel de rendez-vous",
    prompt_hint="Remplacez le texte en majuscules par le vôtre. Ne collez jamais le nom d’un vrai patient.",
    prompt="Vous aidez l’accueil d’une petite clinique de Montréal. Rédigez un court rappel de rendez-vous chaleureux, d’abord en français, puis en anglais. Gardez un ton simple et poli. Utilisez [PRÉNOM] et [DATE ET HEURE] comme substituts et n’inventez aucun détail. Appuyez-vous sur ce texte : [COLLEZ ICI VOTRE RAPPEL APPROUVÉ]"),
 },
 "offices": {
  "en": dict(
    flow_title="One busy-season task, step by step",
    steps=[("A request comes in", "A client file is still missing a slip."),
           ("AI drafts", "A request built from your checklist, using initials."),
           ("You check", "Names, dates and figures, against the official source."),
           ("You send", "From your own email.")],
    keep_title="What goes in, what stays out",
    fine=["Your year-end checklist", "Your template letters and reminders",
          "Public wording of a form, with personal details removed", "Your meeting notes, with initials instead of names"],
    out=["Social insurance numbers", "Account numbers and financial statements",
         "Client names together with figures", "Anything covered by professional secrecy"],
    prompt_title="Starter prompt: a missing-documents request",
    prompt_hint="Replace the text in capitals with your own. Use initials, never a client's full name.",
    prompt="You are helping a small professional office in Montréal. Draft a polite email asking a client for the documents still missing from this checklist. Write it in English, then in French. Use [CLIENT FIRST NAME] and [DEADLINE] as placeholders. List only the missing items and do not invent any figure, rate or date. Checklist and what was received: [PASTE YOUR CHECKLIST, WITH INITIALS INSTEAD OF NAMES]"),
  "fr": dict(
    flow_title="Une tâche de période chargée, étape par étape",
    steps=[("Une demande arrive", "Il manque encore un feuillet au dossier d’un client."),
           ("L’IA rédige", "Une demande bâtie à partir de votre liste, avec des initiales."),
           ("Vous vérifiez", "Noms, dates et chiffres, contre la source officielle."),
           ("Vous envoyez", "Depuis votre propre courriel.")],
    keep_title="Ce qui entre, ce qui reste dehors",
    fine=["Votre liste de fin d’année", "Vos lettres et rappels modèles",
          "Le texte public d’un formulaire, sans détails personnels", "Vos notes de rencontre, avec des initiales au lieu des noms"],
    out=["Les numéros d’assurance sociale", "Les numéros de compte et les états financiers",
         "Un nom de client avec des chiffres", "Tout ce qui est couvert par le secret professionnel"],
    prompt_title="Texte de départ : une demande de documents manquants",
    prompt_hint="Remplacez le texte en majuscules par le vôtre. Utilisez des initiales, jamais le nom complet d’un client.",
    prompt="Vous aidez un petit bureau professionnel de Montréal. Rédigez un courriel poli demandant à un client les documents qui manquent encore selon cette liste. Écrivez-le en français, puis en anglais. Utilisez [PRÉNOM DU CLIENT] et [DATE LIMITE] comme substituts. Nommez seulement les éléments manquants et n’inventez aucun chiffre, taux ou date. Liste et documents reçus : [COLLEZ VOTRE LISTE, AVEC DES INITIALES AU LIEU DES NOMS]"),
 },
 "realestate": {
  "en": dict(
    flow_title="One property-management task, step by step",
    steps=[("A request comes in", "A resident reports a leak."),
           ("AI drafts", "A short work order and a polite reply from the message."),
           ("You check", "You confirm the urgency and the contractor."),
           ("You send", "Both, from your own email or system.")],
    keep_title="What goes in, what stays out",
    fine=["Facts about a listing, which you will check", "Your building rules and notice templates",
          "Maintenance messages, with names and unit numbers removed", "Your own board meeting notes"],
    out=["Owner or resident names with unit numbers or phone numbers", "Arrears and payment history",
         "Co-ownership disputes and legal letters", "Keys, access codes and alarm details"],
    prompt_title="Starter prompt: a maintenance request",
    prompt_hint="Replace the text in capitals with your own. Remove names and unit numbers first.",
    prompt="You are helping a property manager in Montréal. Turn the maintenance message below into (1) a short work order for a contractor and (2) a polite reply to the resident, in English and in French. Do not invent a time, a price or a cause. Mark anything unclear as a question to confirm. Message, with names and unit numbers removed: [PASTE THE MESSAGE HERE]"),
  "fr": dict(
    flow_title="Une tâche de gestion d’immeuble, étape par étape",
    steps=[("Une demande arrive", "Un résident signale une fuite."),
           ("L’IA rédige", "Un court bon de travail et une réponse polie à partir du message."),
           ("Vous vérifiez", "Vous confirmez l’urgence et l’entrepreneur."),
           ("Vous envoyez", "Les deux, depuis votre courriel ou votre système.")],
    keep_title="Ce qui entre, ce qui reste dehors",
    fine=["Des faits sur une annonce, que vous vérifierez", "Le règlement de l’immeuble et vos avis modèles",
          "Des messages d’entretien, sans noms ni numéros d’unité", "Vos notes de réunion du conseil"],
    out=["Un nom de propriétaire ou de résident avec un numéro d’unité ou de téléphone", "Les arriérés et l’historique de paiement",
         "Les différends de copropriété et les lettres juridiques", "Les clés, les codes d’accès et les détails d’alarme"],
    prompt_title="Texte de départ : une demande d’entretien",
    prompt_hint="Remplacez le texte en majuscules par le vôtre. Retirez d’abord les noms et les numéros d’unité.",
    prompt="Vous aidez un gestionnaire d’immeuble à Montréal. Transformez le message d’entretien ci-dessous en (1) un court bon de travail pour un entrepreneur et (2) une réponse polie au résident, en français et en anglais. N’inventez ni heure, ni prix, ni cause. Signalez tout ce qui est flou sous forme de question à confirmer. Message, sans noms ni numéros d’unité : [COLLEZ LE MESSAGE ICI]"),
 },
}

# Optional keys per page and language: hi (step to highlight, default 2), fine_label / out_label
# (replace "Fine to use" / "Keep out"), pairs_title + left + right + rows (a two-column match card).
VISUALS.update({
 "law25": {
  "en": dict(
    flow_title="Four questions before you paste", hi=1,
    steps=[("Before you paste", "Does the text identify a real person?"),
           ("Anonymize", "Replace names with Client A and cut what the task does not need."),
           ("Check", "Look at the plan's privacy settings."),
           ("Paste", "Only then. Passwords and access codes: never.")],
    prompt_title="Starter prompt: write your one-page AI rule",
    prompt_hint="Nothing here is personal information, so it is safe to paste. Replace the text in capitals.",
    prompt="Help me write a one-page rule on using AI tools, for a small business of [NUMBER] people in Québec. Use plain language, in English and in French. Cover what staff may enter, what they must never enter, and who to ask when unsure. Do not claim that this rule makes us compliant with Law 25; end with a reminder to check with a qualified advisor."),
  "fr": dict(
    flow_title="Quatre questions avant de coller", hi=1,
    steps=[("Avant de coller", "Le texte permet-il d’identifier une vraie personne?"),
           ("Anonymisez", "Remplacez les noms par Client A et retirez ce dont la tâche n’a pas besoin."),
           ("Vérifiez", "Regardez les paramètres de confidentialité du forfait."),
           ("Collez", "Seulement ensuite. Mots de passe et codes d’accès : jamais.")],
    prompt_title="Texte de départ : rédigez votre règle d’une page sur l’IA",
    prompt_hint="Rien ici n’est un renseignement personnel; vous pouvez le coller. Remplacez le texte en majuscules.",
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
           ("Share good prompts", "Write down what worked, with an example."),
           ("Keep a person in the loop", "For anything that goes to a client.")],
    prompt_title="Starter prompt: turn a good result into a shared prompt",
    prompt_hint="Paste a prompt that worked for you, with names removed. Replace the text in capitals.",
    prompt="Here is a prompt that gave us a good result: [PASTE THE PROMPT, WITH NAMES REMOVED]. Rewrite it as a reusable template with [PLACEHOLDERS] for the parts that change. Add one example of a good input and a good output, using invented names, and one line saying what a person should check before using the result."),
  "fr": dict(
    flow_title="Tirer plus de ce que vous payez déjà", hi=3,
    steps=[("Faites la liste", "Chaque abonnement d’IA, qui l’utilise et à quelle fréquence."),
           ("Nommez les tâches", "Celles qui reviennent chaque semaine."),
           ("Partagez les bonnes requêtes", "Notez ce qui a marché, avec un exemple."),
           ("Gardez une personne dans la boucle", "Pour tout ce qui va à un client.")],
    prompt_title="Texte de départ : transformez un bon résultat en requête partagée",
    prompt_hint="Collez une requête qui a bien marché, sans les noms. Remplacez le texte en majuscules.",
    prompt="Voici une requête qui nous a donné un bon résultat : [COLLEZ LA REQUÊTE, SANS LES NOMS]. Réécrivez-la en modèle réutilisable avec des [SUBSTITUTS] pour les parties qui changent. Ajoutez un exemple de bonne entrée et de bonne sortie, avec des noms inventés, et une ligne disant ce qu’une personne doit vérifier avant d’utiliser le résultat."),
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
 "consulting": {
  "en": dict(note="", flow_title="How the assessment works", hi=3,
    steps=[("We review", "The AI subscriptions you pay for and how they are used."),
           ("We map", "Your processes, and the repetitive tasks that cost the most time."),
           ("You receive", "A prioritized list of opportunities and a practical roadmap."),
           ("You decide", "Whether to go further, on your own or with my help.")]),
  "fr": dict(note="", flow_title="Comment se déroule l’évaluation", hi=3,
    steps=[("Nous passons en revue", "Les abonnements d’IA que vous payez et leur usage."),
           ("Nous cartographions", "Vos processus et les tâches répétitives qui coûtent le plus de temps."),
           ("Vous recevez", "Une liste priorisée d’occasions et une feuille de route pratique."),
           ("Vous décidez", "D’aller plus loin, seul ou avec mon aide.")]),
 },
 "platforms": {
  "en": dict(note="", flow_title="From your tools to your workflows", hi=3,
    steps=[("We look", "At your real tools and tasks first."),
           ("We confirm", "What your plan, connectors and API access can actually do."),
           ("We set up", "Tailored prompts and simple workflows for recurring work."),
           ("You keep", "Plain-language documentation and a walkthrough.")],
    pairs_title="What it depends on, and what I do", left="It depends on", right="What I do",
    rows=[("Your plan", "I confirm what your subscriptions can actually do"),
          ("Connectors and API access", "I explain up front when something needs an extra service or a paid API"),
          ("The software you use every day", "I look at your real tools and tasks first")]),
  "fr": dict(note="", flow_title="De vos outils à vos flux de travail", hi=3,
    steps=[("Nous observons", "D’abord vos vrais outils et vos tâches."),
           ("Nous confirmons", "Ce que votre forfait, vos connecteurs et votre accès API permettent vraiment."),
           ("Nous configurons", "Des requêtes adaptées et des flux simples pour le travail récurrent."),
           ("Vous conservez", "Une documentation en langage simple et une démonstration.")],
    pairs_title="Ce dont cela dépend, et ce que je fais", left="Cela dépend de", right="Ce que je fais",
    rows=[("Votre forfait", "Je confirme ce que vos abonnements permettent vraiment"),
          ("Les connecteurs et l’accès API", "J’explique d’avance quand quelque chose exige un service additionnel ou une API payante"),
          ("Les logiciels que vous utilisez chaque jour", "J’examine d’abord vos vrais outils et vos tâches")]),
 },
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
 "agents": {
  "en": dict(note="", flow_title="How an agent stays under your control", hi=2,
    steps=[("We set limits", "Limits and access to your data are decided up front."),
           ("The agent works", "On a defined job, using the connections your plan includes."),
           ("You approve", "It pauses for approval wherever a decision matters."),
           ("You stay in control", "Nothing important happens without you.")],
    keep_title="When an agent makes sense", fine_label="A good fit when a task is", out_label="Often better without an agent",
    fine=["Frequent", "Well defined", "Tedious"],
    out=["A good prompt", "A simple workflow"]),
  "fr": dict(note="", flow_title="Comment un agent reste sous votre contrôle", hi=2,
    steps=[("Nous fixons les limites", "Les limites et l’accès à vos données sont décidés d’avance."),
           ("L’agent travaille", "Sur une tâche définie, avec les connexions que comprend votre forfait."),
           ("Vous approuvez", "Il s’arrête pour obtenir votre accord là où une décision compte."),
           ("Vous gardez le contrôle", "Rien d’important ne se passe sans vous.")],
    keep_title="Quand un agent a du sens", fine_label="Convient quand une tâche est", out_label="Souvent mieux sans agent",
    fine=["Fréquente", "Bien définie", "Fastidieuse"],
    out=["Une bonne requête", "Un flux de travail simple"]),
 },
 "training": {
  "en": dict(note="", flow_title="How a training session works", hi=3,
    steps=[("We talk", "About your team and your tools; I suggest a format."),
           ("Built around your work", "Your own tasks and tools, not generic examples."),
           ("You practise", "Reusable prompts and workflows, with privacy in mind."),
           ("You maintain it", "Your team learns to improve the workflows itself.")],
    pairs_title="Two ways to go further", left="Option", right="What it is",
    rows=[("Scoped working session", "The core offer for a small team: it produces documentation and configured workflows"),
          ("Employee training", "A separate, optional service for teams that want to go further"),
          ("Language", "English, French, or both, to suit your team")]),
  "fr": dict(note="", flow_title="Comment se déroule une formation", hi=3,
    steps=[("Nous discutons", "De votre équipe et de vos outils; je propose un format."),
           ("Conçue autour de votre travail", "Vos propres tâches et outils, pas des exemples génériques."),
           ("Vous pratiquez", "Des requêtes et flux réutilisables, en pensant à la vie privée."),
           ("Vous l’entretenez", "Votre équipe apprend à améliorer elle-même les flux de travail.")],
    pairs_title="Deux façons d’aller plus loin", left="Option", right="En quoi cela consiste",
    rows=[("Séance de travail ciblée", "L’offre de base pour une petite équipe : elle produit de la documentation et des flux configurés"),
          ("Formation des employés", "Un service distinct et facultatif pour les équipes qui veulent aller plus loin"),
          ("Langue", "Anglais, français ou les deux, selon votre équipe")]),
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
VISUALS["realestate"]["fr"]["glance"] = ('En bref', [('Pour qui', 'Courtiers indépendants et petits gestionnaires d’immeubles ou de copropriétés à Montréal.'), ('Au menu', 'Annonces bilingues, avis aux propriétaires et procès-verbaux d’assemblée.'), ('Prochaine étape', 'Vérifiez ce que votre forfait permet avec la vérification de faisabilité gratuite.')])
VISUALS["montreal"]["en"]["glance"] = ('At a glance', [("Who it's for", 'Montréal small businesses wondering where to start with AI.'), ("What's inside", 'A map of the guides: the feasibility check, Law 25 and three industries.'), ('Next step', 'Start with the free feasibility check.')])
VISUALS["montreal"]["fr"]["glance"] = ('En bref', [('Pour qui', 'Petites entreprises montréalaises qui se demandent par où commencer avec l’IA.'), ('Au menu', 'Une carte des guides : la vérification de faisabilité, la Loi 25 et trois secteurs.'), ('Prochaine étape', 'Commencez par la vérification de faisabilité gratuite.')])
