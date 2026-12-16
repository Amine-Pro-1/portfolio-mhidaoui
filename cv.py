"""CV d'une page, format ATS : une colonne, texte réel, rubriques standard."""
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle as S
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, KeepTogether, Paragraph as P, SimpleDocTemplate, Spacer
for n, f in (("C", "calibri"), ("CB", "calibrib")):
    pdfmetrics.registerFont(TTFont(n, f"C:/Windows/Fonts/{f}.ttf"))
pdfmetrics.registerFontFamily("C", normal="C", bold="CB", italic="C", boldItalic="CB")
A, N = HexColor("#b4431f"), HexColor("#211b18")
T = S("t", fontName="C", fontSize=10.3, leading=13.1, textColor=N)
NOM = S("n", parent=T, fontName="CB", fontSize=22, leading=26)
TIT = S("ti", parent=T, fontSize=12.5, leading=16, textColor=A, fontName="CB")
H = S("h", parent=T, fontName="CB", fontSize=11.5, leading=14, textColor=A, spaceBefore=8)
PU = S("pu", parent=T, leftIndent=10, bulletIndent=1)
E = S("e", parent=T, spaceBefore=4)
o = [P("Mohamed Amine Hidaoui", NOM), P("Développeur web PHP et Node.js, étudiant en BTS SIO option SLAM", TIT),
     P('Fréjus (83) | 07 52 24 83 73 | <a href="mailto:hidmohamedamine@gmail.com">hidmohamedamine@gmail.com</a> | Permis B et A2', T),
     P('<a href="https://mhidaoui.fr">mhidaoui.fr</a> | <a href="https://github.com/Amine-Pro-1">github.com/Amine-Pro-1</a> | '
       '<a href="https://www.linkedin.com/in/mohamed-amine-hidaoui-440239452/">linkedin.com/in/mohamed-amine-hidaoui-440239452</a>', T)]
def h(t): o.extend([P(t, H), HRFlowable(width="100%", thickness=.6, color=A, spaceBefore=1, spaceAfter=3)])
def x(t, d, *puces): o.append(KeepTogether([P(f"<b>{t}</b> | {d}", E)] + [P(p, PU, bulletText="•") for p in puces]))
h("PROFIL")
o.append(P("Étudiant en deuxième année de BTS SIO, je développe des applications web en PHP et des API REST, de la base de données à la mise en ligne. "
           "Premier stage réalisé en équipe de développement, second stage prévu début 2027. Ouvert à un stage, une alternance ou une poursuite d’études après le BTS.", T))
h("COMPÉTENCES TECHNIQUES")
for a, b in [("Langages", "PHP, JavaScript, SQL, Python, HTML, CSS"), ("Back-end", "Node.js, Express, API REST, PDO, Sequelize, JWT"),
             ("Bases de données", "MySQL, modélisation UML et WinDesign"), ("Outils", "Git, GitHub, GitLab, Docker, Postman, Swagger, VS Code, PhpStorm, WordPress"),
             ("Méthodes", "Kanban, Trello, comptes rendus, documentation technique"), ("Sécurité", "RGPD, prévention des injections SQL, hachage des mots de passe, gestion des droits")]:
    o.append(P(f"<b>{a} :</b> {b}", T))
h("EXPÉRIENCE PROFESSIONNELLE")
x("Stagiaire développeur, Planisphère Info, Fréjus", "Janvier à février 2027 (à venir)", "Poursuite de l’application interne reliée au CRM Karlia.")
x("Stagiaire développeur, Planisphère Info, Fréjus", "Mai à juin 2026, 5 semaines",
  "Migration vers un nouveau serveur GitLab portant sur 68 projets, avec leur historique (Git mirror, Batch).",
  "Création d’une application web interne en PHP et MySQL, reliée à l’API REST du CRM Karlia.",
  "Analyse du besoin, développement par versions, gestion des comptes et des droits.")
x("Employé polyvalent, McDonald’s, Fréjus et Saint-Raphaël", "CDD de 1 mois et demi", "Accueil, préparation des commandes et travail en équipe à un rythme soutenu.")
h("PROJETS")
x("API Pokédex", "Node.js, Express, MySQL, 2026", "API REST documentée avec Swagger : authentification JWT, trois niveaux d’accès, tests Postman et mise en ligne.")
x("Clinique vétérinaire Lisa Horse", "PHP, MySQL, équipe de 4, 2026", "Application de gestion : modélisation de la base, comptes rendus médicaux, facturation et planning public.")
x("Bataille navale", "PHP objet, 2026", "Jeu en six classes contre l’ordinateur, avec profils, classement et sauvegarde JSON.")
h("FORMATION")
x("BTS SIO, option SLAM", "2025 à 2027, lycée Antoine de Saint-Exupéry, Saint-Raphaël")
x("Baccalauréat technologique STI2D, mention assez bien", "2025, lycée Albert Camus, Fréjus")
h("CERTIFICATIONS")
o.append(P("<b>Cisco Networking Academy :</b> Introduction à la cybersécurité, JavaScript Essentials 1 et 2, HTML Essentials, Python Essentials 1, Introduction à l’IA moderne, English for IT", T))
o.append(P("<b>Sécurité et données :</b> ANSSI (modules 1 à 4), EBIOS, RGPD (modules 1 à 6)", T))
h("LANGUES ET CENTRES D’INTÉRÊT")
o.append(P("Français : langue maternelle. Anglais : intermédiaire, vocabulaire technique.", T))
o.append(P("Montage de PC, intelligence artificielle, cybersécurité (CTF).", T))
d = SimpleDocTemplate("CV-Mohamed-Amine-Hidaoui.pdf", pagesize=A4, leftMargin=17 * mm, rightMargin=17 * mm, topMargin=13 * mm, bottomMargin=11 * mm,
                      title="CV Mohamed Amine Hidaoui, développeur web", author="Mohamed Amine Hidaoui", subject="BTS SIO option SLAM", lang="fr-FR")
d.build(o); print("pages", d.page)
