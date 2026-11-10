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

from dataclasses import dataclass

from .index import slug

_BCE = "https://www.concours-bce.com/sites/default/files"


@dataclass(frozen=True)
class EpreuveExterne:
    """Une épreuve d'une banque tierce : identité de catalogue + sources officielles."""

    concours: str
    filiere: str
    matiere: str
    annee: int
    #: URL officielle du sujet (téléchargement local + lien-out du site). None → repli banque.
    sujet_url: str | None = None
    #: URL officielle du rapport de jury (PDF ou page). None si non publié.
    rapport_url: str | None = None

    @property
    def dossier(self) -> str:
        """Sous-dossier local, aligné sur le slug de catalogue (ASCII)."""
        return f"annales/{slug(self.concours, self.filiere, self.matiere, self.annee)}"

    def telechargements(self) -> dict[str, str]:
        """{chemin_local: url} des documents **PDF** téléchargeables (pas les pages)."""
        out: dict[str, str] = {}
        if self.sujet_url and self.sujet_url.endswith(".pdf"):
            out[f"{self.dossier}/sujet.pdf"] = self.sujet_url
        if self.rapport_url and self.rapport_url.endswith(".pdf"):
            out[f"{self.dossier}/rapport.pdf"] = self.rapport_url
        return out


def _hec(matiere: str, num: int, rapport: str) -> EpreuveExterne:
    """Épreuve HEC 2025 (banque BCE). Sur concours-bce.com :

    - **sujet** = `2025-04/<num>.pdf` (nom numérique, déposé à la session) ;
    - **rapport** de jury = `<mois>/<num> - <intitulé> 2025.pdf` (déposé après correction :
      sujet + répartition des notes + barème + remarques + conseils).
    """
    return EpreuveExterne(
        "HEC", "ECG", matiere, 2025, f"{_BCE}/2025-04/{num}.pdf", f"{_BCE}/{rapport}"
    )


# HEC (prépa ECG, banque BCE) — écrits 2025. Sujets ET rapports officiels concours-bce.com,
# libres et vérifiés. Numéros d'épreuve BCE stables ; intitulé exact du rapport requis.
HEC_2025 = [
    _hec(
        "Maths approfondies",
        282,
        "2025-09/282%20-%20Math%C3%A9matiques%20appro%20ESSEC.HEC%20Paris%202025.pdf",
    ),
    _hec(
        "Maths 2 approfondies",
        283,
        "2025-10/283%20-%20Math%C3%A9matiques%202%20appro%20ESCP%20BS.HEC%20Paris%202025.pdf",
    ),
    _hec(
        "Maths appliquées",
        288,
        "2025-10/288%20-%20Maths%20appli%20ESSEC%20BS.%20HEC%20Paris%202025.pdf",
    ),
    _hec("Maths 2 appliquées", 287, "2025-10/287%20-%20Maths%202%20appli%20ESSEC%20BS%202025.pdf"),
    _hec(
        "Culture générale",
        254,
        "2025-09/254%20-%20Diss%20Culture%20g%C3%A9n%C3%A9rale%20HEC%20Paris.%20EMLyon%202025.pdf",
    ),
    _hec("ESH", 245, "2025-09/245%20-%20ESH%20HEC-ESSEC%202025.pdf"),
    _hec("HGGMC", 265, "2025-09/265%20-%20%20Hist%20g%C3%A9o%20ESSEC%202025.pdf"),
    _hec(
        "Synthèse de textes",
        304,
        "2025-09/304%20-%20Etude%20et%20synthe%CC%80se%20de%20textes%20ESCP%20BS.HEC%20Paris%202025.pdf",
    ),
    _hec(
        "Management",
        299,
        "2025-09/299%20-%20Management%20et%20sciences%20de%20gestion%20HEC%20Paris%202025.pdf",
    ),
]

_CCMP = "https://concoursminesponts.fr/wp-content/uploads/2026"


def _mines(filiere: str, matiere: str, fichier: str) -> EpreuveExterne:
    """Épreuve écrite scientifique du Concours Commun Mines-Ponts, session 2026.

    `fichier` est le nom relevé sur concoursminesponts.fr/annales/ (dossier compris) :
    aucun motif régulier n'existe — maths, chimie et informatique sont déposées en
    `2026/04/` avec des tirets, la physique en `2026/05/` avec des underscores et
    l'année, et les sciences industrielles seulement en archive `.zip`.
    Rapports de jury 2026 non publiés (parution à l'automne) → `rapport_url=None`.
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

# Toutes les épreuves de banques externes connues (union des sessions/banques).
# Rapports de jury 2026 : aucun n'est publié à ce jour (parution à l'automne) — les copies
# produites sont donc des copies IA « programme », pas des corrigés calés sur le jury.
BANQUES_EXTERNES: list[EpreuveExterne] = [
    *HEC_2025,
    *MINES_2026,
    *CENTRALE_2026,
    *CCINP_2026,
    *E3A_2026,
    *BANQUE_PT_2026,
    *ATS_2026,
    *G2E_2026,
    *AGRO_VETO_2026,
]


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


def epreuves_session(annee: int) -> list[tuple[str, str, str]]:
    """(concours, filière, matière) de toutes les épreuves connues d'une session.

    Source unique du lanceur de génération en lot : l'X (nomenclature propre, `index`)
    puis les banques décrites ici. Une épreuve dont le sujet n'est pas sur disque est
    sautée par le lanceur, pas filtrée ici.
    """
    out = list(EPREUVES_X_2026) if annee == 2026 else []
    out += [(e.concours, e.filiere, e.matiere) for e in BANQUES_EXTERNES if e.annee == annee]
    return out
