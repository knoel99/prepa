"""Examen professionnel d'attaché principal territorial, filière administrative.

L'épreuve est nationale : une session, un sujet. Les autres centres sont des miroirs.
L'arrêté du 17 mars 1988 fixe l'épreuve. Ce n'est pas un programme de prépa.

Périodicité de deux ans, inchangée (calendrier triennal FNCDG publié par le CDG 17,
https://www.cdg17.fr/wp-content/uploads/2025/11/calendrier_trisannuel_2025_2027.pdf :
8 avril 2021, 6 avril 2023, 3 avril 2025, 8 avril 2027 ; cases 2022, 2024 et 2026 vides).
La note de cadrage nationale du 1er août 2019 (CIG 92-93-94) ne cite, avant 2019, que
les sessions 2013, 2015 et 2017. Les calendriers d'inscription FNCDG de 2020 et de 2024
n'ouvrent pas cet examen. Sessions tenues de 2015 à 2025 : 2015, 2017, 2019, 2021,
2023, 2025. Pas de session en 2016, 2018, 2020, 2022 ni 2024.

2015 a eu lieu (épreuve du 7 avril 2015, rapport du jury du CDG 35). Le seul PDF
officiel encore en ligne est l'extrait de 2 pages du CDG 59, alors que la garde annonce
38 pages. Le dossier complet n'a pas été retrouvé sur les sites des CDG consultés
(59, 31, AURA, 2A, 13, 84, 72, CIG 92-93-94, CIG Versailles). Il n'est pas versé.
"""

from ..banques import DocumentComplementaire, EpreuveExterne

CONCOURS = "Attaché principal territorial"
FILIERE = "Administrative"
MATIERE = "Rédaction d'une note"

ARRETE = DocumentComplementaire(
    "rapport",
    "Arrêté du 17 mars 1988 fixant l'épreuve",
    "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000844123/",
)


def miroir(cdg: str, url: str) -> DocumentComplementaire:
    return DocumentComplementaire("sujet", f"Miroir {cdg}", url)


def epreuve(
    annee: int,
    sujet_url: str,
    miroirs: tuple[DocumentComplementaire, ...] = (),
) -> EpreuveExterne:
    return EpreuveExterne(
        CONCOURS,
        FILIERE,
        MATIERE,
        annee,
        sujet_url,
        documents_complementaires=(*miroirs, ARRETE),
        modalite="écrit",
    )
