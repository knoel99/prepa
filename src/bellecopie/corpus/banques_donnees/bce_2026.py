"""Banque commune d'épreuves (BCE), session 2026 — écrits ECG et ECT.

Relevé du 2026-11-13 sur https://www.concours-bce.com/annales (filtres année 2026,
voies générale et technologique, types Sujet et Rapport). Chaque PDF a été téléchargé et
sa page de garde lue : « Code sujet : <n°> » pour les sujets, « Conception <école>
Session 2026 » pour les rapports (les rapports scannés sans texte sont identifiés par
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
        "2026-04/282%20-%20MATHEMATIQUES_APPROFONDIES_ESSEC%20BS_HEC_PARIS.pdf",
        "2026-10/282%20-%20Maths%20appro%20HEC%20Paris.ESSEC%20BS%202026.pdf",
    ),
    (
        "ECG",
        "Maths approfondies (emlyon)",
        295,
        "2026-04/295%20-%20MATHEMATIQUES_APPROFONDIES_EM_LYON_BS.pdf",
        "2026-09/295%20-%20Maths%20appro%20emlyon%202026.pdf",
    ),
    (
        "ECG",
        "Maths approfondies (EDHEC)",
        297,
        "2026-04/297%20-MATHEMATIQUES_APPROFONDIES_EDHEC_BS.pdf",
        "2026-10/297%20-%20Maths%20appro%20EDHEC%202026.pdf",
    ),
    (
        "ECG",
        "Maths 2 approfondies (ESCP-HEC)",
        283,
        "2026-04/283%20-%20MATHEMATIQUES_2_APPROFONDIES_ESCP__BS_HEC_PARIS.pdf",
        "2026-10/283%20-%20Maths%20appro%202%20HEC%20Paris.ESCP%20BS%202026.pdf",
    ),
    (
        "ECG",
        "Maths appliquées (ESSEC-HEC)",
        288,
        "2026-04/288%20-%20MATHEMATIQUES_APPLIQUEES_ESSEC_BS_HEC_PARIS%20-%20ESSEC%20Business%20School%20I%20HEC%20Paris.pdf",
        "2026-09/288%20-%20Maths%20appli%20ESSEC%20BS.HEC%20Paris%202026.pdf",
    ),
    (
        "ECG",
        "Maths appliquées (emlyon)",
        296,
        "2026-04/296%20-%20MATHEMATIQUES-APPLIQUEES_EM_LYON_BS.pdf",
        "2026-10/296%20-%20Maths%20appliqu%C3%A9es%20emLyon%20bs%202026.pdf",
    ),
    (
        "ECG",
        "Maths appliquées (EDHEC)",
        298,
        "2026-04/298%20-MATHEMATIQUES_APPLIQUEES_EDHEC_BS.pdf",
        "2026-10/298%20-%20Maths%20appli%20EDHEC%202026.pdf",
    ),
    (
        "ECG",
        "Maths 2 appliquées (ESSEC)",
        287,
        "2026-04/287%20-%20MATHEMATIQUES_2_APPLIQUEES_ESSEC_BS.pdf",
        "2026-09/287%20-%20Maths%202%20appli%20ESSEC%20BS-HEC%20Paris%202026.pdf",
    ),
    (
        "ECG",
        "ESH (ESSEC-HEC)",
        245,
        "2026-04/245%20-%20ESH_%20ESSEC_BS_HEC_PARIS.pdf",
        "2026-07/245%20-%20Rapport%20ESH%20ESSEC%20BS-HEC%20Paris%20%202026.pdf",
    ),
    (
        "ECG",
        "ESH (ESCP-SKEMA)",
        270,
        "2026-04/270%20-%20ESH_ESCP_BS_SKEMA_BS.pdf",
        "2026-09/270%20-%20Eco%20Socio%20ESCP.SKEMA%202026.pdf",
    ),
    (
        "ECG",
        "HGGMC (ESSEC)",
        265,
        "2026-04/265%20-%20HGG_ESSEC_BS.pdf",
        "2026-10/265%20-%20His%20g%C3%A9o%20ESSEC%202026.pdf",
    ),
    (
        "ECG",
        "HGGMC (ESCP)",
        266,
        "2026-04/266%20-%20HGG_ESCP_BS.pdf",
        None,
    ),  # rapport non paru au 2026-11-13
    (
        "ECG",
        "Culture générale (EDHEC-ESSEC)",
        252,
        "2026-04/252%20-%20DISSERTATION_DE_CULTURE_GENERALE_EDHEC_BS_ESSEC_BS.pdf",
        "2026-09/252%20-%20Diss%20culture%20g%C3%A9n%C3%A9rale%20EDHEC%20BS%20.ESSEC%20BS%202026.pdf",
    ),
    (
        "ECG",
        "Culture générale (emlyon-HEC)",
        254,
        "2026-04/254%20-%20DISSERTATION_DE_CULTURE_GENERALE_EM_LYON_HEC_PARIS.pdf",
        "2026-09/254%20-%20Diss%20Culture%20g%C3%A9n%C3%A9rale%20HEC%20Paris.%20EMLyon%202026.pdf",
    ),
    (
        "ECG-ECT",
        "Synthèse de textes (ESCP-HEC)",
        304,
        "2026-04/304%20-ETUDE_ET_SYNTHESE_DE_TEXTE_ESCP_BS_HEC_Paris.pdf",
        "2026-09/304%20-%20Etude%20et%20synthe%CC%80se%20de%20textes%20ESCP%20BS.HEC%20Paris%202026.pdf",
    ),
    (
        "ECT",
        "Maths T (ESCP)",
        285,
        "2026-04/285%20-%20MATHEMATIQUES_T_ESCP_BS.pdf",
        "2026-07/285%20-%20Rapport_Math%C3%A9matiques%20T%20ESCP%20BS%202026.pdf",
    ),
    (
        "ECT",
        "Maths T (BSB)",
        294,
        "2026-04/294%20-%20MATHEMATIQUES_T_BSB.pdf",
        "2026-09/294%20-%20Maths%20T%20BSB%20T%202026.pdf",
    ),
    (
        "ECT",
        "Économie-droit (ESSEC)",
        273,
        "2026-04/273%20-%20ECONOMIE_DROIT_ESSEC_BS.pdf",
        "2026-09/273%20-%20Eco-Droit%20ESSEC%20BS%202026.pdf",
    ),
    (
        "ECT",
        "Économie-droit (SCBS)",
        275,
        "2026-04/275%20-%20DROIT%20ET%20ECONOMIE%20-%20SCBS.pdf",
        None,
    ),  # rapport non paru au 2026-11-13
    (
        "ECT",
        "Management (HEC)",
        299,
        "2026-04/299%20-%20MANAGEMENT_ET_SCIENCES_DE_GESTION_HEC_PARIS.pdf",
        "2026-09/299%20-%20Management%20et%20sciences%20de%20gestion%20HEC%20Paris%202026.pdf",
    ),
    (
        "ECT",
        "Management (INSEEC)",
        300,
        "2026-04/300%20-%20MANAGEMENT_ET_SCIENCES_DE_GESTION_INSEEC.pdf",
        "2026-09/300%20-%20Management%20sciences%20gestion%20INSEEC%202026.pdf",
    ),
    (
        "ECT",
        "Culture générale (Audencia)",
        250,
        "2026-04/250%20-%20DISSERTATION_DE_CULTURE_GENERALE_AUDENCIA.pdf",
        "2026-10/250%20-%20Diss%20culture%20g%C3%A9n%C3%A9rale%20%20Audencia%202026.pdf",
    ),
    (
        "ECT",
        "Culture générale (Excelia)",
        255,
        "2026-04/255%20-DISSERTATION_DE_CULTURE_GENERALE_EXCELIA_BS.pdf",
        None,
    ),  # rapport non paru au 2026-11-13
    (
        "ECT",
        "Résumé de texte (ICN-ISC)",
        305,
        "2026-04/305%20-RESUME_DE_TEXTE_ICN_BS_ISC_PARIS.pdf",
        "2026-09/305%20-%20R%C3%A9sum%C3%A9%20ICN%20BS.ISC%20BS%202026.pdf",
    ),
]

EPREUVES = [bce(2026, *ligne) for ligne in _LIGNES]
