"""Remplit la base avec le contenu du portfolio : À PERSONNALISER.

Les données ci-dessous sont celles d'une personne FICTIVE, Camille Martin.
Remplacez-les par les vôtres (votre CV, vos vrais projets), puis :

    flask --app app init-db       # recrée des tables vides
    python remplir.py             # les remplit

Ce script efface le contenu des tables avant de les remplir : vous pouvez
le relancer autant de fois que vous voulez. Il n'efface PAS le compte
administrateur.

Fichier fourni, mais c'est VOTRE contenu : modifiez-le librement.
"""
import sqlite3

from config import Config

PROFIL = {
    "nom": "Mathilde GUILLAND",
    "titre": "Étudiante ingénieure Génie thermique, énergétique et environnement",
    "bio": "Je réalise ma deuxième année d'école d'ingénieurs à l'Insa de Strasbourg. Je réalise cette formation en alternance dans l'entreprise NERCO "
           "Je suis à la recherche d'un stage"
           "de trois mois dans un bureau d'études thermique et fluide.",
    "email": "mathilde.guilland@insa-strasbourg.fr",
    "ville": "Strasbourg",
    "github": "https://github.com/exemple",
    "linkedin": None,
}

# (categorie, titre, organisation, lieu, debut, fin, description)
EXPERIENCES = [
    ("pro", "Alternance Chargé d'Etude Thermique - Bureau d'étude thermique et fluide", "NERCO", "Lyon(69)",
     "2025-06", "2029-07", "Réalisation d'études thermiques et environnementales"),
    ("pro", "Stage 2 mois — Cabinet d'architecture et d'ingénierie du bâtiment", "CHABANNE Ingénierie",
     "Lyon", "2025-05", "2025-07",
     "Dimensionnement CVC (Chauffage, Ventilation, Climatisation) et réalisation d'études thermiques"),
    ("formation", "Ecole d'ingénieur", "INSA Strasbourg", "Strasbourg(67)",
     "2026-09", "2029-07", "Parcours Génie Thermique, Energétique et Environnement en alternance"),
    ("formation", "BUT Génie Civil", "IUT LYON 1", "Lyon(69)",
     "2023-09", "2026-07", "Spécialité Réhabilitation et Amélioration des Performances Energétiques"),
    ("formation", "Baccalauréat général", "Lycée Lamartine", "Belley (01)",
     "2020-09", "2023-07", "Spécialités mathématiques et physique-chimie, mention bien."),
]

# (nom, categorie, niveau de 1 à 5)
COMPETENCES = [
    ("Pléiades", "Outils", 4), ("Pack Office", "Langages", 4), ("Autocad", "Outils", 3),
    ("Climawin", "Outils", 3), ("Git Hub", "Outils", 2), ("Python", "Outils", 2),
    ("Anglais", "Langues", 2), ("Allemand", "Langues", 1),
]

# (titre, slug, resume, description, technologies, lien_code, lien_demo, date)
PROJETS = [
    ("Mon portfolio", "mon-portfolio",
     "Ce site : un portfolio écrit en Python avec Flask et SQLite.",
     "Le site que vous lisez. Le serveur est écrit en Python avec Flask ; "
     "les données sont rangées dans une base SQLite.\n\n"
     "Il comporte un blog, un formulaire de contact, un espace "
     "d'administration protégé par mot de passe et une API JSON.",
     "Python, Flask, SQLite, HTML", "https://github.com/exemple/portfolio", None, "2026-12"),
    ("Gestion d'une bibliothèque", "gestion-bibliotheque",
     "Un programme en console pour gérer les prêts de livres d'une association.",
     "Les livres et les adhérents sont enregistrés dans des fichiers CSV.\n\n"
     "Le programme signale les retards et produit des statistiques.",
     "Python, CSV", None, None, "2026-03"),
    ("Analyse des ventes d'une boulangerie", "ventes-boulangerie",
     "Tableaux et graphiques des ventes sur un an, avec Pandas et Matplotlib.",
     "Projet du module Python : nettoyage des données, ventes par jour de la "
     "semaine et par saison, prévision simple.",
     "Python, Pandas, Matplotlib", None, None, "2026-05"),
    ("Jeu du serpent", "jeu-serpent",
     "Le moteur d'un jeu du serpent en C, avec une interface graphique raylib.",
     "Projet du module C : grille allouée dynamiquement, scores sauvegardés "
     "dans un fichier.",
     "C, raylib", None, None, "2025-12"),
]

# (titre, slug, contenu, publie, cree_le)
ARTICLES = [
    ("Pourquoi un portfolio ?", "pourquoi-un-portfolio",
     "Un CV est une vision rapide de mon profil et de mes compétences. Un portfolio permet de montrer concrétement mes compétences et je peux le faire à mon image.\n\n"
     "Dans cet article je vous explique les raisons pour lesquelles j'ai souhaité créer un portfolio "
     "j'ai choisi d'écrire moi-même le serveur plutôt que d'utiliser un "
     "générateur de site tout prêt.", 1, "2026-10-20 18:30"),
    ("Alternance - Chargé d'étude Thermique", "Compétences",
     "Au cours de mon année d'alternance j'ai développé de nombreuses compétences techniques et professionnelles\n\n"
     "Compétences techniques : utilisation de logiciels de dimensionnements "
     "Compétences professionnelles : Travail d'équipe avec les autres collaborateurs ", 1, "2026-12-12 09:15"),
    ("Brouillon : mon stage", "brouillon-stage",
     "Article pas encore terminé.", 0, "2026-11-02 10:00"),
]


def remplir(chemin_bdd):
    bdd = sqlite3.connect(chemin_bdd)
    for table in ("profil", "experiences", "competences", "projets"):
        bdd.execute(f"DELETE FROM {table}")
    bdd.execute(
        "INSERT INTO profil (id, nom, titre, bio, email, ville, github, linkedin) "
        "VALUES (1, :nom, :titre, :bio, :email, :ville, :github, :linkedin)", PROFIL)
    bdd.executemany(
        "INSERT INTO experiences (categorie, titre, organisation, lieu, debut, fin, description) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)", EXPERIENCES)
    bdd.executemany("INSERT INTO competences (nom, categorie, niveau) VALUES (?, ?, ?)",
                    COMPETENCES)
    bdd.executemany(
        "INSERT INTO projets (titre, slug, resume, description, technologies, lien_code, "
        "lien_demo, date) VALUES (?, ?, ?, ?, ?, ?, ?, ?)", PROJETS)
    try:
        bdd.execute("DELETE FROM articles")
        bdd.executemany(
            "INSERT INTO articles (titre, slug, contenu, publie, cree_le) VALUES (?, ?, ?, ?, ?)",
            ARTICLES)
    except sqlite3.OperationalError:
        print("Table articles absente (étape 2, schema.sql) : articles non insérés.")
    bdd.commit()
    bdd.close()


if __name__ == "__main__":
    remplir(Config.BASE_DE_DONNEES)
    print(f"Base remplie : {Config.BASE_DE_DONNEES}")
