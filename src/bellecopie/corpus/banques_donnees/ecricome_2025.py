"""ECRICOME Prépa, session 2025 — écrits ECG et ECT. **Lien seulement.**

Relevé du 2026-11-13 sur les pages d'épreuve de https://www.ecricome.org/
(`ecricome-prepa-mathematiques/`, `-esh/`, `-hggmc/`, `-culture-generale/`,
`-economie-et-droit/`, `-management-et-gestion/`, `-resume-de-texte/`). Pages de garde
lues : « <Épreuve> Série ECG | Série Technologique, <date> 2025 » pour les sujets,
« ANNALES DU CONCOURS ECRICOME PREPA 2025 : <épreuve> » pour les annales.

Une ligne = (filière, matière, sujet, annales) ; chemins relatifs à
`https://www.ecricome.org/wp-content/uploads/`. Les **annales** réunissent sujet,
corrigé officiel, barème et rapport (« propriété exclusive d'ECRICOME ») : elles tiennent
lieu de rapport, mais ne sont jamais téléchargées ni injectées telles quelles. Avant
toute génération, il faut en extraire sujet et rapport (rôle `decoupeur-rapport`) et
écarter le corrigé officiel.

Langues vivantes : non reprises (un PDF par groupe de langues, pas de programme).
"""

from ._commerce import ecricome

_LIGNES: list[tuple[str, str, str | None, str | None]] = [
    (
        "ECG",
        "Maths approfondies",
        "2025/04/SUJETS-MATHS-APPROFONDIES-PREPA-2025-4h.pdf",
        "2025/10/ANNALES-PREPA_2025-Maths_-approfondies.pdf",
    ),
    (
        "ECG",
        "Maths appliquées",
        "2025/04/SUJETS-MATHS-APPLIQUEES-PREPA-2025-4h.pdf",
        "2025/10/ANNALES-PREPA_2025-Maths_-appliquees.pdf",
    ),
    (
        "ECG",
        "ESH",
        "2025/04/SUJET-ESH-PREPA-2025-4h.pdf",
        "2025/10/ANNALES-PREPA_2025-ESH.pdf",
    ),
    (
        "ECG",
        "HGGMC",
        "2025/04/SUJET-HGGMC-PREPA-2025-4h_compressed.pdf",
        "2025/10/ANNALES-PREPA_2025-HGGMC.pdf",
    ),
    # Pas de sujet seul sur la page : le lien du sujet est le PDF d'annales, qui le contient
    # (intitulés des deux sujets en tête des corrigés, page 5).
    (
        "ECG-ECT",
        "Culture générale",
        "2025/10/ANNALES-PREPA_-2025-CULTURE_-GENERALE.pdf",
        "2025/10/ANNALES-PREPA_-2025-CULTURE_-GENERALE.pdf",
    ),
    # Annales 2025 absentes de la page du résumé de texte (seule l'édition 2026 y figure).
    (
        "ECG",
        "Résumé de texte",
        "2025/04/SUJET-RESUME-DE-TEXTE-PREPA-2025-2H.pdf",
        None,
    ),
    (
        "ECT",
        "Maths technologiques",
        "2025/04/SUJETS-MATHS-SERIE-TECHNOLOGIQUE-PREPA-2025-4h.pdf",
        "2025/10/ANNALES-PREPA_-2025-Maths_-Technologiques.pdf",
    ),
    (
        "ECT",
        "Économie-droit",
        "2025/04/SUJET-ECONOMIE-ET-DROIT-PREPA-2025-4H_compressed.pdf",
        "2025/10/ANNALES-PREPA_2025-ECO_DROIT.pdf",
    ),
    (
        "ECT",
        "Management",
        "2025/04/SUJET-MANAGEMENT-ET-GESTION-PREPA-2025-2H.pdf",
        "2025/10/ANNALES-PREPA_2025-Management.pdf",
    ),
]

EPREUVES = [ecricome(2025, *ligne) for ligne in _LIGNES]
