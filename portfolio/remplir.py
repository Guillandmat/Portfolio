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
           "Je suis à la recherche d'un stage "
           " de trois mois dans un bureau d'études thermique et fluide.",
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
    ("Analyse de Cycle de Vie", "étude-carbone",
     "Etude carbone pour un projet de bâtiment neuf selon la RE2020",
     "Pour ce projet, j'ai du respecter le seuil 2025 de la réglementation environnementale 2020.\n\n"
     "A partir des données de l'économiste de la construction, j'ai pu définir le poids carbone du bâtiment.\n\n"
     "Cela représente le carbone créer durant la construction du bâtiment jusqu'à sa démolition",
     "Pléiades, Vizcab, DPGF, INIES", None, None, "2026-12"),
    ("Etude thermique", "etude-thermique",
     "Réalisation d'un étude thermique pour un bâtiment de logements collectifs",
     "Il a fallu que je dessine l'ensemble du bâtiment, pour représenter toutes les parois le composant.\n\n"
     "Pour déterminer les besoins de chauffage, j'ai calculé les déperditions thermiques",
     "Pléiades, Autocad", None, None, "2026-03"),
    ("Diagnostique des Performances Energétiques (DPE)", "diagnostique-énergétique",
     "Etude d'un bâtiment pour définir les postes de rénovations prioritaires pour un bon DPE",
     "Caractèristiques à renseigner : mode de chauffage, émetteurs, compositions des parois, type de menusieries "
     "Un rapport d'étude est fourni au client.",
     "Pléiades, Word", None, None, "2026-05"),
]

# (titre, slug, contenu, publie, cree_le)
ARTICLES = [
    ("Pourquoi un portfolio ?", "pourquoi-un-portfolio",
     "Un CV est une vision rapide de mon profil et de mes compétences. Un portfolio permet de montrer concrétement mes compétences et je peux le faire à mon image.\n\n"
     "Vous retrouverez dans mon portfolio différentes expériences que j'ai mené ainsi que les principales missions que j'ai pu effectuée aux travers de mes stages et de mon alternance. ",
     1, "2026-10-20 18:30"),
    ("Alternance - Chargé d'étude Thermique", "alternance-chargé-d'étude-thermique",
     "Au cours de mon année d'alternance j'ai développé de nombreuses compétences techniques et professionnelles\n\n"
     "Compétences techniques : utilisation de logiciels de dimensionnements \n\n"
     "Compétences professionnelles : Travail d'équipe avec les autres collaborateurs ", 1, "2026-12-12 09:15"),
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
