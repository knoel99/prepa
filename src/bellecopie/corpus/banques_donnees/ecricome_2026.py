"""ECRICOME Prépa, session 2026 — écrits ECG et ECT. **Lien seulement.**

Relevé du 2026-11-13 sur les pages d'épreuve de https://www.ecricome.org/ (mêmes pages
que `ecricome_2025`). Pages de garde lues : « <Épreuve> Série ECG | Série Technologique |
Séries ECG et Technologique, <date> avril 2026 » pour les sujets, « ANNALES DU CONCOURS
ECRICOME PRÉPAS ECG/ECT 2026 : <épreuve> » pour les annales (déposées en 2026-09).

Une ligne = (filière, matière, sujet, annales) ; chemins relatifs à
`https://www.ecricome.org/wp-content/uploads/`, encodés comme sur la page (accents
décomposés). Les annales réunissent sujet, corrigé officiel, barème et rapport : jamais
téléchargées ni injectées telles quelles (voir `ecricome_2025`).
"""

from ._commerce import ecricome

_LIGNES: list[tuple[str, str, str | None, str | None]] = [
    (
        "ECG",
        "Maths approfondies",
        "2026/04/02-MATH-APPROFONDIES-2026.pdf",
        "2026/09/ANNALES-PREPA-2026-Mathematiques-approfondies.pdf",
    ),
    (
        "ECG",
        "Maths appliquées",
        "2026/04/01-MATH-APPLIQUE%CC%81ES-2026.pdf",
        "2026/09/ANNALES-PREPA-2026-Mathematiques-appliquees.pdf",
    ),
    (
        "ECG",
        "ESH",
        "2026/04/06-ESH-2026.pdf",
        "2026/09/ANNALES-PREPA-2026-ESH.pdf",
    ),
    (
        "ECG",
        "HGGMC",
        "2026/04/05-HGGMC-2026_compressed.pdf",
        "2026/09/ANNALES-PREPA-2026-HGGMC.pdf",
    ),
    (
        "ECG-ECT",
        "Culture générale",
        "2026/04/09-CULTURE-GE%CC%81NE%CC%81RALE-2026.pdf",
        "2026/09/ANNALES-PREPA-2026-Culture-Generale.pdf",
    ),
    (
        "ECG",
        "Résumé de texte",
        "2026/04/10-RESUME-DE-TEXTE-2026.pdf",
        "2026/09/ANNALES-PREPA-2026-Resume.pdf",
    ),
    (
        "ECT",
        "Maths technologiques",
        "2026/04/03-MATH-TECHNOLOGIE-2026.pdf",
        "2026/09/ANNALES-PREPA-2026-Mathematiques-Technologiques.pdf",
    ),
    (
        "ECT",
        "Économie-droit",
        "2026/04/07-ECONOMIE-ET-DROIT-2026.pdf",
        "2026/09/ANNALES-PREPA-2026-Economie-droit.pdf",
    ),
    (
        "ECT",
        "Management",
        "2026/04/11-MANAGEMENT-GESTION-2026.pdf",
        "2026/09/ANNALES-PREPA-2026-Management.pdf",
    ),
]

EPREUVES = [ecricome(2026, *ligne) for ligne in _LIGNES]
