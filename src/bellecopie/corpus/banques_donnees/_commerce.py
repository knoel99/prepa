"""Assistants des fichiers `bce_<annee>.py` et `ecricome_<annee>.py` (écoles de commerce)."""

from __future__ import annotations

from ..banques import EpreuveExterne

_BCE = "https://www.concours-bce.com/sites/default/files"


def bce(annee: int, filiere: str, matiere: str, _num: int, sujet: str, rapport: str | None):
    """Épreuve écrite de la banque BCE (concours-bce.com), pour les fichiers `bce_<annee>.py`.

    - **sujet** déposé à la session (`2025-04/<n°>.pdf`, ou `2026-04/<n°> - <INTITULÉ>.pdf`) ;
    - **rapport** de jury déposé après correction (`<mois>/<n°> - <intitulé> <année>.pdf` :
      sujet, répartition des notes, barème, remarques et conseils). None : non publié.

    L'école conceptrice est dans la matière (« Maths approfondies (ESSEC-HEC) ») : la BCE
    propose, pour une même discipline, un sujet par école ou groupe d'écoles conceptrices.
    Ancien nom de ces épreuves au catalogue : concours « HEC » (alias `ALIAS_IDENTITE`).
    """
    return EpreuveExterne(
        "BCE",
        filiere,
        matiere,
        annee,
        f"{_BCE}/{sujet}",
        f"{_BCE}/{rapport}" if rapport else None,
    )


_ECRICOME = "https://www.ecricome.org/wp-content/uploads"


def ecricome(annee: int, filiere: str, matiere: str, sujet: str | None, annales: str | None):
    """Épreuve ECRICOME Prépa : **lien seulement** (cf. `ecricome_2025`).

    `rapport_url` pointe le PDF d'annales, qui réunit sujet, corrigé officiel, barème et
    rapport. Rien n'est téléchargé (`telechargements()` vide) ni injecté (`lien_seulement`).
    """
    return EpreuveExterne(
        "ECRICOME",
        filiere,
        matiere,
        annee,
        f"{_ECRICOME}/{sujet}" if sujet else None,
        f"{_ECRICOME}/{annales}" if annales else None,
        lien_seulement=True,
    )
