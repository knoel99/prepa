"""Annales officielles de recrutement public : sessions réelles 2025 et 2026.

Les URL proviennent des pages d’annales des administrations. Le sujet de catégorie C est
commun aux ministères économiques et financiers. Les sujets DGDDI de catégories A et B
rassemblent plusieurs options : le libellé identifie celle retenue pour cette fiche.
Le PDF de PsyEN annoncé externe comme rapport 2026 affiche « interne » en couverture :
il est volontairement écarté. Les années désignent les sessions de recrutement.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Douanes",
        "Inspecteur externe",
        "Épreuve 2 - Institutions, droit et politiques communautaires (option B)",
        2026,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/DGDDI/recrutement-par-concours/categorie-A_licence/inspecteur-DGDDI/Insp%202026%20-%20EP2%20EXT%20M%C3%A9tropole.pdf",
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/DGDDI/recrutement-par-concours/categorie-A_licence/inspecteur-DGDDI/Rapport%20de%20jury%20INSP%202026.pdf",
    ),
    EpreuveExterne(
        "Douanes",
        "Contrôleur externe surveillance",
        "Épreuve 2 - Économie (option C)",
        2026,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/DGDDI/recrutement-par-concours/categorie-B_Bac/controleur-DGDDI-surveillance/SURV%20Epreuve%202%20Metro.pdf",
    ),
    EpreuveExterne(
        "Douanes",
        "Contrôleur externe opérations commerciales",
        "Épreuve 2 - Économie (option C)",
        2026,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/DGDDI/recrutement-par-concours/categorie-B_Bac/controleur-DGDDI-OCAG/CTL%202026%20-%20OPCO%20Epreuve%202%20Metro.pdf",
    ),
    EpreuveExterne(
        "Douanes",
        "Agent de constatation externe surveillance",
        "Cas pratique - Concours commun de catégorie C",
        2025,
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/DGFiP/recrutement-par-concours/categorie-C_brevet/Concours_Commun_C/2026_05_ccc_admissibilite_metropole2025.pdf",
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/DGFiP/recrutement-par-concours/categorie-C_brevet/Concours_Commun_C/2026_05_ccc_rapport_jury_2025_surveillance.pdf",
    ),
    EpreuveExterne(
        "Greffier",
        "Externe",
        "Questions juridiques - Première session",
        2026,
        "https://lajusticerecrute.fr/sites/default/files/2025-10/G2026S1_concours_externe_epreuve_2.pdf",
        "https://lajusticerecrute.fr/sites/default/files/2026-07/G2026S1-rapport_jury_0.pdf",
    ),
    EpreuveExterne(
        "DSGJ",
        "Externe",
        "Composition (option 1)",
        2026,
        "https://lajusticerecrute.fr/sites/default/files/2025-12/DSGJ2026_composition_externe.pdf",
        "https://lajusticerecrute.fr/sites/default/files/2026-10/dsgj_2026_rapport_jury.pdf",
    ),
    EpreuveExterne(
        "CPIP",
        "Externe",
        "Composition",
        2026,
        "https://lajusticerecrute.fr/sites/default/files/2026-10/composition_externe_CPIP_2026.pdf",
        "https://lajusticerecrute.fr/sites/default/files/2026-07/rapport_jury_cpip_2026.pdf",
    ),
    EpreuveExterne(
        "DGFiP",
        "Inspecteur externe",
        "QCM et QRC - Mathématiques, statistiques et probabilités",
        2026,
        "https://rejoindrelesfinancespubliques.economie.gouv.fr/files/files/concours/Annales/2026_A_ADM_Epreuve02_Maths_stats_probabilites.pdf",
        "https://rejoindrelesfinancespubliques.economie.gouv.fr/files/files/concours/Page%20inspecteur/2026_07_inspecteur_ext_rapp_jury.pdf",
    ),
    EpreuveExterne(
        "DGFiP",
        "Contrôleur externe",
        "Analyse de dossier",
        2026,
        "https://rejoindrelesfinancespubliques.economie.gouv.fr/files/files/concours/Annales/2026_B_ADM_Epreuve01_AD.pdf",
        "https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/DGFiP/recrutement-par-concours/categorie-B_bac/controleur-finances-publiques/2026_08_contr_ext_rapp_jury.pdf?v=1786543269",
    ),
    EpreuveExterne(
        "CAPET",
        "Économie et gestion",
        "Première épreuve écrite (bac+3)",
        2026,
        "https://www.devenirenseignant.gouv.fr/media/19480/download",
        "https://www.devenirenseignant.gouv.fr/media/21173/download",
    ),
    EpreuveExterne(
        "CAPLP",
        "Économie et gestion - Commerce et vente",
        "Épreuve écrite disciplinaire",
        2025,
        "https://www.devenirenseignant.gouv.fr/media/16492/download",
        "https://www.devenirenseignant.gouv.fr/media/17776/download",
    ),
    EpreuveExterne(
        "CAPEPS",
        "Externe",
        "Première épreuve écrite (bac+3)",
        2026,
        "https://www.devenirenseignant.gouv.fr/media/19289/download",
        "https://www.devenirenseignant.gouv.fr/media/20852/download",
    ),
    EpreuveExterne(
        "CPE",
        "Externe",
        "Composition (bac+5)",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/sujet-de-la-premi-re-preuve-crite-du-concours-externe-bac-5-et-du-troisi-me-concours-de-cpe-de-2026-480977.pdf",
        "https://www.education.gouv.fr/sites/default/files/document/rapport-du-jury-du-concours-externe-bac-5-et-du-troisieme-concours-de-recrutement-de-cpe-de-la.pdf",
    ),
    EpreuveExterne(
        "PsyEN",
        "Externe",
        "Questionnement relatif à la connaissance du système éducatif",
        2025,
        "https://www.education.gouv.fr/sites/default/files/document/474799.pdf",
        "https://www.education.gouv.fr/sites/default/files/document/474805.pdf",
    ),
    EpreuveExterne(
        "PsyEN",
        "Externe",
        "Questionnement relatif à la connaissance du système éducatif",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/Sujet%20de%20la%20premi%C3%A8re%20%C3%A9preuve%20%C3%A9crite%20du%20concours%20externe%20de%20PsyEn%20de%202026-479255.pdf",
    ),
    EpreuveExterne(
        "Gendarmerie",
        "Sous-officier externe",
        "Composition de culture générale - Septembre, zone 1",
        2026,
        "https://www.gendarmerie.interieur.gouv.fr/recrutement/content/download/61026/fichier/ZONE_1_SUJET_SOG1_SEPT2026.pdf?inLanguage=fre-FR&version=1",
    ),
    EpreuveExterne(
        "Rédacteur territorial",
        "Externe",
        "Questions - Finances, budgets et intervention économique",
        2025,
        "https://www.cdg-aura.fr/file/13278/download?token=1cd-mpjs",
    ),
    EpreuveExterne(
        "INP",
        "Conservateur externe",
        "Dissertation générale - Histoire européenne",
        2025,
        "https://assets10.keepeek.com/medias/domain12100/media100119/35817-1gnb7plm4l.pdf",
        "https://assets10.keepeek.com/medias/domain12100/media100119/35817-1gnb7plm4l.pdf",
    ),
    EpreuveExterne(
        "CNG",
        "Directeur d’établissement sanitaire, social et médico-social externe",
        "Économie",
        2025,
        "https://www.cng.sante.fr/documents/sujet-d3s-2025-eco-ext",
        "https://www.cng.sante.fr/documents/rapport-2025-presidente-jury-d3s",
    ),
]
