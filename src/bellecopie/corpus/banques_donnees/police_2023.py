"""Sujets de la police nationale vérifiés, session 2023.

Lien seulement : le fichier reste sur www.police-nationale.interieur.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Police",
        "Commissaire",
        "Culture générale (sur un sujet d'ordre général)",
        2023,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/"
        "2023_cre_ext_et_ext_special_sujet_culture_generale.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Commissaire",
        "droit administratif général ou libertés publiques",
        2023,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/"
        "2023_cre_ext_et_ext_special_sujet_compostion_droit_administratif_general_liber"
        "te_publiques_droit_de_union_europeenne.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Commissaire",
        "droit pénal ou procédure pénale",
        2023,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/"
        "2023_cre_ext_et_ext_special_sujet_composition_droit_penal_general_procedure_pe"
        "nale.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Commissaire",
        "questions à réponses courtes de connaissances générales",
        2023,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/"
        "2023_cre_ext_et_ext_special_sujet_QRC_culture_generale.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Commissaire",
        "résolution de cas pratique",
        2023,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/2023_cre_ext_et_ext_special_sujet_cas%20pratique.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Gardien de la paix",
        "cas pratique",
        2023,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-05/Session_mars_2023_cas_pratique_gpx.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Officier",
        "Culture générale (sur un sujet d'ordre général)",
        2023,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/2023_off_commun_sujet_DCG%20principal.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Officier",
        "questions à réponses courtes de connaissances générales",
        2023,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/2023_off_commun_sujet_QRCCoG%20principal.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Officier",
        "questions à réponses courtes en droit administratif général ou libertés publiques",
        2023,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/2023_off_ext_sujet%20_qrc_droit_adm_libertes.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Officier",
        "questions à réponses courtes en droit pénal général et procédure pénale",
        2023,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/"
        "2023_off_ext_sujet_droit_p%C3%A9nal_procedure_penale.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Officier",
        "résolution de cas pratiques",
        2023,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/2023_off_commun_sujet_cas%20pratique.pdf",
        lien_seulement=True,
    ),
]
