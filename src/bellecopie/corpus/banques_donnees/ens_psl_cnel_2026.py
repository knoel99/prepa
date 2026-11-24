"""Sujets écrits 2026 du concours normalien étudiant en lettres de l’ENS-PSL."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_ARTS = "rapport_du_jury_du_departement_arts_cnel_2026_ens-psl.pdf"
_PHILOSOPHIE = "rapport_du_jury_philosophie_cnel_2026_ens-psl.pdf"

EPREUVES = []

for matiere, sujet, page, jury, provenance in (
    (
        "Droit",
        "sujets_cnel_droit_2026.pdf",
        1,
        "rapport_du_concours_normaliennes_etudiantes_du_parcours_droit_de_lens-psl_-_2026.pdf",
        "Le sujet distribué donne trois choix aux pages 1 à 4. Le jury commente les "
        "deux types de devoir à la page 2 de son rapport.",
    ),
    (
        "Philosophie",
        _PHILOSOPHIE,
        2,
        _PHILOSOPHIE,
        "La consigne se trouve en fin de page 2. Le texte de Locke et les observations "
        "du jury suivent aux pages 3 et 4.",
    ),
    (
        "Études cinématographiques",
        _ARTS,
        3,
        _ARTS,
        "Le jury identifie la séquence « Baby, You Knock Me Out » de Beau fixe sur New "
        "York et précise la question posée.",
    ),
    (
        "Études théâtrales",
        _ARTS,
        3,
        _ARTS,
        "Le jury reproduit la citation de Joël Pommerat et la consigne du commentaire à la page 3.",
    ),
    (
        "Histoire de l'art",
        _ARTS,
        4,
        _ARTS,
        "Le jury donne le sujet « Les mots dans les arts visuels » et indique les "
        "époques et les médiums attendus.",
    ),
    (
        "Musicologie",
        _ARTS,
        2,
        _ARTS,
        "Le jury décrit le commentaire et l’analyse harmonique des mesures 1 à 26. La "
        "partition distribuée reste à retrouver pour confirmer l’identification de la "
        "sonate.",
    ),
):
    adresse = f"{_PSL}/{sujet}"
    EPREUVES.append(
        EpreuveExterne(
            "ENS-PSL",
            "CNEL Lettres",
            matiere,
            2026,
            f"{adresse}#page={page}" if page > 1 else adresse,
            f"{_PSL}/{jury}",
            sujet_provenance=provenance,
        )
    )
