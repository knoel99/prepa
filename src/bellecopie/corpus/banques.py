"""Épreuves de banques externes (hors X / X-ENS) — métadonnées et téléchargement local.

Contrairement à l'X (fichiers résolus par `index.py` avec la nomenclature X), ces
épreuves sont décrites ici par métadonnées + URLs officielles.

`telechargements()` est fusionné dans le manifest du corpus (`manifest.CORPUS`) pour
un usage hors-ligne (génération, OCR). `manage.py ingest_annales` sans `--dir` ne
couvre que Maths A, X / X-ENS (manifeste). `ingest_annales --dir` publie les dossiers
locaux de toutes les banques ; l'API de lecture les sert alors comme le reste du catalogue.

Les documents restent chez leur banque ; le téléchargement local sert la fabrique de
corrigés, pas la rediffusion.
"""

from __future__ import annotations

import importlib
import pkgutil
import re
from dataclasses import dataclass, replace
from typing import Literal

from .index import slug, slugs_rattaches


def est_pdf_rennes(url: str) -> bool:
    """Le serveur de documents de l’ENS Rennes termine les liens PDF par `-pdf`."""
    return url.startswith("https://www.ens-rennes.fr/medias/fichier/") and _sans_page_pdf(
        url
    ).endswith("-pdf")


def _sans_page_pdf(url: str) -> str:
    """Retire l’ancre du lecteur PDF pour le téléchargement du fascicule entier.

    Les fragments désignant un membre d’archive ZIP restent significatifs.
    """
    return re.sub(r"(\.pdf|-pdf)#page=[1-9]\d*$", r"\1", url)


def _est_pdf(url: str) -> bool:
    """Les PDF directs et les liens documentaires de Rennes, du ministère et de l’UPS."""
    return (
        url.endswith(".pdf")
        or est_pdf_rennes(url)
        or bool(re.search(r"/media/\d+/download$", url))
        # Les centres de gestion d’Auvergne-Rhône-Alpes servent leurs PDF par ce lien.
        or bool(
            re.fullmatch(r"https://www\.cdg-aura\.fr/file/\d+/download(?:\?token=[\w-]+)?", url)
        )
        or bool(
            re.fullmatch(
                r"https://prepas\.org/index\.php\?module=Sujets&voir=get&file=doc-[0-9a-f]{20}", url
            )
        )
    )


@dataclass(frozen=True)
class DocumentComplementaire:
    onglet: Literal["sujet", "rapport"]
    libelle: str
    url: str


@dataclass(frozen=True)
class EpreuveExterne:
    """Une épreuve d'une banque tierce : identité de catalogue + sources officielles."""

    concours: str
    filiere: str
    matiere: str
    annee: int
    #: URL du sujet, officielle sauf si sujet_provenance indique une reproduction ou un relevé.
    sujet_url: str | None = None
    #: URL officielle du rapport de jury (PDF ou page). None si non publié.
    rapport_url: str | None = None
    #: Banque qui n'autorise que le lien (ECRICOME) : rien n'est téléchargé, réhébergé ni
    #: injecté au modèle tel quel. Le catalogue garde les liens vers la banque.
    lien_seulement: bool = False
    #: Source textuelle explicite ; None conserve la détection PDF et les pages en lien.
    #: Seules les pages avec un extracteur dédié peuvent être téléchargées en texte.
    sujet_format: Literal["html"] | None = None
    #: Attribution publique d’un fac-similé ou d’un intitulé relevé hors de la banque.
    sujet_provenance: str | None = None
    documents_complementaires: tuple[DocumentComplementaire, ...] = ()
    #: Modalité de l’épreuve, quand elle a été relevée sur le sujet.
    modalite: Literal["écrit", "oral", "pratique"] | None = None

    @property
    def dossier(self) -> str:
        """Sous-dossier local, aligné sur le slug de catalogue (ASCII)."""
        return f"annales/{slug(self.concours, self.filiere, self.matiere, self.annee)}"

    def telechargements(self) -> dict[str, str]:
        """{chemin_local: url} des PDF et sources HTML explicitement déclarées.

        Vide pour une épreuve `lien_seulement` : la banque n'autorise que le lien.
        """
        out: dict[str, str] = {}
        if self.lien_seulement:
            return out
        if self.sujet_url:
            sujet = _sans_page_pdf(self.sujet_url)
            if self.sujet_format == "html":
                out[f"{self.dossier}/sujet.txt"] = self.sujet_url
            elif _est_pdf(sujet):
                out[f"{self.dossier}/sujet.pdf"] = sujet
        if self.rapport_url:
            rapport = _sans_page_pdf(self.rapport_url)
            if _est_pdf(rapport):
                out[f"{self.dossier}/rapport.pdf"] = rapport
        return out


_CCMP = "https://concoursminesponts.fr/wp-content/uploads/2026"


def _mines(filiere: str, matiere: str, fichier: str) -> EpreuveExterne:
    """Épreuve écrite scientifique du Concours Commun Mines-Ponts, session 2026.

    `fichier` est le nom relevé sur concoursminesponts.fr/annales/ (dossier compris) :
    aucun motif régulier n'existe — maths, chimie et informatique sont déposées en
    `2026/04/` avec des tirets, la physique en `2026/05/` avec des underscores et
    l'année, et les sciences industrielles seulement en archive `.zip`.
    Rapport de jury 2026 : document commun à toutes les épreuves, cf. `RAPPORTS_2026`.
    """
    return EpreuveExterne("Mines-Ponts", filiere, matiere, 2026, f"{_CCMP}/{fichier}")


# Concours Commun Mines-Ponts 2026 — les 25 sujets écrits scientifiques, relevés et
# vérifiés un à un sur concoursminesponts.fr/annales/ (page de garde contrôlée :
# « A2026 – <MATIÈRE> <N> <FILIÈRE> »). Quatre filières seulement : MP, MPI, PC, PSI.
# Français et langues sont hors périmètre (pas de programme officiel à injecter).
# En MP, SI et Informatique sont deux options exclusives : les deux sujets existent.
MINES_2026 = [
    _mines("MP", "Maths 1", "04/Maths-MP-1.pdf"),
    _mines("MP", "Maths 2", "04/Maths-MP-2.pdf"),
    _mines("MP", "Physique 1", "05/Physique_MP_1_2026.pdf"),
    _mines("MP", "Physique 2", "05/Physique_MP_2_2026.pdf"),
    _mines("MP", "Chimie", "04/Chimie-MP.pdf"),
    _mines("MP", "Informatique", "04/Info-option-MP.pdf"),
    _mines("MP", "Sciences industrielles", "05/MP.zip#MP/SI_MP.pdf"),
    _mines("MPI", "Maths 1", "04/Maths-MPI-1.pdf"),
    _mines("MPI", "Maths 2", "04/Maths-MPI-2.pdf"),
    _mines("MPI", "Physique 1", "05/Physique_MPI_1_2026.pdf"),
    _mines("MPI", "Physique 2", "05/Physique_MPI_2_2026.pdf"),
    _mines("MPI", "Informatique 1", "04/MPI_Info_1.pdf"),
    _mines("MPI", "Informatique 2", "04/MPI-Info-2.pdf"),
    _mines("PC", "Maths 1", "04/Maths-PC-1.pdf"),
    _mines("PC", "Maths 2", "04/Maths-PC-2.pdf"),
    _mines("PC", "Physique 1", "05/Physique_PC_1_2026.pdf"),
    _mines("PC", "Physique 2", "05/Physique_PC_2_2026.pdf"),
    _mines("PC", "Chimie", "04/Chimie-PC.pdf"),
    _mines("PSI", "Maths 1", "04/Maths-PSI-1.pdf"),
    _mines("PSI", "Maths 2", "04/Maths-PSI-2.pdf"),
    _mines("PSI", "Physique 1", "05/Physique_PSI_1_2026.pdf"),
    _mines("PSI", "Physique 2", "05/Physique_PSI_2_2026.pdf"),
    _mines("PSI", "Chimie", "04/Chimie-PSI.pdf"),
    _mines("PSI", "Sciences industrielles", "05/PSI.zip#PSI/SI_PSI.pdf"),
    # Épreuve unique commune aux trois filières (mention explicite en page 1 du sujet),
    # comme l'Informatique B de l'X : une seule copie couvre MP, PC et PSI.
    _mines("MP-PC-PSI", "Informatique commune", "04/Info-Commune.pdf"),
    # Épreuves communes aux quatre filières (un seul sujet chacune).
    _mines("MP-MPI-PC-PSI", "Français", "04/Francais.pdf"),
    _mines("MP-MPI-PC-PSI", "Langue vivante", "04/Langues.pdf"),
]

_CENTRALE = "https://www.concours-centrale-supelec.fr/sites/default/files/documents"


def _centrale(filiere: str, matiere: str, code: str) -> EpreuveExterne:
    """Épreuve écrite Centrale-Supélec 2026. Les PDF sont servis sous un **code opaque**
    (M098, P086, S028…) relevé dans le HTML de concours-centralesupelec.fr/sujets-rapports :
    aucun motif n'est déductible de la filière ni de l'année — chaque code a été vérifié
    sur la page de garde (« <épreuve> | <filière> | 2026 »).
    """
    return EpreuveExterne("Centrale-Supélec", filiere, matiere, 2026, f"{_CENTRALE}/{code}.pdf")


# Concours Centrale-Supélec 2026 — 5 filières. Les sujets communs à plusieurs filières
# (Maths MP/MPI, Rédaction et LV des quatre filières classiques) portent la filière
# composée, comme l'Informatique B de l'X : une seule copie couvre les filières citées.
CENTRALE_2026 = [
    _centrale("MP-MPI", "Maths 1", "M098"),
    _centrale("MP-MPI", "Maths 2", "M104"),
    _centrale("MP", "Physique-chimie 1", "P086"),
    _centrale("MP", "Physique-chimie 2", "P097"),
    # En MP, l'informatique et les S2I sont deux options exclusives : les deux sujets existent.
    _centrale("MP", "Informatique", "I021"),
    _centrale("MP", "Sciences industrielles", "S028"),
    _centrale("MPI", "Physique-chimie 1", "P081"),
    _centrale("MPI", "Physique-chimie 2", "P093"),
    _centrale("MPI", "Informatique", "I022"),
    _centrale("PC", "Maths 1", "M077"),
    _centrale("PC", "Maths 2", "M089_0"),
    _centrale("PC", "Physique 1", "P092_0"),
    _centrale("PC", "Physique 2", "P075"),
    _centrale("PC", "Chimie", "X011_1"),
    _centrale("PSI", "Maths 1", "M103"),
    _centrale("PSI", "Maths 2", "M096"),
    _centrale("PSI", "Physique-chimie 1", "P104"),
    _centrale("PSI", "Physique-chimie 2", "P101"),
    _centrale("PSI", "Sciences industrielles", "S027"),
    _centrale("TSI", "Maths 1", "M085"),
    _centrale("TSI", "Maths 2", "M100"),
    _centrale("TSI", "Physique-chimie 1", "P094"),
    _centrale("TSI", "Physique-chimie 2", "P087"),
    _centrale("TSI", "Sciences industrielles", "S026"),
    _centrale("MP-MPI-PC-PSI", "Rédaction", "R131_1"),
    _centrale("MP-MPI-PC-PSI", "Anglais", "G079-LV009"),
    _centrale("TSI", "Rédaction", "R132"),
    _centrale("TSI", "Anglais", "G078-LV009"),
]

# `annales écrits` (avec l'espace et l'accent) percent-encodé : c'est le nom du répertoire.
_CCINP = "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026"


def _ccinp(filiere: str, matiere: str, dossier: str, fichier: str) -> EpreuveExterne:
    """Épreuve écrite CCINP 2026 (concours-commun-inp.fr, section Annales par filière).

    Le site propose les liens avec `?download=true` ; la même URL sans requête sert le
    même PDF — on la garde nue pour que `telechargements()` la reconnaisse comme PDF.
    Les codes d'épreuve (MP1M1, PSI3MO…) sont imprimés sur la page de garde du sujet.
    """
    return EpreuveExterne("CCINP", filiere, matiere, 2026, f"{_CCINP}/{dossier}/{fichier}.pdf")


# CCINP 2026 — 6 filières + les épreuves communes. En MP, informatique et sciences
# industrielles sont deux options exclusives (les deux sujets existent), comme en PSI/TSI.
CCINP_2026 = [
    _ccinp("MP", "Maths 1", "MP", "2026_MP1M1"),
    _ccinp("MP", "Maths 2", "MP", "2026_MP3M2"),
    _ccinp("MP", "Physique", "MP", "2026_MP5P"),
    _ccinp("MP", "Physique-chimie", "MP", "2026_MP2PC"),
    _ccinp("MP", "Informatique", "MP", "2026_MP7IN"),
    _ccinp("MP", "Sciences industrielles", "MP", "2026_MP7SI_SUJET"),
    _ccinp("MPI", "Maths 1", "MPI", "2026_MPI1M1"),
    _ccinp("MPI", "Maths 2", "MPI", "2026_MPI3M2"),
    _ccinp("MPI", "Physique-chimie", "MPI", "2026_MPI2PC"),
    _ccinp("MPI", "Informatique", "MPI", "2026_MPI5IN"),
    _ccinp("PC", "Maths", "PC", "2026_PC1M"),
    _ccinp("PC", "Physique", "PC", "2026_PC2P"),
    _ccinp("PC", "Chimie", "PC", "2026_PC3C"),
    _ccinp("PC", "Modélisation de systèmes physiques ou chimiques", "PC", "2026_PC7MO"),
    _ccinp("PC", "Informatique", "PC", "2026_PC5IN_SUJET"),
    _ccinp("PSI", "Maths", "PSI", "2026_PSI1M"),
    _ccinp("PSI", "Physique-chimie", "PSI", "2026_PSI2PC"),
    _ccinp("PSI", "Modélisation et ingénierie numérique", "PSI", "2026_PSI3MO"),
    _ccinp("PSI", "Informatique", "PSI", "2026_PSI5IN_SUJET"),
    _ccinp("PSI", "Sciences industrielles", "PSI", "2026_PSI7SI_SUJET"),
    _ccinp("TSI", "Maths", "TSI", "2026_TSI1M"),
    _ccinp("TSI", "Physique-chimie", "TSI", "2026_TSI2PC"),
    _ccinp("TSI", "Modélisation", "TSI", "2026_TSI3MO"),
    _ccinp("TSI", "Informatique", "TSI", "2026_TSI5IN_SUJET"),
    _ccinp("TSI", "Sciences industrielles", "TSI", "2026_TSI7SI_SUJET"),
    _ccinp("TPC", "Maths", "TPC", "2026_TPC1M"),
    _ccinp("TPC", "Physique", "TPC", "2026_TPC2P"),
    _ccinp("TPC", "Chimie", "TPC", "2026_TPC3C"),
    _ccinp("TPC", "Informatique", "TPC", "2026_TPC5IN_SUJET"),
    # Comme en PC (même code d'épreuve 7MO), la modélisation TPC porte sur les systèmes
    # physiques ou chimiques : c'est le programme de physique qu'il faut injecter, pas
    # celui de SII — que la TPC n'a d'ailleurs pas.
    _ccinp("TPC", "Modélisation de systèmes physiques ou chimiques", "TPC", "2026_TPC7MO"),
    # Épreuves communes aux six filières. Seule la LV la plus passée (anglais) est reprise :
    # les autres langues sont le même exercice sur un autre texte.
    _ccinp("MP-MPI-PC-PSI-TPC-TSI", "Français-philosophie", "Ep%20communes", "2026_FP4"),
    _ccinp("MP-MPI-PC-PSI-TPC-TSI", "Anglais", "Ep%20communes", "2026_LVA6AN"),
]

_E3A = "https://www.e3a-polytech.fr/wp-content/uploads/2026"


def _e3a(filiere: str, matiere: str, fichier: str) -> EpreuveExterne:
    """Épreuve écrite **propre** à e3a-Polytech 2026 (maths, physique-chimie).

    Les épreuves d'informatique, de sciences industrielles, de français-philosophie et de
    LV d'e3a sont **mutualisées avec le CCINP** (mêmes codes MP7IN, PSI7SI, FP4, LVA6AN,
    mêmes PDF) : elles sont déjà au catalogue sous « CCINP » et ne sont pas redoublées ici.
    """
    return EpreuveExterne("e3a-Polytech", filiere, matiere, 2026, f"{_E3A}/07/{fichier}.pdf")


E3A_2026 = [
    _e3a("MP", "Maths", "BAT_IMPRIMEUR_MP-Math-2026"),
    _e3a("MP", "Physique-chimie", "BAT_IMPRIMEUR_MP-Phys_Chimie-2026"),
    _e3a("MPI", "Maths", "BAT_IMPRIMEUR_MPI-Math-2026"),
    _e3a("MPI", "Physique-chimie", "BAT_IMPRIMEUR_MPI-Phys_Chimie-2026"),
    _e3a("PC", "Maths", "BAT_IMPRIMEUR_PC-Math-2026"),
    # Nom de fichier fautif côté e3a (« Chime ») : conservé tel quel, c'est l'URL servie.
    _e3a("PC", "Physique-chimie", "BAT_IMPRIMEUR_PC-Phys_Chime-2026"),
    _e3a("PSI", "Maths", "BAT_IMPRIMEUR_PSI-Math-2026"),
    _e3a("PSI", "Physique-chimie", "BAT_IMPRIMEUR_PSI-Phys_Chimie-2026"),
]


def _pt(matiere: str, fichier: str) -> EpreuveExterne:
    """Épreuve écrite de la Banque filière PT 2026 (banquept.fr, rubrique annales écrites)."""
    return EpreuveExterne(
        "Banque PT", "PT", matiere, 2026, f"https://www.banquept.fr/documents/2026/{fichier}.pdf"
    )


# Banque PT 2026 — les 14 épreuves écrites, seule banque de la filière PT.
BANQUE_PT_2026 = [
    _pt("Maths A", "math_a_2026_pt"),
    _pt("Maths B", "math_b_2026_pt"),
    _pt("Maths C", "math_c_2026_pt"),
    _pt("Physique A", "ph_a_2026_pt"),
    _pt("Physique B - chimie", "ph_b_ch_2026_pt"),
    _pt("Physique B - thermodynamique", "ph_b_th_2026_pt"),
    _pt("Informatique et modélisation", "info_mod_2026_pt"),
    _pt("Sciences industrielles A", "si_a_2026_pt"),
    _pt("Sciences industrielles B", "si_b_2026_pt"),
    _pt("Sciences industrielles C", "si_c_2026_pt"),
    _pt("Français A", "fr_a_2026_pt"),
    _pt("Français B", "fr_b_2026_pt"),
    _pt("Langue vivante A", "lv_a_2026_pt"),
    _pt("Langue vivante B", "lv_b_2026_pt"),
]

_ATS = "https://www.concoursats.fr/pdfs/ats/annales/2026"

# Concours ATS (banque ATS, ENSEA) 2026 — tronc commun + une épreuve par option.
# Les couvertures ATS n'impriment pas le millésime : c'est le répertoire /2026/ qui date.
ATS_2026 = [
    EpreuveExterne("ATS", "ATS", m, 2026, f"{_ATS}/{f}.pdf")
    for m, f in [
        ("Maths", "Maths_ATS_956_2026"),
        ("Physique", "Physique_ATS_957_2026"),
        ("Sciences industrielles", "SI_ATS_959_2026"),
        ("Génie civil", "Civil_ATS_929_2026"),
        ("Français", "Francais_ATS_958_2026"),
        ("Anglais", "Anglais_ATS_960_2026"),
    ]
]

_G2E = "https://concoursg2e.univ-lorraine.fr/wp-content/uploads/2026/05"

# Concours G2E (géologie, eau, environnement — écoles d'ingénieurs), filière BCPST.
G2E_2026 = [
    EpreuveExterne("G2E", "BCPST", m, 2026, f"{_G2E}/{f}.pdf")
    for m, f in [
        ("Maths", "maths-2026"),
        ("Physique", "physique-2026"),
        ("Chimie", "chimie-2026"),
        ("Biologie", "biologie-2026"),
        ("Géologie", "geologie-2026"),
        ("Composition française", "compo-2026-principal-"),
    ]
]

_AGRO = "https://www.concours-agro-veto.fr/sites/default/files/media"

# Banque Agro-Véto (SCAV) 2026 — voies BCPST et TB. Les langues facultatives (allemand,
# espagnol, italien) sont écartées : même exercice, autre texte.
AGRO_VETO_2026 = [
    EpreuveExterne("Agro-Véto", f, m, 2026, f"{_AGRO}/{d}.pdf")
    for f, m, d in [
        ("BCPST", "Maths", "2026-04/bcpst_0426_sp"),
        ("BCPST", "Modélisation mathématique et informatique", "2026-04/bcpst_0226_sp"),
        ("BCPST", "Physique", "2026-04/bcpst_0826_sp"),
        ("BCPST", "Chimie", "2026-04/bcpst_0326_sp"),
        ("BCPST", "Biologie", "2026-04/bcpst_0126_sp"),
        ("BCPST", "SVT", "2026-04/bcpst_0626_sp"),
        ("BCPST", "Humanités", "2026-04/bcpst_0726_sp"),
        ("BCPST", "Anglais", "2026-05/bcpst_0926_sp_1"),
        ("TB", "Méthodes de calcul et raisonnement", "2026-04/tb_0526_sp"),
        ("TB", "Algorithmique et informatique", "2026-04/tb_0726_sp"),
        ("TB", "Physique-chimie", "2026-04/tb_0426_sp"),
        ("TB", "Biotechnologies", "2026-04/tb_0326_sp_0"),
        ("TB", "SVT", "2026-04/tb_0126_sp"),
        ("TB", "Composition française", "2026-04/tb_0226_sp"),
        ("TB", "Anglais", "2026-04/tb_0626_sp"),
    ]
]

_ENS_PSL = "https://www.ens.psl.eu/sites/default/files"
_ENS_SACLAY = "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_PSI/2026"
_BANQUES_ECOLES = "https://banques-ecoles.fr/cms/wp-content/uploads/2026/07"

# Lot L1 (docs/PLAN-BANQUES.md, § 4), relevé le 2026-11-12. Chaque URL a été vue sur la page
# officielle (ens.psl.eu « Rapports et sujets 2026 » MP, MPI, PC, PSI, BCPST ; ENS Paris-Saclay,
# annales du concours de 1re année) et contrôlée : HTTP 200, application/pdf, page de garde de
# la bonne épreuve, filière et session 2026. Aucun rapport écrit 2026 n'est publié à cette date
# (cellules « rapport » sans lien chez ENS-PSL et banques-ecoles.fr, rapports 2025 seulement
# chez Saclay). Veille du 2026-11-13 (chantier D) : rapports X-ENS PSI et ENS non parus au
# 2026-11-13 — pages ENS-PSL 2026 (MP, MPI, PC, PSI, BCPST) : sujets seulement ; pages
# « session 2026 » de banques-ecoles.fr sans aucun PDF ; Saclay : `1C_PSI/2025/Rapports/`
# seulement. Quand ils paraîtront, les ajouter à `RAPPORTS_2026` et passer ces deux listes par
# `_avec_rapport` (elles n'y passent pas encore, cf. `BANQUES_EXTERNES`).
#
# X-ENS PSI : l'X ne publie aucun écrit PSI (sujets-et-rapports : tableaux MP, MPI, PC
# seulement). Les sujets sont publiés par les ENS ; le bandeau porte « École polytechnique,
# Écoles normales supérieures », d'où le concours X-ENS. L'Informatique B (XSR) de Saclay est
# le sujet commun MP-PC-PSI déjà déclaré (`manifest`) : non repris. Le lien ENS-PSL du sujet
# de Maths PC est cassé (hôte invalide) : rien n'est ajouté pour lui.
X_ENS_PSI_2026 = [
    EpreuveExterne("X-ENS", "PSI", m, 2026, u)
    for m, u in [
        ("Maths PSI", f"{_ENS_PSL}/vpubliee_psi_maths_xusr_26.pdf"),
        ("Modélisation", f"{_ENS_PSL}/vpubliee_psi_modelisation_xusr_26_allege.pdf"),
        ("Physique PSI", f"{_ENS_SACLAY}/2026_PSI_Physique_XSR.pdf"),
        ("Sciences industrielles", f"{_ENS_SACLAY}/2026_PSI_SI_XSR.pdf"),
        # Physique (U) : épreuve de la seule ENS Ulm, même bandeau X-ENS.
        ("Physique U", f"{_ENS_PSL}/vpubliee_psi_physique_u_26.pdf"),
    ]
]

# Épreuves propres aux ENS (MP, MPI, PC) et concours ENS de la voie BCPST (banque BCPST :
# deux sujets hébergés par banques-ecoles.fr, site des banques d'épreuves des ENS, liens vus
# sur la page ENS-PSL BCPST). Français et langues vivantes non repris.
ENS_2026 = [
    EpreuveExterne(
        "ENS",
        f,
        m,
        2026,
        u,
        sujet_provenance=(
            "La notice inter-ENS 2026, page 17, attribue la physique C de six heures "
            "à l’ENS de Paris (Ulm)."
            if (f, m) == ("PC", "Physique C")
            else None
        ),
    )
    for f, m, u in [
        ("MP-MPI", "Maths C", f"{_ENS_PSL}/vpubliee_mp_mpi_maths_c_ulsr_26.pdf"),
        ("MP", "Maths D", f"{_ENS_PSL}/vpubliee_mp_maths_d_u_26.pdf"),
        (
            "MP-MPI",
            "Informatique fondamentale",
            f"{_ENS_PSL}/vpubliee_mp_mpi_info_fond_ulsr_26.pdf",
        ),
        ("PC", "Physique C", f"{_ENS_PSL}/vpubliee_pc_phys_c_u_26.pdf"),
        ("PC", "Chimie B", f"{_ENS_PSL}/vpubliee_pc_chim_b_u_26.pdf"),
        ("BCPST", "Maths", f"{_ENS_PSL}/261241_bcpst_mathematiques_2026.pdf"),
        ("BCPST", "Physique", f"{_BANQUES_ECOLES}/261238_BCPST_PHYSIQUE_2026.pdf"),
        ("BCPST", "Chimie", f"{_ENS_PSL}/261240_bcpst_chimie_2026.pdf"),
        ("BCPST", "Biologie", f"{_ENS_PSL}/261237_bcpst_biologie_2026_compresse.pdf"),
        # « _corr » : énoncé corrigé (version révisée du sujet), pas un corrigé.
        (
            "BCPST",
            "Sciences de la Terre",
            f"{_BANQUES_ECOLES}/261242_BCPST_SCIENCES_DE_LA_TERRE_2026_corr.pdf",
        ),
    ]
]

# Rapports de jury 2026, relevés le 2026-11-10 sur le site de chaque banque (page de garde
# contrôlée : rapport, session 2026, bonne épreuve et bonne filière). Une banque qui publie un
# rapport commun (Mines-Ponts : un seul document de 115 pages, sauf le Français, publié à part ;
# ATS : un seul ; LV de la
# Banque PT et du CCINP : toutes langues) donne la même URL à chaque épreuve couverte.
# Non publiés à cette date : Centrale-Supélec (rapports par filière, 2025 au plus récent),
# CCINP TPC et TSI Physique-chimie / Sciences industrielles, G2E (rapport global), et le
# Génie civil ATS (« Rapport non disponible pour la session 2026 », p. 52 du rapport ATS).
# Veille du 2026-11-13 (chantier D) — toujours **non parus au 2026-11-13** :
# - Centrale-Supélec : concours-centrale-supelec.fr/sujets-rapports, section « Rapports » de
#   chaque onglet (MP, MPI, PC, PSI, TSI) arrêtée à 2025 (`Rapports_Jury_2025_<filière>.pdf`) ;
#   le rapport 2026, par filière, sera commun à toutes les épreuves de la filière ;
# - CCINP TSI Physique-chimie et Sciences industrielles : « Rapport » sans lien sur la page
#   annales-tsi (Maths, Modélisation, Informatique liés, déjà ci-dessous) ;
# - CCINP TPC (5 épreuves) : la page annales-tpc ne publie aucun rapport, quelle que soit la
#   session (le rapport PC ne vaut pas pour la TPC) ;
# - G2E (6 épreuves) : concoursg2e.univ-lorraine.fr/concours-precedents/, dernier rapport =
#   rapport global 2025 (déposé en 2025-11) ; le 2026 sera commun aux six épreuves.
# Attention : le rapport Mines-Ponts dépasse les 100 pages de l'API PDF d'Anthropic ; pour
# un niveau `jury`, en extraire la section de l'épreuve.
RAPPORTS_2026: dict[str, str] = {
    "agro-veto_bcpst_anglais_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-lvo-anglais-cpge-bcpst-2026.pdf"
    ),
    "agro-veto_bcpst_biologie_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-biologie%2C-epreuve-de-synthese-cpge-bcpst-2026.pdf"
    ),
    "agro-veto_bcpst_chimie_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-chimie-cpge-bcpst-2026.pdf"
    ),
    "agro-veto_bcpst_humanites_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-humanites-cpge-bcpst-2026.pdf"
    ),
    "agro-veto_bcpst_maths_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-mcr-cpge-bcpst-2026.pdf"
    ),
    "agro-veto_bcpst_modelisation-mathematique-et-informatique_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-mmi-cpge-bcpst-2026.pdf"
    ),
    "agro-veto_bcpst_physique_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-physique-cpge-bcpst-2026.pdf"
    ),
    "agro-veto_bcpst_svt_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-svt-sur-support-de-documents-cpge-bcpst-2026.pdf"
    ),
    "agro-veto_tb_algorithmique-et-informatique_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-de-jury_ecrit_algo-info_relu_le.pdf"
    ),
    "agro-veto_tb_anglais_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/modele_rapport-de-jury_ecrit_anglais_relu_le.pdf"
    ),
    "agro-veto_tb_biotechnologies_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-epreuve-ecrite-biotechnologies-2026_relu_le.pdf"
    ),
    "agro-veto_tb_composition-francaise_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-de-jury_ecrit_francais_relu_le.pdf"
    ),
    "agro-veto_tb_methodes-de-calcul-et-raisonnement_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-mcr-tb-2026_godey_relu_le.pdf"
    ),
    "agro-veto_tb_physique-chimie_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-de-jury_ecrit_physique-chimie_relu_le.pdf"
    ),
    "agro-veto_tb_svt_2026": (
        "https://concours-agro-veto.fr/sites/default/files/media/2026-09/rapport-de-jury_ecrit_svt_relu_le.pdf"
    ),
    "ats_ats_anglais_2026": (
        "https://www.concoursats.fr/pdfs/ats/annales/2026/Rapport_Jury_ATS_2026.pdf"
    ),
    "ats_ats_francais_2026": (
        "https://www.concoursats.fr/pdfs/ats/annales/2026/Rapport_Jury_ATS_2026.pdf"
    ),
    "ats_ats_maths_2026": (
        "https://www.concoursats.fr/pdfs/ats/annales/2026/Rapport_Jury_ATS_2026.pdf"
    ),
    "ats_ats_physique_2026": (
        "https://www.concoursats.fr/pdfs/ats/annales/2026/Rapport_Jury_ATS_2026.pdf"
    ),
    "ats_ats_sciences-industrielles_2026": (
        "https://www.concoursats.fr/pdfs/ats/annales/2026/Rapport_Jury_ATS_2026.pdf"
    ),
    "banque-pt_pt_francais-a_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_fra_a_ecrit_2026.pdf"
    ),
    "banque-pt_pt_francais-b_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_fra_b_ecrit_2026.pdf"
    ),
    "banque-pt_pt_informatique-et-modelisation_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_info_model_ecrit_2026.pdf"
    ),
    "banque-pt_pt_langue-vivante-a_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_lv_a_ecrit_2026.pdf"
    ),
    "banque-pt_pt_langue-vivante-b_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_lv_b_ecrit_2026.pdf"
    ),
    "banque-pt_pt_maths-a_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_math_a_ecrit_2026.pdf"
    ),
    "banque-pt_pt_maths-b_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_math_b_ecrit_2026.pdf"
    ),
    "banque-pt_pt_maths-c_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_math_c_ecrit_2026.pdf"
    ),
    "banque-pt_pt_physique-a_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_phys_a_ecrit_2026.pdf"
    ),
    "banque-pt_pt_physique-b---chimie_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_phys_b_ecrit_2026.pdf"
    ),
    "banque-pt_pt_physique-b---thermodynamique_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_phys_b_ecrit_2026.pdf"
    ),
    "banque-pt_pt_sciences-industrielles-a_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_si_a_ecrit_2026.pdf"
    ),
    "banque-pt_pt_sciences-industrielles-b_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_si_b_ecrit_2026.pdf"
    ),
    "banque-pt_pt_sciences-industrielles-c_2026": (
        "https://www.banquept.fr/documents/ecrit/rapport/2026/rapport_si_c_ecrit_2026.pdf"
    ),
    "ccinp_mp-mpi-pc-psi-tpc-tsi_anglais_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/Ep%20communes/LV_ECRIT_2026_05.10.pdf"
    ),
    "ccinp_mp-mpi-pc-psi-tpc-tsi_francais-philosophie_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/Ep%20communes/Rapport%20FP%202026.pdf"
    ),
    "ccinp_mp_informatique_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/MP/MP_ECRIT_Informatique%202026_30.09.pdf"
    ),
    "ccinp_mp_maths-1_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/MP/MP_ECRIT_Maths_1_2026_FINAL.pdf"
    ),
    "ccinp_mp_maths-2_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/MP/MP_ECRIT_Maths_2_2026_30.07_FINAL.pdf"
    ),
    "ccinp_mp_physique-chimie_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/MP/MP_ECRIT_PhysiqueChimie_2026_18.09.pdf"
    ),
    "ccinp_mp_physique_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/MP/MP_ECRIT_Physique_2026_FINAL.pdf"
    ),
    "ccinp_mp_sciences-industrielles_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/MP/MP_ECRIT_SI_2026_01.10.pdf"
    ),
    "ccinp_mpi_informatique_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/MPI/MPI_ECRIT_Informatique_2026_FINAL.pdf"
    ),
    "ccinp_mpi_maths-1_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/MPI/MPI_ECRIT_Maths_1_2026_FINAL2.pdf"
    ),
    "ccinp_mpi_maths-2_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/MPI/MPI_ECRIT_Maths_2_2026_30.07_FINAL.pdf"
    ),
    "ccinp_mpi_physique-chimie_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/MPI/MPI_ECRIT_PhysiqueChimie_2026_18.09.pdf"
    ),
    "ccinp_pc_chimie_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/PC/2026_Rapport%20final_ECRIT_CHIMIE_PC.pdf"
    ),
    "ccinp_pc_informatique_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/PC/CCINP_PC_RAPPORT_INFORMATIQUE_2026.pdf"
    ),
    "ccinp_pc_maths_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/PC/CCINP_PC_RAPPORT_MATHEMATIQUES_2026.pdf"
    ),
    "ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/PC/CCINP_PC_RAPPORT_MODELISATION_2026.pdf"
    ),
    "ccinp_pc_physique_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/PC/CCINP_PC_RAPPORT_PHYSIQUE_2026.pdf"
    ),
    "ccinp_psi_informatique_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/PSI/Rapport%20Informatique%20PSI%202026.pdf"
    ),
    "ccinp_psi_maths_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/PSI/Rapport%20Mathematiques%20PSI%202026.pdf"
    ),
    "ccinp_psi_modelisation-et-ingenierie-numerique_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/PSI/Rapport%20Modelisation%20PSI%202026.pdf"
    ),
    "ccinp_psi_physique-chimie_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/PSI/Rapport%20Physique-Chimie%20PSI%202026.pdf"
    ),
    "ccinp_psi_sciences-industrielles_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/PSI/Rapport%20SI%20PSI%202026.pdf"
    ),
    "ccinp_tsi_informatique_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202026%20-%20Informatique%20VF.pdf"
    ),
    "ccinp_tsi_maths_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202026%20-%20Math%C3%A9matiques%20VF.pdf"
    ),
    "ccinp_tsi_modelisation_2026": (
        "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202026%20-%20Mod%C3%A9lisation%20VF.pdf"
    ),
    "e3a-polytech_mp_maths_2026": (
        "https://www.e3a-polytech.fr/wp-content/uploads/2026/07/Rapport_MP_Math_2026.pdf"
    ),
    "e3a-polytech_mp_physique-chimie_2026": (
        "https://www.e3a-polytech.fr/wp-content/uploads/2026/07/rapport_MPI_Physique-Chimie_2026.pdf"
    ),
    "e3a-polytech_mpi_maths_2026": (
        "https://www.e3a-polytech.fr/wp-content/uploads/2026/07/Rapport_MPI_Math_2026.pdf"
    ),
    "e3a-polytech_mpi_physique-chimie_2026": (
        "https://www.e3a-polytech.fr/wp-content/uploads/2026/07/rapport_MPI_Physique-Chimie_2026-1.pdf"
    ),
    "e3a-polytech_pc_maths_2026": (
        "https://www.e3a-polytech.fr/wp-content/uploads/2026/07/Rapport_PC_Math_2026.pdf"
    ),
    "e3a-polytech_pc_physique-chimie_2026": (
        "https://www.e3a-polytech.fr/wp-content/uploads/2026/07/rapport_PC_Physique-Chimie_2026.pdf"
    ),
    "e3a-polytech_psi_maths_2026": (
        "https://www.e3a-polytech.fr/wp-content/uploads/2026/07/Rapport_PSI_Math_2026.pdf"
    ),
    "e3a-polytech_psi_physique-chimie_2026": (
        "https://www.e3a-polytech.fr/wp-content/uploads/2026/07/rapport_PSI_Physique-chimie_2026.pdf"
    ),
    "mines-ponts_mp-mpi-pc-psi_francais_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/07/Rapport-Final-Ecrit-Francais-2026.pdf"
    ),
    "mines-ponts_mp-mpi-pc-psi_langue-vivante_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mp-pc-psi_informatique-commune_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mp_chimie_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mp_informatique_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mp_maths-1_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mp_maths-2_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mp_physique-1_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mp_physique-2_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mp_sciences-industrielles_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mpi_informatique-1_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mpi_informatique-2_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mpi_maths-1_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mpi_maths-2_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mpi_physique-1_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_mpi_physique-2_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_pc_chimie_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_pc_maths-1_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_pc_maths-2_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_pc_physique-1_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_pc_physique-2_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_psi_chimie_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_psi_maths-1_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_psi_maths-2_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_psi_physique-1_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_psi_physique-2_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
    "mines-ponts_psi_sciences-industrielles_2026": (
        "https://concoursminesponts.fr/wp-content/uploads/2026/09/Rapport-Final-Ecrit-2026-VF.pdf"
    ),
}


def _avec_rapport(epreuve: EpreuveExterne) -> EpreuveExterne:
    url = RAPPORTS_2026.get(slug(epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee))
    return replace(epreuve, rapport_url=url) if url and not epreuve.rapport_url else epreuve


def _epreuves_des_fichiers() -> list[EpreuveExterne]:
    """Épreuves des fichiers de données `banques_donnees/<banque>_<annee>.py`.

    Seul point d'agrégation du paquet : chaque module public expose `EPREUVES` ; l'ordre
    (nom de module) ne dépend ni de l'ordre d'ajout des fichiers ni du système de fichiers.
    """
    from . import banques_donnees

    out: list[EpreuveExterne] = []
    for module in sorted(pkgutil.iter_modules(banques_donnees.__path__), key=lambda m: m.name):
        if not module.name.startswith("_"):
            nom = f"{banques_donnees.__name__}.{module.name}"
            out.extend(importlib.import_module(nom).EPREUVES)
    return out


# Toutes les épreuves de banques externes connues (union des sessions/banques). Les copies
# 2026 ont été produites avant la parution des rapports : ce sont des copies IA « programme ».
BANQUES_EXTERNES: list[EpreuveExterne] = [
    *(
        _avec_rapport(epreuve)
        for epreuve in (
            *MINES_2026,
            *CENTRALE_2026,
            *CCINP_2026,
            *E3A_2026,
            *BANQUE_PT_2026,
            *ATS_2026,
            *G2E_2026,
            *AGRO_VETO_2026,
        )
    ),
    *X_ENS_PSI_2026,
    *ENS_2026,
    # Sessions décrites par fichier (annales 2015–2025…), cf. `banques_donnees/`.
    *_epreuves_des_fichiers(),
]


# Une même pièce peut contenir plusieurs sujets, chacun avec sa propre consigne.
# Le couple fiche et URL protège également les attributions après réingestion.
_PROVENANCES_PAR_EPREUVE = {
    (ep.dossier.removeprefix("annales/"), ep.sujet_url): ep.sujet_provenance
    for ep in BANQUES_EXTERNES
    if ep.sujet_url
}
_notes_par_url: dict[str, set[str]] = {}
for _ep in BANQUES_EXTERNES:
    if _ep.sujet_url and _ep.sujet_provenance:
        _notes_par_url.setdefault(_ep.sujet_url, set()).add(_ep.sujet_provenance)

# Les fiches issues d’une filière commune peuvent aussi utiliser sa source partagée.
PROVENANCES_SUJETS = {
    url: next(iter(notes)) for url, notes in _notes_par_url.items() if len(notes) == 1
}


def provenance_sujet(sujet_url: str | None, identifiant: str | None = None) -> str | None:
    """Donner l’attribution du document effectivement ouvert pour cette épreuve."""
    if not sujet_url:
        return None
    return _PROVENANCES_PAR_EPREUVE.get((identifiant, sujet_url), PROVENANCES_SUJETS.get(sujet_url))


# La fiche peut porter la filière commune ou sa déclinaison. Vérifier aussi le
# sujet effectivement affiché protège les anciennes fiches dont l’URL a changé.
_DOCUMENTS_COMPLEMENTAIRES = {
    (identifiant, ep.sujet_url): ep.documents_complementaires
    for ep in BANQUES_EXTERNES
    if ep.documents_complementaires
    for identifiant in slugs_rattaches(ep)
}


def complements_epreuve(
    identifiant: str, sujet_url: str | None
) -> tuple[DocumentComplementaire, ...]:
    return _DOCUMENTS_COMPLEMENTAIRES.get((identifiant, sujet_url), ())


def lien_seulement(concours: str, filiere: str, matiere: str, annee: int) -> bool:
    """Vrai si l'épreuve (comparée en slug) est déclarée « lien seulement » au registre.

    Une épreuve commune (« ECG-ECT ») l'est aussi pour chacune de ses filières.
    """
    cible = slug(concours, filiere, matiere, annee)
    for epreuve in BANQUES_EXTERNES:
        if not epreuve.lien_seulement or epreuve.annee != annee:
            continue
        filieres = (epreuve.filiere, *epreuve.filiere.split("-"))
        if any(slug(epreuve.concours, f, epreuve.matiere, annee) == cible for f in filieres):
            return True
    return False


def format_sujet(concours: str, filiere: str, matiere: str, annee: int) -> str | None:
    """Format explicite du sujet au registre ; None ne présume pas un PDF."""
    cible = slug(concours, filiere, matiere, annee)
    for epreuve in BANQUES_EXTERNES:
        if epreuve.sujet_format is None or epreuve.annee != annee:
            continue
        filieres = (epreuve.filiere, *epreuve.filiere.split("-"))
        if any(slug(epreuve.concours, f, epreuve.matiere, annee) == cible for f in filieres):
            return epreuve.sujet_format
    return None


def telechargements() -> dict[str, str]:
    """{chemin_local: url} de tous les documents externes — fusionné dans manifest.CORPUS."""
    out: dict[str, str] = {}
    for epreuve in BANQUES_EXTERNES:
        out.update(epreuve.telechargements())
    return out


# Épreuves écrites X / X-ENS de la session 2026, dans l'ordre du calendrier des écrits.
# (concours, filière, matière) — le concours reprend la page de garde du sujet : « X-ENS »
# quand les ENS figurent au bandeau, « X » sinon. Les chemins sont résolus par `index`.
EPREUVES_X_2026 = [
    ("X-ENS", "MP", "Maths A"),
    ("X", "MP", "Maths B"),
    ("X-ENS", "MP", "Physique"),
    ("X", "MP", "Physique et SI"),
    ("X-ENS", "MP", "Informatique A"),
    ("X-ENS", "MP-PC-PSI", "Informatique B"),
    ("X-ENS", "MPI", "Physique MPI"),
    ("X-ENS", "MPI", "Informatique C"),
    ("X-ENS", "PC", "Maths PC"),
    ("X", "PC", "Physique A"),
    ("X-ENS", "PC", "Physique B"),
    ("X-ENS", "PC", "Chimie A"),
]


def epreuves_x_historiques(debut: int, fin: int) -> list[EpreuveExterne]:
    """Écrits MP de 2011 à 2025 attestés dans le manifeste historique de l’X."""
    from bellecopie import config
    from bellecopie.corpus.index import chemins_historiques_x
    from bellecopie.corpus.manifest import CORPUS

    # En 2010, les gardes distinguent les compositions propres à l’X des
    # compositions inter-ENS. Les fiches de 2010 ont leurs libellés d’archive.
    series = (
        ("X-ENS", "Physique"),
        ("X-ENS", "Maths A"),
        ("X", "Maths B"),
        ("X-ENS", "Informatique A"),
    )
    epreuves = []
    for concours, matiere in series:
        for annee in range(max(debut, 2011), min(fin, 2025) + 1):
            chemins = chemins_historiques_x(matiere, annee)
            sujet = CORPUS.get(chemins.sujet.relative_to(config.SOURCES_DIR).as_posix())
            if sujet:
                rapport = CORPUS.get(chemins.rapport.relative_to(config.SOURCES_DIR).as_posix())
                epreuves.append(EpreuveExterne(concours, "MP", matiere, annee, sujet, rapport))
    return epreuves


def epreuves_session(annee: int) -> list[tuple[str, str, str]]:
    """(concours, filière, matière) de toutes les épreuves connues d'une session.

    Source unique du lanceur de génération en lot : l'X (nomenclature propre, `index`)
    puis les banques décrites ici. Une épreuve dont le sujet n'est pas sur disque est
    sautée par le lanceur, pas filtrée ici.
    """
    out = list(EPREUVES_X_2026) if annee == 2026 else []
    out.extend((e.concours, e.filiere, e.matiere) for e in epreuves_x_historiques(annee, annee))
    out += [(e.concours, e.filiere, e.matiere) for e in BANQUES_EXTERNES if e.annee == annee]
    return out
