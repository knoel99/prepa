"""Concours de rédacteur territorial : sujets nationaux publiés par le CDG du Rhône.

Une cellule pédagogique nationale des centres de gestion élabore les sujets. La page
« Rédacteur » de cdg-aura.fr (relevée le 2026-12-06) publie ceux des sessions 2019, 2021,
2023 et 2025, avec le rapport du jury du CDG du Rhône (cdg69), commun à toutes les
épreuves d'une session. Épreuves écrites : 3 octobre 2019, 14 octobre 2021, 19 octobre
2023 et 16 octobre 2025 (rapports du jury).

Décret n° 2012-942 du 1er août 2012 : le concours externe comporte une note sur dossier
et une série de questions dans le domaine choisi à l'inscription ; les concours interne et
de troisième voie, une note sur dossier dans ce domaine, au même sujet pour les deux voies.
Quatre domaines : finances, droit public, action sanitaire et sociale, droit civil.

La série de questions de finances 2025 figure déjà au registre (`recrutements_2025`).
"""

from ..banques import EpreuveExterne

CONCOURS = "Rédacteur territorial"
EXTERNE = "Externe"
INTERNE = "Interne et 3e concours"

#: Domaine au choix (décret n° 2012-942) → libellé de la matière, après « Questions - »
#: ou « Note - ». Le libellé des finances reprend celui déjà au registre.
DOMAINES = {
    "finances": "Finances, budgets et intervention économique",
    "droit_public": "Droit public",
    "action_sociale": "Action sanitaire et sociale",
    "droit_civil": "Droit civil",
}

_ANNALES = "https://www.cdg-aura.fr/sites/default/files/Annales/"
_RAPPORTS = "https://www.cdg-aura.fr/sites/default/files/Rapport%20de%20jurys/"

#: Rapport du jury du CDG du Rhône, un par session, commun aux neuf épreuves écrites.
RAPPORTS = {
    2019: _RAPPORTS + "cdg69-red-cc-2019-rpj.pdf",
    2021: _RAPPORTS + "c_red_2021_rapport_jury.pdf",
    2023: _RAPPORTS + "rapport_jury_redacteur_2023.pdf",
    2025: _RAPPORTS + "2025_rapport_jury_redacteur_0.pdf",
}


def session(
    annee: int,
    note_externe: str,
    questions: dict[str, str],
    notes_internes: dict[str, str],
) -> list[EpreuveExterne]:
    """Épreuves écrites d'une session ; `questions` et `notes_internes` : domaine → fichier."""

    def epreuve(filiere: str, matiere: str, fichier: str) -> EpreuveExterne:
        return EpreuveExterne(
            CONCOURS,
            filiere,
            matiere,
            annee,
            _ANNALES + fichier,
            RAPPORTS[annee],
            modalite="écrit",
        )

    return [
        epreuve(EXTERNE, "Note", note_externe),
        *(epreuve(EXTERNE, f"Questions - {DOMAINES[d]}", f) for d, f in questions.items()),
        *(epreuve(INTERNE, f"Note - {DOMAINES[d]}", f) for d, f in notes_internes.items()),
    ]
