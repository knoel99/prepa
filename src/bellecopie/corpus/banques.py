"""Épreuves de banques externes (hors X / X-ENS) — catalogue par métadonnées.

Contrairement à l'X (fichiers locaux résolus par `index.py`), ces épreuves ne sont
**pas réhébergées** : l'énoncé reste chez la banque (lien officiel), et le catalogue
n'en tient que la fiche. Rapports et corrigés s'ajoutent au fil de l'ingestion, sans
que le moteur X (résolution de fichiers, programmes MP) soit sollicité.

Ce registre pilote `manage.py ingest_annales` : une `ExamContext` par entrée.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EpreuveExterne:
    """Une épreuve d'une banque tierce, réduite à son identité de catalogue."""

    concours: str
    filiere: str
    matiere: str
    annee: int
    #: URL officielle où consulter l'énoncé (jamais réhébergé). None → repli par banque.
    sujet_url: str | None = None


# HEC (prépa ECG, banque BCE) — écrits 2025. Énoncés officiels : concours-bce.com,
# librement téléchargeables. Numéros d'épreuve BCE stables d'une session à l'autre.
_HEC_2025_MATIERES = (
    "Maths approfondies",
    "Maths 2 approfondies",
    "Maths appliquées",
    "Maths 2 appliquées",
    "Culture générale",
    "ESH",
    "HGGMC",
    "Contraction de texte",
    "Synthèse de textes",
    "Management",
)

# Liens directs confirmés (session 2025) ; les autres retombent sur le portail annales.
_HEC_2025_URLS = {
    "Maths approfondies": "https://www.concours-bce.com/annales/282-mathematiques-appro-essechec-paris-2025",
    "Culture générale": "https://www.concours-bce.com/sites/default/files/2025-09/254%20-%20Diss%20Culture%20g%C3%A9n%C3%A9rale%20HEC%20Paris.%20EMLyon%202025.pdf",
}

HEC_2025 = [
    EpreuveExterne("HEC", "ECG", matiere, 2025, _HEC_2025_URLS.get(matiere))
    for matiere in _HEC_2025_MATIERES
]

# Toutes les épreuves de banques externes connues (union des sessions/banques).
BANQUES_EXTERNES: list[EpreuveExterne] = [*HEC_2025]
