"""Écrits de la filière PC des ENS : adresses telles que publiées par les banques."""

from ..banques import EpreuveExterne

_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads/"


def _adresse(document: str) -> str:
    return document if document.startswith("https://") else _BANQUE + document


def ecrit_pc(
    annee: int,
    matiere: str,
    sujet: str,
    rapport: str | None = None,
    *,
    provenance: str | None = None,
) -> EpreuveExterne:
    return EpreuveExterne(
        "ENS",
        "PC",
        matiere,
        annee,
        _adresse(sujet),
        _adresse(rapport) if rapport else None,
        sujet_provenance=provenance,
    )
