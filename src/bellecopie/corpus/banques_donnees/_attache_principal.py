"""Examen professionnel d'attaché principal territorial, filière administrative.

L'épreuve est nationale : une session, un sujet. Les autres centres sont des miroirs.
L'arrêté du 17 mars 1988 fixe l'épreuve. Ce n'est pas un programme de prépa.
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
