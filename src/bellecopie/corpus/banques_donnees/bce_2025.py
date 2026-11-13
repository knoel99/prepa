"""Banque commune d'épreuves (BCE), session 2025 — écrits ECG et ECT.

Relevé du 2026-11-13 sur https://www.concours-bce.com/annales (filtres année 2025,
voies générale et technologique, types Sujet et Rapport). Chaque PDF a été téléchargé et
sa page de garde lue : « Code sujet : <n°> » pour les sujets, « Conception <école>
Session 2025 » pour les rapports (les rapports scannés sans texte sont identifiés par
le numéro et l'intitulé du fichier, tels que listés par la banque).

Une ligne = (filière, matière, n° d'épreuve BCE, sujet, rapport) ; les chemins sont
relatifs à `https://www.concours-bce.com/sites/default/files/`, encodés comme sur la
page de la banque. L'école conceptrice figure dans la matière : deux écoles conçoivent
chacune leur sujet de la même discipline (deux fiches distinctes). La synthèse de
textes (304) est commune aux voies ECG et ECT : filière composée, une fiche par voie.

Langues (ELVi, épreuves 75 et 76) : non reprises. Un sujet couvre plusieurs langues
et les rapports sont publiés langue par langue ; pas de programme à injecter.
"""

from ._commerce import bce

_LIGNES: list[tuple[str, str, int, str, str | None]] = [
    (
        "ECG",
        "Maths approfondies (ESSEC-HEC)",
        282,
        "2025-04/282.pdf",
        "2025-09/282%20-%20Math%C3%A9matiques%20appro%20ESSEC.HEC%20Paris%202025.pdf",
    ),
    (
        "ECG",
        "Maths approfondies (emlyon)",
        295,
        "2025-04/295.pdf",
        "2026-01/295%20-%20Maths%20appro%20emlyon%20bs%202025.pdf",
    ),
    (
        "ECG",
        "Maths approfondies (EDHEC)",
        297,
        "2025-04/297.pdf",
        "2025-10/297%20-%20Maths%20appro%20EDHEC%20BS%202025.pdf",
    ),
    (
        "ECG",
        "Maths 2 approfondies (ESCP-HEC)",
        283,
        "2025-04/283.pdf",
        "2025-10/283%20-%20Math%C3%A9matiques%202%20appro%20ESCP%20BS.HEC%20Paris%202025.pdf",
    ),
    (
        "ECG",
        "Maths appliquées (ESSEC-HEC)",
        288,
        "2025-04/288.pdf",
        "2025-10/288%20-%20Maths%20appli%20ESSEC%20BS.%20HEC%20Paris%202025.pdf",
    ),
    (
        "ECG",
        "Maths appliquées (emlyon)",
        296,
        "2025-04/296.pdf",
        "2025-10/296%20-%20Maths%20appli%20emlyon%20bs%202025.pdf",
    ),
    (
        "ECG",
        "Maths appliquées (EDHEC)",
        298,
        "2025-04/298.pdf",
        "2025-10/298%20-%20Maths%20appli%20EDHEC%20BS%202025.pdf",
    ),
    (
        "ECG",
        "Maths 2 appliquées (ESSEC)",
        287,
        "2025-04/287.pdf",
        "2025-10/287%20-%20Maths%202%20appli%20ESSEC%20BS%202025.pdf",
    ),
    (
        "ECG",
        "ESH (ESSEC-HEC)",
        245,
        "2025-04/245.pdf",
        "2025-09/245%20-%20ESH%20HEC-ESSEC%202025.pdf",
    ),
    (
        "ECG",
        "ESH (ESCP-SKEMA)",
        270,
        "2025-04/270.pdf",
        "2025-09/270%20-%20ESH%20ESCP%20BS%20.SKEMA%20BS%202025.pdf",
    ),
    (
        "ECG",
        "HGGMC (ESSEC)",
        265,
        "2025-04/265.pdf",
        "2025-09/265%20-%20%20Hist%20g%C3%A9o%20ESSEC%202025.pdf",
    ),
    (
        "ECG",
        "HGGMC (ESCP)",
        266,
        "2025-04/266.pdf",
        "2025-10/266%20-%20Hist%20g%C3%A9o%20ESCP%20BS%202025.pdf",
    ),
    (
        "ECG",
        "Culture générale (EDHEC-ESSEC)",
        252,
        "2025-04/252.pdf",
        "2025-09/252%20-%20Diss%20culture%20g%C3%A9n%C3%A9rale%20%20EDHEC.ESSEC%202025.pdf",
    ),
    (
        "ECG",
        "Culture générale (emlyon-HEC)",
        254,
        "2025-04/254.pdf",
        "2025-09/254%20-%20Diss%20Culture%20g%C3%A9n%C3%A9rale%20HEC%20Paris.%20EMLyon%202025.pdf",
    ),
    (
        "ECG-ECT",
        "Synthèse de textes (ESCP-HEC)",
        304,
        "2025-04/304.pdf",
        "2025-09/304%20-%20Etude%20et%20synthe%CC%80se%20de%20textes%20ESCP%20BS.HEC%20Paris%202025.pdf",
    ),
    (
        "ECT",
        "Maths T (ESCP)",
        285,
        "2025-04/285.pdf",
        "2025-09/285%20-%20Math%C3%A9matiques%20T%20ESCP%202025.pdf",
    ),
    (
        "ECT",
        "Maths T (BSB)",
        294,
        "2025-04/294.pdf",
        "2025-10/294%20-%20Maths%20T%20BSB%202025.pdf",
    ),
    (
        "ECT",
        "Économie-droit (ESSEC)",
        273,
        "2025-04/273.pdf",
        "2025-09/273%20-%20Eco%20Droit%20ESSEC%202025.pdf",
    ),
    (
        "ECT",
        "Économie-droit (SCBS)",
        275,
        "2025-04/275.pdf",
        "2025-10/275%20-%20Economie-Droit%20SCBS%202025.pdf",
    ),
    (
        "ECT",
        "Management (HEC)",
        299,
        "2025-04/299.pdf",
        "2025-09/299%20-%20Management%20et%20sciences%20de%20gestion%20HEC%20Paris%202025.pdf",
    ),
    (
        "ECT",
        "Management (INSEEC)",
        300,
        "2025-04/300.pdf",
        None,
    ),  # rapport absent : aucun rapport publié sur concours-bce.com/annales (relevé du 2026-11-13)
    (
        "ECT",
        "Culture générale (Audencia)",
        250,
        "2025-04/250.pdf",
        "2025-10/250%20-%20Dissert%20Culture%20Generale%20AUDENCIA%202025.pdf",
    ),
    (
        "ECT",
        "Culture générale (Excelia)",
        255,
        "2025-04/255.pdf",
        "2025-10/255%20-%20Diss%20Culture%20G%C3%A9n%C3%A9rale%20Excelia%202025.pdf",
    ),
    (
        "ECT",
        "Résumé de texte (ICN-ISC)",
        305,
        "2025-05/305.pdf",
        "2025-09/305%20-%20R%C3%A9sum%C3%A9%20de%20texte%20ICN%20BS.ISC%20GE%202025.pdf",
    ),
]

EPREUVES = [bce(2025, *ligne) for ligne in _LIGNES]
