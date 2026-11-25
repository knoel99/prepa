"""Sujets de la police nationale vérifiés, session 2025.

Lien seulement : le fichier reste sur www.police-nationale.interieur.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Police",
        "Commissaire",
        "Culture générale (sur un sujet d'ordre général)",
        2025,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/"
        "2025_cre_ext_et_ext_special_sujet_culture_generale.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Commissaire",
        "droit administratif général ou libertés publiques",
        2025,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/"
        "2025_cre_ext_et_ext_special_sujet_composition_droit_administratif_general_libe"
        "rte_publiques_droit_de_union_europeenne.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Commissaire",
        "droit pénal ou procédure pénale",
        2025,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/"
        "2025_cre_ext_et_ext_special_sujet_composition_droit_penal_general_procedure_pe"
        "nale.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Commissaire",
        "résolution de cas pratique",
        2025,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-06/2025_cre_ext_et_ext_special_sujet_cas%20pratique.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Gardien de la paix",
        "cas pratique — cas pratique GPX",
        2025,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-05/Session_mars_2025_externe_sujet_cas_pratique_GPX.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Gardien de la paix",
        "cas pratique — cas pratique GPX 2",
        2025,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-05/Session_septembre_2025_sujet_cas_pratique_GPX.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Police",
        "Officier",
        "le livret des questions à réponses courtes",
        2025,
        "https://www.police-nationale.interieur.gouv.fr/sites/policenationale/files/"
        "medias/documents/2026-05/Session_2025_QRC_option_OFF_ext.pdf",
        lien_seulement=True,
    ),
]
