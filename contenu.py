# Contenu du site : chaque fait vient des rapports, comptes rendus, README ou du code des projets.
COMP = {
    "1.1.1": "Recenser et identifier les ressources numériques",
    "1.1.2": "Exploiter des référentiels, normes et standards adoptés par le prestataire informatique",
    "1.1.3": "Mettre en place et vérifier les niveaux d’habilitation associés à un service",
    "1.1.4": "Vérifier les conditions de la continuité d’un service informatique",
    "1.1.5": "Gérer des sauvegardes",
    "1.1.6": "Vérifier le respect des règles d’utilisation des ressources numériques",
    "1.2.1": "Collecter, suivre et orienter des demandes",
    "1.2.2": "Traiter des demandes concernant les services réseau et système, applicatifs",
    "1.2.3": "Traiter des demandes concernant les applications",
    "1.3.1": "Participer à la valorisation de l’image de l’organisation sur les médias numériques",
    "1.3.2": "Référencer les services en ligne de l’organisation et mesurer leur visibilité",
    "1.3.3": "Participer à l’évolution d’un site Web exploitant les données de l’organisation",
    "1.4.1": "Analyser les objectifs et les modalités d’organisation d’un projet",
    "1.4.2": "Planifier les activités",
    "1.4.3": "Évaluer les indicateurs de suivi d’un projet et analyser les écarts",
    "1.5.1": "Réaliser les tests d’intégration et d’acceptation d’un service",
    "1.5.2": "Déployer un service",
    "1.5.3": "Accompagner les utilisateurs dans la mise en place d’un service",
    "1.6.1": "Mettre en place son environnement d’apprentissage personnel",
    "1.6.2": "Mettre en œuvre des outils et stratégies de veille informationnelle",
    "1.6.3": "Gérer son identité professionnelle",
    "1.6.4": "Développer son projet professionnel",
}
BLOCS = {
    "1.1": "Gérer le patrimoine informatique",
    "1.2": "Répondre aux incidents et aux demandes d’assistance et d’évolution",
    "1.3": "Développer la présence en ligne de l’organisation",
    "1.4": "Travailler en mode projet",
    "1.5": "Mettre à disposition des utilisateurs un service informatique",
    "1.6": "Organiser son développement professionnel",
}
G = "https://github.com/Amine-Pro-1/"

# Dans une section : texte = paragraphe, liste = puces, dictionnaire = tableau.
CR = {}


def cr(slug, **k):
    CR[slug] = k


cr("portfolio", titre="Portfolio mhidaoui.fr", annee=1, dates="01/09/25 – 09/12/25",
   comp="1.1.2 1.3.3 1.4.1 1.4.2 1.4.3 1.6.1 1.6.3 1.6.4",
   res="Choix de l’hébergement, installation et sécurisation d’un site WordPress qui sert de portefeuille de compétences.",
   fiche=[("Cadre", "Atelier professionnel 1, travail individuel"), ("Outils", "WordPress, Kubio, PulseHeberg, Trello")],
   sec=[
       ("Contexte", ["L’épreuve E5 demande un portefeuille de compétences en ligne. Il fallait choisir un hébergeur, mettre le site en service et organiser les contenus autour du référentiel BTS SIO."]),
       ("Réalisation", [[
           "Comparaison de deux hébergeurs : OVH, trop cher pour ce besoin, et PulseHeberg, retenu pour son tarif d’environ 20 € par an et son installation simplifiée de WordPress.",
           "Mise en service du nom de domaine mhidaoui.fr et passage en HTTPS avec un certificat Let’s Encrypt.",
           "Création d’une catégorie par compétence du référentiel, pour relier chaque réalisation aux compétences qu’elle illustre.",
           "Suivi des tâches sur un tableau Trello partagé avec l’enseignant."]]),
       ("Bilan", ["Le site est en ligne et sécurisé. Il a été réorganisé en deuxième année pour présenter les projets sous forme de comptes rendus."]),
   ])

cr("zeus", titre="Zeus Energy", annee=1, dates="12/12/25 – 21/12/25", comp="1.1.2 1.2.3 1.4.1 1.6.1",
   res="Application PHP en console pour gérer des points de distribution d’électricité et suivre leur consommation.",
   fiche=[("Cadre", "Projet d’initiation à la programmation"), ("Outils", "PHP, JSON, PhpStorm")],
   sec=[
       ("Contexte", ["Zeus Energy, entreprise fictive du secteur solaire, veut informatiser la gestion de ses points de distribution d’électricité (PDE). Le cahier des charges numérote chaque fonctionnalité attendue."]),
       ("Réalisation", ["Le programme est découpé en modules et se pilote depuis un menu principal :", [
           "Gestion des PDE : liste, ajout, suppression, activation et désactivation.",
           "Consommations : affichage, modification, PDE saturés et capacité encore disponible.",
           "Statistiques : taux de disponibilité, moyenne par région et pourcentage d’utilisation trié.",
           "Sauvegarde et chargement des données dans un fichier JSON."],
           "Les saisies sont contrôlées (identifiants et nombres positifs) et chaque fonction reprend le numéro de la fonctionnalité du cahier des charges."]),
       ("Bilan", ["Ce projet m’a appris à découper un programme en fonctions, à passer des tableaux par référence et à suivre une spécification point par point."]),
   ])

cr("lisa-horse", titre="Clinique vétérinaire Lisa Horse", annee=1, dates="02/03/26 – 30/04/26",
   comp="1.1.3 1.2.1 1.2.2 1.2.3 1.3.3 1.4.1 1.4.2 1.6.1",
   res="Application web de gestion d’une clinique : animaux, rendez-vous, consultations et facturation.",
   fiche=[("Cadre", "Atelier professionnel 2, équipe de 4"), ("Mon rôle", "Développeur et documentation"),
          ("Outils", "PHP 8 (PDO), MySQL, HTML, CSS, WinDesign, Trello, Live Share")],
   sec=[
       ("Contexte", ["La clinique, spécialisée dans les soins aux chevaux, voit son activité augmenter. Elle a besoin d’une application avec un planning public et un intranet réservé au personnel."]),
       ("Ma contribution", [[
           "Dictionnaire de données : 7 tables et 43 attributs, avec types, contraintes et champs calculés.",
           "Diagramme de classes UML sous WinDesign, avec un membre de l’équipe.",
           "Page des comptes rendus médicaux : formulaire et historique avec jointures SQL.",
           "Page de facturation : ajout, modification, journal des factures et total du chiffre d’affaires.",
           "Planning public et tableau de bord de l’intranet."]]),
       ("Organisation", ["Le projet a été suivi sur Trello avec la méthode Kanban. Chaque carte avait un responsable, et le code était écrit à plusieurs en temps réel avec Live Share."]),
       ("Bilan", ["L’application fonctionne en local sous WAMP et couvre les besoins du cahier des charges. L’accès à l’intranet est protégé par une connexion. Les commentaires du code et le débogage de certaines pages restaient à terminer au moment du rendu."]),
   ])

cr("salle-de-sport", titre="Salle de sport Marc Colvert", annee=1, dates="02/03/26 – 28/04/26",
   comp="1.1.3 1.2.3 1.3.3 1.4.1 1.4.2 1.4.3 1.6.1",
   res="Intranet de gestion des adhérents, coachs, abonnements, séances et réservations.",
   fiche=[("Cadre", "Projet d’équipe à 5, options SLAM et SISR"), ("Mon rôle", "Développeur"),
          ("Outils", "PHP 8 (PDO), MySQL, Bootstrap, Trello, WAMP")],
   sec=[
       ("Contexte", ["Le nombre d’adhérents et de séances augmente : la salle veut moderniser sa gestion avec une application web, un planning public et un intranet protégé."]),
       ("Ma contribution", [[
           "Pages du planning public et du planning interne, menu et bannière.",
           "Correction de l’affichage de la liste des coachs et de la redirection vers la page de connexion, en binôme.",
           "Commentaires de l’ensemble du code et relecture des fonctionnalités, pour faciliter la maintenance.",
           "Modification des images du site."]]),
       ("Bilan", ["Les pages de gestion s’appuient sur une base de 8 tables et couvrent les besoins de la salle. L’application fonctionne en local sous WAMP."]),
   ])

cr("bataille-navale", titre="Bataille navale en PHP objet", annee=1, dates="27/03/26 – 02/05/26",
   comp="1.1.2 1.2.3 1.4.1 1.5.1 1.6.1",
   res="Refonte d’un jeu de bataille navale en programmation orientée objet, avec un adversaire géré par l’ordinateur.",
   fiche=[("Cadre", "Projet individuel"), ("Outils", "PHP 8.3, Composer, HTML, CSS, JSON")],
   sec=[
       ("Contexte", ["Il s’agissait d’améliorer un jeu selon un cahier des charges et de produire un code documenté, facile à maintenir."]),
       ("Réalisation", ["Le jeu repose sur six classes :", [
           "<strong>Navire</strong> et <strong>Grille</strong> : placement des bateaux et tirs sur une grille de 20 × 20.",
           "<strong>JoueurHumain</strong> et <strong>JoueurOrdinateur</strong>, qui en hérite et cherche autour des cases touchées.",
           "<strong>Partie</strong> : déroulement des tours et résumé de fin.",
           "<strong>Stats</strong> : profils, expérience, rangs et classement."],
           "Les données sont enregistrées en JSON, sans base de données."]),
       ("Difficulté rencontrée", ["Une erreur « incomplete object » était difficile à diagnostiquer. Elle venait de l’ordre entre le démarrage de la session et le chargement des classes."]),
       ("Utilisation de l’IA", ["L’IA m’a aidé pour la syntaxe, la documentation PHPDoc et le diagnostic d’erreurs. Chaque fonctionnalité a ensuite été relue, testée et validée à la main."]),
       ("Bilan", ["Les 20 fonctionnalités obligatoires sont réalisées et vérifiées, ainsi que 3 fonctionnalités optionnelles."]),
   ])

cr("pokedex", titre="Pokédex", annee=2, dates="21/09/26 – 05/11/26", comp="1.3.3 1.5.2 1.6.1",
   res="Site en PHP relié à une base de données, présentant les trois Pokémon de départ et leurs statistiques.",
   fiche=[("Cadre", "Projet de deuxième année"), ("Outils", "PHP, PDO, SQL, TiDB Cloud, Composer, Git, Vercel")],
   sec=[
       ("Objectif", ["Construire un site dont le contenu vient d’une base relationnelle : une page liste et une fiche détaillée par Pokémon."]),
       ("Réalisation", [[
           "Base de 4 tables : Pokémon, statistiques, types et association entre Pokémon et types.",
           "Fiche détaillée chargée par une requête préparée, avec contrôle de l’identifiant reçu dans l’adresse.",
           "Réponse 404 lorsque le Pokémon demandé n’existe pas.",
           "Configuration du déploiement sur Vercel, avec une base hébergée sur TiDB Cloud."]]),
       ("Difficulté rencontrée", ["Le fichier contenant les identifiants de la base avait été suivi par Git. Je l’ai retiré du suivi et remplacé par un modèle vide, .env.example."]),
       ("Bilan", ["J’ai appris à séparer la configuration du code et à garder les mots de passe hors des dépôts."]),
   ])

cr("god-of-war", titre="Catalogue God of War", annee=2, dates="21/09/26 – 05/11/26", comp="1.3.3 1.5.2 1.6.1",
   res="Catalogue de huit jeux vidéo, avec une fiche détaillée pour chacun.",
   fiche=[("Cadre", "Projet de deuxième année"), ("Outils", "PHP, PDO, SQL, WinDesign, CSS Grid, Composer, Git, Vercel")],
   sec=[
       ("Objectif", ["Réaliser un mini-site vitrine à partir d’une base modélisée sous WinDesign : une page d’accueil en grille et une page de détail par jeu."]),
       ("Réalisation", [[
           "Modélisation puis création de 8 tables : jeux, éditeurs, développeurs, notes, genres et leurs associations.",
           "Fiche de jeu construite avec des jointures SQL et des requêtes préparées.",
           "Affichage protégé contre l’injection de HTML et dates mises au format français.",
           "Présentation différente selon l’époque du jeu, grecque ou nordique.",
           "Configuration du déploiement sur Vercel, avec les identifiants en variables d’environnement."]]),
       ("Bilan", ["Ce projet relie toutes les étapes : modélisation, script SQL, développement et préparation de la mise en ligne."]),
   ])

cr("sporteo", titre="Sporteo", annee=2, dates="Depuis septembre 2026", comp="1.4.1 1.4.2",
   res="Conception d’une application mobile de vente et de gestion des stocks pour une enseigne de sport.",
   fiche=[("Cadre", "Atelier professionnel de deuxième année"), ("État", "En cours, phase de conception"),
          ("Méthode", "Agile, sprints de deux semaines"), ("Outils", "Docker, base de données relationnelle")],
   sec=[
       ("Contexte", ["Sporteo, enseigne d’articles de sport, subit des décalages entre le stock réel et le stock affiché. Le projet vise une base unique, partagée entre les clients et les vendeurs."]),
       ("Périmètre prévu", [[
           "Espace client : catalogue, disponibilité par magasin, panier et suivi de commande.",
           "Espace vendeur : stocks, alertes de rupture et commandes.",
           "Pilotage : chiffre d’affaires, marge et meilleures ventes."],
           "Le site web, le paiement réel et la logistique sont exclus du périmètre."]),
       ("Architecture", ["Une base de données unique, dans un conteneur Docker, fournit en temps réel le catalogue, les stocks et les ventes aux deux espaces."]),
       ("Avancement", ["La vision, le périmètre, la méthode et les contraintes sont documentés. Ce compte rendu sera complété au fil des sprints."]),
   ])

cr("docker", titre="Conteneurisation avec Docker", annee=2, dates="Décembre 2026", comp="1.2.2 1.5.1 1.5.2 1.6.1",
   res="Installation de Docker sur Debian 13, puis création d’images et de conteneurs pour deux applications web.",
   fiche=[("Cadre", "Travail pratique"), ("Outils", "Docker, Debian 13, VirtualBox, nginx, Python Flask, Bash")],
   sec=[
       ("Objectif", ["Comprendre la différence entre une image et un conteneur, puis mettre une application web en service dans un conteneur."]),
       ("Réalisation", [[
           "Installation de Docker depuis son dépôt officiel sur une machine virtuelle Debian 13.",
           "Écriture d’un Dockerfile et construction d’une image nginx.",
           "Publication d’un port et montage de fichiers pour modifier le site sans reconstruire l’image.",
           "Application Flask mise en conteneur avec un script Bash qui construit l’image et lance le conteneur.",
           "Exploration d’un conteneur en cours d’exécution et de son réseau."]]),
       ("Difficulté rencontrée", ["Debian 13 bloque l’installation de paquets Python avec pip. Flask a été installé avec le gestionnaire de paquets du système."]),
       ("Bilan", ["Un conteneur regroupe l’application et son environnement : elle se relance à l’identique sur une autre machine. Je réutilise Docker pour la base de données de Sporteo."]),
   ])

cr("api-cinema", titre="API Cinéma", annee=2, dates="30/11/26", comp="1.2.3 1.6.1",
   res="Première API REST avec Node.js et Express : films, réalisateurs, filtres et statistiques.",
   fiche=[("Cadre", "Travail pratique"), ("Outils", "Node.js, Express, Git")],
   sec=[
       ("Objectif", ["Comprendre le fonctionnement d’une API REST en ajoutant les routes par étapes."]),
       ("Réalisation", [[
           "Liste des films, avec filtres par genre, année et durée maximale.",
           "Détail d’un film, film au hasard, nombre total et film le plus long.",
           "Liste des réalisateurs et des films de chacun.",
           "Codes d’erreur adaptés : 400 pour une valeur invalide, 404 pour un élément introuvable."]]),
       ("Point technique", ["Express lit les routes dans l’ordre. Les routes fixes, comme « aleatoire », sont placées avant la route avec paramètre, sinon leur nom serait pris pour un identifiant de film."]),
       ("Bilan", ["Les données sont encore écrites dans le code. L’API Pokédex, elle, les place dans une vraie base."]),
   ])

cr("api-pokedex", titre="API Pokédex", annee=2, dates="23/11/26 – 16/12/26", comp="1.1.3 1.2.3 1.5.1 1.5.2 1.6.1",
   res="API REST sécurisée et documentée, avec comptes utilisateurs, base MySQL et mise en ligne.",
   fiche=[("Cadre", "Projet de deuxième année"), ("Outils", "Node.js, Express, MySQL, Sequelize, JWT, bcrypt, Swagger, Postman"),
          ("Démonstration", '<a href="https://bruno2.alwaysdata.net/api-docs/">Documentation interactive de l’API</a>')],
   sec=[
       ("Objectif", ["Gérer des Pokémon, des dresseurs et des comptes utilisateurs depuis une API, en contrôlant qui a le droit de faire quoi."]),
       ("Réalisation", [[
           "Lecture, ajout, modification et suppression des Pokémon et des dresseurs avec Sequelize.",
           "Inscription et connexion : mot de passe haché avec bcrypt, puis jeton JWT.",
           "Trois niveaux d’accès : lecture libre, écriture pour les utilisateurs connectés, suppression réservée aux administrateurs.",
           "Documentation OpenAPI consultable avec Swagger et collection de tests Postman.",
           "Mise en ligne chez alwaysdata."]]),
       ("Difficulté rencontrée", ["Certaines erreurs de saisie renvoyaient un code 500, comme une panne du serveur. Elles renvoient maintenant un code 400."]),
       ("Bilan", ["Ce projet réunit authentification, droits, tests, documentation et déploiement."]),
   ])

cr("migration-gitlab", titre="Migration de dépôts GitLab", annee="s1", dates="Semaine 1 du stage, à partir du 26/05/26",
   comp="1.1.1 1.2.2 1.5.2",
   res="Migration vers un nouveau serveur GitLab portant sur 68 projets, avec leur historique.",
   fiche=[("Entreprise", "Planisphère Info, Fréjus"), ("Cadre", "Stage de première année, mission 1"),
          ("Outils", "Git, GitLab, scripts Batch")],
   sec=[
       ("Contexte", ["L’entreprise utilise un serveur GitLab interne et passait sur une nouvelle infrastructure. Il fallait tout transférer en conservant les branches, les tags et l’historique des commits."]),
       ("Démarche", [[
           "Inventaire des projets sur les deux serveurs : déjà migrés, manquants, groupes d’appartenance.",
           "Copie complète de chaque dépôt avec la commande Git mirror.",
           "Automatisation par des scripts Batch, depuis un poste ayant accès aux deux serveurs."]]),
       ("Difficultés rencontrées", [[
           "Erreurs d’authentification liées à l’encodage du mot de passe.",
           "Conflits de groupes dus aux majuscules et minuscules.",
           "Dépôts sources vides, impossibles à migrer.",
           "Adresses réelles différentes des noms affichés."],
           "Je les ai résolues par des vérifications manuelles, des corrections de configuration Git et la réorganisation de certains groupes."]),
       ("Résultat", ["68 projets ont été migrés ou traités, avec leur structure et leur historique."]),
   ])

cr("karlia", titre="Application interne reliée au CRM Karlia", annee="s1", dates="Semaines 2 à 5 du stage, jusqu’au 26/06/26",
   comp="1.1.3 1.2.1 1.2.3 1.3.3 1.4.1 1.5.1 1.6.1",
   res="Développement d’un outil web interne pour consulter les entreprises et suivre les tickets.",
   fiche=[("Entreprise", "Planisphère Info, Fréjus"), ("Cadre", "Stage de première année, mission 2"),
          ("Outils", "PHP, MySQL, JavaScript, API REST")],
   sec=[
       ("Mission", ["L’équipe voulait un outil plus rapide au quotidien que l’interface de son logiciel de gestion de la relation client, Karlia. J’ai développé une application web qui s’appuie sur l’API de ce logiciel."]),
       ("Travail réalisé", [[
           "Lecture de la documentation de l’API et analyse du besoin avec l’équipe.",
           "Développement par versions successives, testées puis corrigées.",
           "Gestion des comptes et des droits d’accès."]]),
       ("Bilan", ["Ce projet m’a appris à travailler avec une API existante et à faire évoluer une application selon les retours de ses utilisateurs. Il se poursuit pendant le second stage."]),
       ("Confidentialité", ["Cette application est interne à l’entreprise. Son code, ses données et ses écrans ne sont pas publiés."]),
   ])

CERT = [
    ("Cisco Networking Academy", [
        ("Introduction à la cybersécurité", "2026/12/Certification-Cisco-Introduction-a-la-cybersecurite.pdf"),
        ("JavaScript Essentials 2", "2026/04/Certification-Cisco-JavaScript-Essentials-2.pdf"),
        ("JavaScript Essentials 1", "2026/04/Certification-Cisco-JavaScript-Essentials-1.pdf"),
        ("HTML Essentials", "2026/05/Certification-Cisco-HTML-Essentials.pdf"),
        ("Python Essentials 1", "2026/03/Certification-Cisco-Python-1.pdf"),
        ("Introduction à l’IA moderne", "2026/03/Certification-Cisco-Introduction-a-lIA-moderne.pdf"),
        ("English for IT", "2026/03/Certification-Cisco-English-for-IT.pdf")]),
    ("Sécurité et protection des données", [
        ("ANSSI, modules 1 à 4", "2025/12/Attestation-ANSII-Module-1-4-1.pdf"),
        ("EBIOS", "2025/12/Certificat-Mohamed-Amine-Hidaoui.pdf"),
        ("RGPD, module 1", "2025/12/Certif-Module-1-1.pdf"),
        ("RGPD, module 2", "2025/12/Certif-Module-2-1.pdf"),
        ("RGPD, module 3", "2025/12/Certif-Module-3.pdf"),
        ("RGPD, module 4", "2025/12/Certif-Module-4.pdf"),
        ("RGPD, module 5", "2025/12/Certif-Module-5.pdf"),
        ("RGPD, module 6", "2025/12/Certif-Module-6.pdf")]),
    ("Microsoft et LinkedIn", [
        ("Se préparer au métier de développeur", "2025/12/Se-preparer-au-metier-de-developpeur-et-developpeuse-par-Microsoft-et-LinkedIn.pdf"),
        ("Préparer votre carrière dans le développement logiciel", "2025/12/Preparer-votre-carriere-dans-le-developpement-logiciel.pdf"),
        ("Les fondements de la programmation", "2025/12/Les-fondements-de-la-programmation.pdf")]),
]

# Nom court (tableaux), technologies affichées et dépôt GitHub public
INFO = {
    "portfolio": ("Portfolio", "WordPress, Kubio", "portfolio-mhidaoui"),
    "zeus": ("Zeus Energy", "PHP, JSON", "zeus-energy"),
    "lisa-horse": ("Clinique Lisa Horse", "PHP, MySQL, UML", "clinique-lisa-horse"),
    "salle-de-sport": ("Salle de sport Colvert", "PHP, MySQL, Bootstrap", "salle-de-sport-colvert"),
    "bataille-navale": ("Bataille navale", "PHP objet, JSON", "bataille-navale-php"),
    "pokedex": ("Pokédex", "PHP, SQL, TiDB Cloud", "pokedex-php"),
    "god-of-war": ("Catalogue God of War", "PHP, SQL, WinDesign", "catalogue-god-of-war"),
    "sporteo": ("Sporteo", "Agile, Docker, SQL", ""),
    "docker": ("Docker", "Docker, Debian, nginx", ""),
    "api-cinema": ("API Cinéma", "Node.js, Express", "amine-api-cinema"),
    "api-pokedex": ("API Pokédex", "Node.js, MySQL, JWT", "amine-api-pokedex"),
    "migration-gitlab": ("Migration GitLab", "Git, GitLab, Batch", ""),
    "karlia": ("Application Karlia", "PHP, MySQL, API REST", ""),
}
COURT = {"1.1": "Patrimoine", "1.2": "Assistance", "1.3": "Présence en ligne", "1.4": "Mode projet", "1.5": "Mise en service", "1.6": "Développement pro"}

# Veille : sources ouvertes et lues le 16 décembre 2026
SOURCES = [
    ("Novembre 2026", "Technology Radar, volume 35", "Thoughtworks", "https://www.thoughtworks.com/radar", "Panorama semestriel des techniques. Ce volume s’intéresse à l’encadrement des agents IA et au travail de plusieurs agents en parallèle."),
    ("Août 2026", "Operationalizing the EU AI Act in Agile Software Development", "arXiv", "https://arxiv.org/abs/2608.16526", "Douze points pour intégrer les obligations du règlement européen sur l’IA dans les pratiques agiles, validés par un sondage et 11 entretiens."),
    ("Juin 2026", "AI-Enhanced Scrum: A Literature Review", "Informatica", "https://www.informatica.si/index.php/informatica/article/view/10498", "Revue de 18 études : l’IA est appliquée à 7 processus Scrum sur 19, surtout pendant la planification."),
    ("Juin 2026", "AI in Agile Software Development: Community Survey", "Echometer", "https://echometerapp.com/en/ai-in-agile-software-development-community-survey/", "Enquête auprès de 66 personnes, non représentative : 36 % vont plus vite, mais passent plus de temps à relire."),
    ("Janvier 2026", "AI and Scrum", "Scrum Guide Expansion Pack", "https://scrumexpansion.org/ai-and-scrum/", "Guide de Ralph Jocham et Jeff Sutherland pour introduire l’IA dans Scrum en gardant la responsabilité humaine."),
    ("2025", "State of AI-assisted Software Development", "DORA, Google Cloud", "https://dora.dev/research/2025/dora-report/", "L’IA amplifie les forces et les faiblesses déjà présentes dans une organisation."),
    ("2025", "Developer Survey, section IA", "Stack Overflow", "https://survey.stackoverflow.co/2025/ai", "Plus de 33 000 réponses sur l’usage des outils d’IA et la confiance accordée à leurs résultats."),
    ("Juillet 2025", "Impact of Early-2025 AI on Open-Source Developer Productivity", "METR", "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/", "Essai avec 16 développeurs expérimentés : 19 % de temps en plus avec l’IA. METR juge depuis ce résultat dépassé et renvoie à une mise à jour de février 2026."),
    ("Suivi continu", "Dossier intelligence artificielle", "CNIL", "https://www.cnil.fr/fr/intelligence-artificielle", "Actualités et recommandations françaises sur l’IA et les données personnelles."),
]
FLUX = [("InfoQ", "https://feed.infoq.com/"), ("Scrum.org", "https://www.scrum.org/resources/blog/rss.xml"), ("Martin Fowler", "https://martinfowler.com/feed.atom"),
        ("GitHub Blog", "https://github.blog/feed/"), ("Stack Overflow Blog", "https://stackoverflow.blog/feed/"), ("METR", "https://metr.org/feed.xml"),
        ("Le Monde Informatique, IA", "https://www.lemondeinformatique.fr/flux-rss/thematique/intelligence-artificielle/rss.xml"),
        ("CNIL", "https://www.cnil.fr/fr/rss.xml"), ("CERT-FR", "https://www.cert.ssi.gouv.fr/feed/")]
