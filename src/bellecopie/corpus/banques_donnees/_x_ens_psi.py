"""Écrits de la banque X/inter-ENS en PSI et épreuve de physique propre à Ulm."""

from ..banques import DocumentComplementaire, EpreuveExterne

SACLAY = "https://ens-paris-saclay.fr/sites/default/files/CONCOURS"
ULM = "https://www.ens.psl.eu/sites/default/files"


def ecrit_psi(
    annee: int,
    matiere: str,
    sujet: str,
    rapport: str | None = None,
    *,
    provenance: str | None = None,
    complements: tuple[DocumentComplementaire, ...] = (),
) -> EpreuveExterne:
    concours = "ENS" if matiere == "Physique U" else "X-ENS"
    return EpreuveExterne(
        concours,
        "PSI",
        matiere,
        annee,
        sujet,
        rapport,
        sujet_provenance=provenance,
        documents_complementaires=complements,
    )
