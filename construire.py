"""Génère l'aperçu local (apercu/) et le contenu WordPress en blocs Gutenberg (wordpress.json)."""
import json
import os
import re

from contenu import BLOCS, CERT, COMP, COURT, CR, FLUX, INFO, SOURCES

ICI = os.path.dirname(os.path.abspath(__file__))


def bloc(nom, html, attrs=None):
    a = " " + json.dumps(attrs, ensure_ascii=False) if attrs else ""
    return f"<!-- wp:{nom}{a} -->\n{html}\n<!-- /wp:{nom} -->\n"


def H(t, n=2):
    return bloc("heading", f'<h{n} class="wp-block-heading">{t}</h{n}>', None if n == 2 else {"level": n})


def P(t, c=None):
    return bloc("paragraph", f'<p class="{c}">{t}</p>' if c else f"<p>{t}</p>", {"className": c} if c else None)


def L(items):
    return bloc("list", '<ul class="wp-block-list">' + "".join(bloc("list-item", f"<li>{i}</li>") for i in items) + "</ul>")


def T(lignes, tete=None, c=None):
    attrs = {"hasFixedLayout": False}
    if c:
        attrs["className"] = c
    th = "<thead><tr>" + "".join(f"<th>{x}</th>" for x in tete) + "</tr></thead>" if tete else ""
    tb = "<tbody>" + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in l) + "</tr>" for l in lignes) + "</tbody>"
    return bloc("table", f'<figure class="wp-block-table{" " + c if c else ""}"><table>{th}{tb}</table></figure>', attrs)


def A(slug, t=None):
    return f'<a href="{{{{{slug}}}}}">{t or CR[slug]["titre"]}</a>'


def contenu(x):
    return "".join(P(b) if isinstance(b, str) else L(b) if isinstance(b, list) else T(b["r"], b["h"]) for b in x)


def R(date, titre, texte):
    return date, f"<strong>{titre}</strong><br>{texte}"


def G(c, inner):
    return bloc("group", f'<div class="wp-block-group {c}">{inner}</div>', {"className": c, "layout": {"type": "default"}})


def B(*liens):
    """Rangée de boutons : (adresse, texte, principal ou non)."""
    return P("".join(f'<a class="btn{"" if p else " sec"}" href="{u}">{t}</a>' for u, t, p in liens), "btns")


GIT = "https://github.com/Amine-Pro-1/"
LINKEDIN = "https://www.linkedin.com/in/mohamed-amine-hidaoui-440239452/"


def liste(annee):
    o = ""
    for s, c in CR.items():
        if c["annee"] == annee:
            nom, tech, depot = INFO[s]
            o += G("projet", H(A(s, nom), 3) + P(c["dates"], "date") + P(c["res"], "res") + P(tech, "tech")
                   + P(A(s, "Compte rendu") + (f'<a class="ext" href="{GIT}{depot}">GitHub</a>' if depot else ""), "liens"))
    return G("projets", o)


def barres(lignes, maxi, unite=""):
    """Barres horizontales en HTML : libellé, barre, valeur."""
    return T([(t, f'<span class="barre" style="width:{v / maxi * 100:.0f}%"></span>', f"{v}{unite}") for t, v in lignes], c="barres")


pages = {}

# --- Comptes rendus
for s, c in CR.items():
    depot = INFO[s][2]
    o = H(c["titre"], 1) + P(c["res"], "lead")
    if depot:
        o += B((GIT + depot, "Voir le code sur GitHub", True))
    o += T([("Période", c["dates"])] + c["fiche"], c="fiche")
    for t, b in c["sec"]:
        o += H(t) + contenu(b)
    o += H("Compétences mobilisées") + L([f'<a href="{{{{cat:{k}}}}}">{COMP[k]}</a>' for k in c["comp"].split()])
    o += P(A("stages", "Retour aux stages") if c["annee"] == "s1" else A("projets", "Retour aux projets"), "bas")
    pages[s] = (c["titre"], o)

# --- Accueil : présentation courte
pages["accueil"] = ("Accueil", "".join([
    G("hero", H("Développement web, bases de données et API", 1)
      + P("Portfolio d’un étudiant en BTS SIO, option SLAM. Il réunit des applications PHP, des API Node.js et un outil interne créé en entreprise.", "lead")
      + B(("{{projets}}", "Voir les projets", True), ("{{cv}}", "Consulter le CV", False))),
    H("Parcours de professionnalisation"),
    T([
        R("2025", "Baccalauréat STI2D", "Mention assez bien, lycée Albert Camus, Fréjus."),
        R("2025 – 2026", "BTS SIO, première année", "Bases du développement, PHP objet, SQL et premiers projets en équipe."),
        R("Mai – juin 2026", "Stage chez Planisphère Info", f"Migration GitLab portant sur 68 projets et création d’une {A('karlia', 'application reliée au CRM Karlia')}."),
        R("2026 – 2027", "BTS SIO, deuxième année", f"API REST, authentification, tests et mise en ligne, avec l’{A('api-pokedex', 'API Pokédex')}."),
        R("Janvier – février 2027", "Second stage chez Planisphère Info", "À venir : suite de l’application interne."),
    ], c="parcours frise"),
    H("Dans ce portfolio"),
    G("acces", "".join(G("acc", H(A(s, t), 3) + P(d)) for s, t, d in [
        ("projets", "Projets", "Le contexte, le travail réalisé et le code de chaque projet."),
        ("stages", "Stages", "Les missions menées en entreprise et leurs résultats."),
        ("competences", "Compétences", "Le lien entre les réalisations et le référentiel du BTS."),
        ("veille", "Veille", "L’intelligence artificielle dans le développement en équipe.")])),
    G("appel", H("Me contacter") + P("Pour un stage, une alternance ou une question sur un projet.")
      + B(("mailto:hidmohamedamine@gmail.com", "Écrire un e-mail", True), (LINKEDIN, "LinkedIn", False), (GIT[:-1], "GitHub", False))),
]))

pages["projets"] = ("Projets", H("Projets", 1)
    + P("Chaque projet a son compte rendu. Le code est public sur GitHub lorsque le projet s’y prête.", "lead")
    + H("Première année") + liste(1) + H("Deuxième année") + liste(2))

# --- Stages
COL = ["Entreprise", "Localisation", "Prise de contact", "Date", "Réponse"]
OK, NON = '<span class="etat oui">Accepté</span>', '<span class="etat">Refusé</span>'
pages["stages"] = ("Stages", "".join([
    H("Stages", 1),
    P("Deux stages chez Planisphère Info, à Fréjus. Le second prolonge l’application commencée pendant le premier.", "lead"),
    H("L’entreprise"),
    P("Planisphère Info développe des solutions logicielles et des connecteurs entre logiciels de gestion. Elle réalise surtout des applications web en PHP et des sites e-commerce sous PrestaShop."),
    H("Stage de première année"),
    T([("Période", "Du 26 mai au 26 juin 2026, 5 semaines"), ("Service", "Équipe de développement")], c="fiche"),
    H("Missions", 3), liste("s1"),
    P("Le code de ces missions est interne à l’entreprise : il n’est pas publié.", "note"),
    H("Recherche de stage", 3),
    T([("ATX Computer", "Puget-sur-Argens", "LinkedIn, Indeed", "26/05/2025", NON),
       ("Geco Informatique", "Fréjus", "LinkedIn, réseau", "22/05/2025", NON),
       ("Mairie de Fréjus", "Fréjus", "E-mail, téléphone", "Mai 2025", NON),
       ("Mairie de Saint-Raphaël", "Saint-Raphaël", "E-mail, téléphone", "Mai 2025", NON),
       ("Nanotech Informatique", "Fréjus", "E-mail, téléphone", "Mai 2025", NON),
       ("<strong>Planisphère Info</strong>", "Fréjus", "E-mail, téléphone", "20/02/2026", OK)], COL, "dem"),
    H("Stage de deuxième année"),
    T([("Période", "Du 4 janvier au 12 février 2027, 6 semaines"), ("Accord", "Obtenu le 10/09/2026, à la suite du premier stage"),
       ("Mission prévue", f"Poursuivre l’{A('karlia', 'application interne reliée au CRM Karlia')}")], c="fiche"),
    H("Recherche de stage", 3),
    T([("Twineo", "Fréjus", "Développement informatique", NON),
       ("IsisCom", "La Crau", "Informatique et télécoms", NON),
       ("Amadeus", "Sophia Antipolis", "Logiciels pour le voyage", NON),
       ("SAP Labs France", "Mougins", "Édition de logiciels", NON),
       ("Mairie de Draguignan", "Draguignan", "Collectivité territoriale", NON),
       ("<strong>Planisphère Info</strong>", "Fréjus", "Développement web et connecteurs", OK)], ["Entreprise", "Localisation", "Activité", "Réponse"], "dem"),
]))

# --- Compétences : tableau et graphique calculés depuis les comptes rendus
def a_bloc(c, b):
    return any(k.startswith(b + ".") for k in c["comp"].split())


o = H("Compétences", 1) + P("Les six compétences du bloc 1 du BTS SIO, reliées aux réalisations qui les illustrent.", "lead")
o += H("Nombre de réalisations par compétence")
o += barres(sorted(((t, sum(a_bloc(c, b) for c in CR.values())) for b, t in BLOCS.items()), key=lambda x: -x[1]), len(CR))
o += P(f"Sur {len(CR)} réalisations. Une réalisation peut illustrer plusieurs compétences.", "note")
o += H("Tableau de synthèse")
for t, an in [("En formation", (1, 2)), ("En milieu professionnel", ("s1",))]:
    o += H(t, 3) + T([[A(s, INFO[s][0])] + [f'<span class="pt" role="img" aria-label="{BLOCS[b]}"></span>' if a_bloc(c, b) else "" for b in BLOCS]
                      for s, c in CR.items() if c["annee"] in an], ["Réalisation"] + list(COURT.values()), "synth")
o += H("Détail par compétence")
for b, t in BLOCS.items():
    r = []
    for k, v in COMP.items():
        if k.startswith(b + "."):
            e = [A(s, INFO[s][0]) for s, c in CR.items() if k in c["comp"].split()]
            if k == "1.6.2":
                e = [A("veille", "Veille technologique")]
            if k == "1.6.4":
                e.append(A("certifications", "Certifications"))
            r.append((v, ", ".join(e) or '<span class="vide">À illustrer</span>'))
    o += bloc("details", f'<details class="wp-block-details"><summary>{t}</summary>{T(r, c="comp")}</details>')
pages["competences"] = ("Compétences", o)

# --- Veille
pages["veille"] = ("Veille technologique", "".join([
    H("Veille technologique", 1), P("L’intelligence artificielle dans le développement logiciel en équipe agile.", "lead"),
    H("Question suivie"), P("Les assistants et les agents IA changent l’écriture du code. Aident-ils vraiment une équipe agile à livrer mieux, et à quelles conditions ?"),
    H("Ce qui ressort des sources"),
    H("L’usage progresse plus vite que la confiance", 3),
    P("L’enquête 2025 de Stack Overflow montre une adoption massive, mais une méfiance plus forte que la confiance envers l’exactitude des réponses."),
    barres([("Utilisent ou prévoient d’utiliser l’IA", 84), ("L’utilisent chaque jour (professionnels)", 51), ("Se méfient de l’exactitude", 46), ("Font confiance à l’exactitude", 33)], 100, " %"),
    P("Source : Stack Overflow Developer Survey 2025, environ 33 000 réponses par question et 26 000 professionnels pour l’usage quotidien.", "note"),
    H("Le gain de temps n’est pas automatique", 3),
    P("Dans l’essai de METR, 16 développeurs expérimentés ont mis 19 % de temps en plus avec les outils de début 2025, alors qu’ils pensaient aller plus vite. METR précise que ce résultat est aujourd’hui dépassé. L’enquête d’Echometer montre un autre effet : une partie du temps gagné se déplace vers la relecture."),
    H("Dans Scrum, l’IA sert surtout à planifier", 3),
    P("La revue publiée par Informatica la trouve dans 7 processus sur 19, surtout ceux qui s’appuient sur beaucoup de données. Le guide AI and Scrum rappelle que la responsabilité du résultat reste humaine."),
    H("L’organisation compte autant que l’outil", 3),
    P("Pour DORA, l’IA amplifie ce qui existe déjà : une équipe avec de bons tests et de bonnes relectures en profite davantage. Le règlement européen ajoute des obligations à prévoir dans les sprints."),
    H("Sources"),
    G("sources", "".join(G("source", P(f"{d} · {org}", "date") + H(f'<a class="ext" href="{u}">{t}</a>', 3) + P(x)) for d, t, org, u, x in SOURCES)),
    H("Outils de veille"),
    P('Les articles sont regroupés par thème dans une <a class="ext" href="https://wakelet.com/wake/8i5dYF4CVlVBOYam5u77j">collection Wakelet</a>. Flux RSS liés au sujet :'),
    P("".join(f'<a href="{u}">{n}</a>' for n, u in FLUX), "puces"),
    H("Lien avec ma formation"), P(f"J’ai travaillé en Kanban sur mes projets d’équipe et {A('sporteo')} s’organise en sprints. L’IA m’a aussi assisté sur la {A('bataille-navale', 'bataille navale')} : chaque fonctionnalité a ensuite été relue et testée à la main."),
]))

U = "https://mhidaoui.fr/wp-content/uploads/"
pages["certifications"] = ("Certifications", H("Certifications", 1)
    + P("Formations suivies en complément du BTS, avec leurs attestations.", "lead")
    + "".join(H(t) + T([(n, f'<a class="pdf" href="{U + f}" aria-label="Attestation PDF : {n}">Attestation PDF</a>' if f else "Obtenue le 18/11/2026") for n, f in x], c="certif") for t, x in CERT))

pages["cv"] = ("CV", "".join([
    H("CV", 1), P("Une page, à jour pour un stage, une alternance ou une poursuite d’études.", "lead"),
    B(("{{media:cv}}", "Ouvrir le CV en PDF", True), ("{{contact}}", "Me contacter", False)),
    bloc("html", '<a class="cv-apercu" href="{{media:cv}}"><img src="{{media:cvimg}}" alt="Aperçu du CV : ouvrir le PDF" width="1240" height="1754"></a>'),
]))

pages["contact"] = ("Contact", H("Contact", 1) + P("Pour un stage, une alternance ou une question sur un projet.", "lead") + T([
    ("E-mail", '<a href="mailto:hidmohamedamine@gmail.com">hidmohamedamine@gmail.com</a>'),
    ("Téléphone", '<a href="tel:+33752248373">07 52 24 83 73</a>'),
    ("LinkedIn", f'<a class="ext" href="{LINKEDIN}">Voir le profil</a>'),
    ("GitHub", f'<a class="ext" href="{GIT[:-1]}">Amine-Pro-1</a>'),
    ("Lycée", "Antoine de Saint-Exupéry, Saint-Raphaël")], c="fiche"))

# --- En-tête, pied de page et fichiers
NAV = [("projets", "Projets"), ("stages", "Stages"), ("competences", "Compétences"), ("veille", "Veille"),
       ("certifications", "Certifications"), ("cv", "CV"), ("contact", "Contact")]
TETE = ('<header class="mh-top"><div class="mh-in"><a class="mh-name" href="{{accueil}}">Mohamed Amine Hidaoui</a>'
        '<nav aria-label="Navigation principale">' + "".join(A(s, t) for s, t in NAV) + "</nav></div></header>")
PIED = ('<footer class="mh-foot"><div class="mh-in"><span>BTS SIO SLAM, session 2027</span>'
        + A("contact", "Contact") + f'<a href="{LINKEDIN}">LinkedIn</a><a href="{GIT[:-1]}">GitHub</a></div></footer>')
CSS = open(os.path.join(ICI, "style.css"), encoding="utf-8").read()


def fichier(s):
    if s not in pages:
        raise SystemExit(f"Lien vers une page inconnue : {s}")
    return ("index" if s == "accueil" else s) + ".html"


MEDIA = {"media:cv": "../CV-Mohamed-Amine-Hidaoui.pdf", "media:cvimg": "../CV-Mohamed-Amine-Hidaoui.png"}


def liens(t):
    return re.sub(r"\{\{([\w:.-]+)\}\}", lambda m: MEDIA[m[1]] if m[1] in MEDIA else "competences.html" if m[1].startswith("cat:") else fichier(m[1]), t)


os.makedirs(os.path.join(ICI, "apercu"), exist_ok=True)
for s, (t, c) in pages.items():
    corps = liens(re.sub(r"<!-- /?wp:.*?-->\n?", "", c))
    with open(os.path.join(ICI, "apercu", fichier(s)), "w", encoding="utf-8") as f:
        f.write(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                f"<title>{t} | Mohamed Amine Hidaoui</title><style>{CSS}body{{margin:0}}</style></head><body><div id=\"mh\">{liens(TETE)}"
                f'<main><div class="mh-in">{corps}</div></main>{liens(PIED)}</div></body></html>')
with open(os.path.join(ICI, "wordpress.json"), "w", encoding="utf-8") as f:
    json.dump({"css": CSS, "tete": TETE, "pied": PIED, "pages": {s: {"titre": t, "contenu": c, "competences": CR[s]["comp"].split() if s in CR else []}
               for s, (t, c) in pages.items()}}, f, ensure_ascii=False)
print(len(pages), "pages générées")
