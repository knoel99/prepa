"""Épreuves de banques externes (hors X / X-ENS) — catalogue et téléchargement.

Contrairement à l'X (fichiers résolus par `index.py` avec la nomenclature X), ces
épreuves sont décrites ici par métadonnées + URLs officielles. Deux usages :

- `BANQUES_EXTERNES` pilote `manage.py ingest_annales` : une `ExamContext` par entrée
  (l'énoncé n'est **pas réhébergé** sur le site — l'onglet Sujet renvoie à la banque) ;
- `telechargements()` est fusionné dans le manifest du corpus (`manifest.CORPUS`) pour que
  `bellecopie corpus` télécharge les PDF en local (usage hors-ligne : génération, OCR).

Les documents restent chez leur banque ; le téléchargement local sert la fabrique de
corrigés, pas la rediffusion.
"""

from __future__ import annotations

from dataclasses import dataclass

from .index import slug

_BCE = "https://www.concours-bce.com/sites/default/files"


@dataclass(frozen=True)
class EpreuveExterne:
    """Une épreuve d'une banque tierce : identité de catalogue + sources officielles."""

    concours: str
    filiere: str
    matiere: str
    annee: int
    #: URL officielle du sujet (téléchargement local + lien-out du site). None → repli banque.
    sujet_url: str | None = None
    #: URL officielle du rapport de jury, si publié.
    rapport_url: str | None = None

    @property
    def dossier(self) -> str:
        """Sous-dossier local, aligné sur le slug de catalogue (ASCII)."""
        return f"annales/{slug(self.concours, self.filiere, self.matiere, self.annee)}"

    def telechargements(self) -> dict[str, str]:
        """{chemin_local: url} des documents disponibles pour cette épreuve."""
        out: dict[str, str] = {}
        if self.sujet_url:
            out[f"{self.dossier}/sujet.pdf"] = self.sujet_url
        if self.rapport_url:
            out[f"{self.dossier}/rapport.pdf"] = self.rapport_url
        return out


# HEC (prépa ECG, banque BCE) — écrits 2025. Sujets officiels concours-bce.com, libres
# et vérifiés (200/application/pdf). Rapports : à énumérer (souvent chargés en JS côté BCE).
HEC_2025 = [
    EpreuveExterne(
        "HEC",
        "ECG",
        "Maths approfondies",
        2025,
        f"{_BCE}/2025-09/282%20-%20Math%C3%A9matiques%20appro%20ESSEC.HEC%20Paris%202025.pdf",
    ),
    EpreuveExterne(
        "HEC",
        "ECG",
        "Maths 2 approfondies",
        2025,
        f"{_BCE}/2025-10/283%20-%20Math%C3%A9matiques%202%20appro%20ESCP%20BS.HEC%20Paris%202025.pdf",
    ),
    EpreuveExterne(
        "HEC",
        "ECG",
        "Maths appliquées",
        2025,
        f"{_BCE}/2025-10/288%20-%20Maths%20appli%20ESSEC%20BS.%20HEC%20Paris%202025.pdf",
    ),
    EpreuveExterne(
        "HEC",
        "ECG",
        "Maths 2 appliquées",
        2025,
        f"{_BCE}/2025-10/287%20-%20Maths%202%20appli%20ESSEC%20BS%202025.pdf",
    ),
    EpreuveExterne(
        "HEC",
        "ECG",
        "Culture générale",
        2025,
        f"{_BCE}/2025-09/254%20-%20Diss%20Culture%20g%C3%A9n%C3%A9rale%20HEC%20Paris.%20EMLyon%202025.pdf",
    ),
    EpreuveExterne(
        "HEC", "ECG", "ESH", 2025, f"{_BCE}/2025-09/245%20-%20ESH%20HEC-ESSEC%202025.pdf"
    ),
    EpreuveExterne(
        "HEC",
        "ECG",
        "HGGMC",
        2025,
        f"{_BCE}/2025-09/265%20-%20%20Hist%20g%C3%A9o%20ESSEC%202025.pdf",
    ),
    EpreuveExterne(
        "HEC",
        "ECG",
        "Synthèse de textes",
        2025,
        f"{_BCE}/2025-09/304%20-%20Etude%20et%20synthe%CC%80se%20de%20textes%20ESCP%20BS.HEC%20Paris%202025.pdf",
    ),
    EpreuveExterne(
        "HEC",
        "ECG",
        "Management",
        2025,
        f"{_BCE}/2025-09/299%20-%20Management%20et%20sciences%20de%20gestion%20HEC%20Paris%202025.pdf",
    ),
]

# Toutes les épreuves de banques externes connues (union des sessions/banques).
BANQUES_EXTERNES: list[EpreuveExterne] = [*HEC_2025]


def telechargements() -> dict[str, str]:
    """{chemin_local: url} de tous les documents externes — fusionné dans manifest.CORPUS."""
    out: dict[str, str] = {}
    for epreuve in BANQUES_EXTERNES:
        out.update(epreuve.telechargements())
    return out
