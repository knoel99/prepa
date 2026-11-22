"""Fiches de la vague 2 : sujets trouvés seulement, libellés tenables, lien seulement."""

import csv
import importlib.util
import re
import sys
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "generer_registre_vague2",
    Path(__file__).parents[1] / "scripts" / "generer_registre_vague2.py",
)
gv = importlib.util.module_from_spec(_SPEC)
sys.modules["generer_registre_vague2"] = gv
_SPEC.loader.exec_module(gv)

_RENDUS = (
    Path(__file__).parents[1]
    / "docs"
    / "couverture-nationale"
    / "collecte-masse"
    / "recup-manuelle"
)


def _ligne(**champs: str) -> dict[str, str]:
    base = {
        "type": "sujet",
        "statut": "trouve",
        "concours": ("ITRF BAP J - Technicien - J4D43 - Gestionnaire en ressources humaines"),
        "voie_filiere": "externe (selon libellé)",
        "epreuve": "Epreuve d'admissibilité - 2024_TCH_J4D43_ext_admissibilite_univ Rouen",
        "session": "2024",
        "url": "https://concours.univ-lyon1.fr/medias/j4d43-pdf",
        "remarque": "manuel : lien « 2024_TCH_J4D43_ext_admissibilite_univ Rouen »",
        "preuve": "",
    }
    base.update(champs)
    return base


def test_sujet_trouve_itrf_raccourci_et_douteux_ecarte():
    douteux = _ligne(
        statut="douteux",
        url="https://concours.univ-lyon1.fr/medias/j4e44-pdf",
        remarque="manuel : code J4D43 absent, le fichier porte J4E44",
    )
    rapport = _ligne(type="rapport_jury", url="https://concours.univ-lyon1.fr/medias/rapport-pdf")
    fiches = gv.fiches_depuis([_ligne(), douteux, rapport], set(), set())
    assert len(fiches) == 1
    fiche = fiches[0]
    assert fiche.domaine == "itrf"
    assert fiche.concours == "ITRF"
    assert fiche.filiere == "BAP J — Technicien"
    assert fiche.matiere == "J4D43 — admissibilité — Gestionnaire en ressources humaines"
    assert fiche.annee == 2024
    assert fiche.tient()


def test_plusieurs_fichiers_du_meme_code_sont_distincts():
    lignes = [
        _ligne(
            url="https://concours.univ-lyon1.fr/medias/rouen-pdf",
            epreuve="Epreuve d'admissibilité - 2024_TCH_J4D43_ext_admissibilite_univ Rouen",
            remarque="manuel : lien « 2024_TCH_J4D43_ext_admissibilite_univ Rouen »",
        ),
        _ligne(
            url="https://concours.univ-lyon1.fr/medias/rennes-pdf",
            epreuve=(
                "Epreuve d'admissibilité - 2024_TCH_J4D43_ext_admissibilite_annexes_univ Rennes"
            ),
            remarque="manuel : lien « 2024_TCH_J4D43_ext_admissibilite_annexes_univ Rennes »",
        ),
    ]
    fiches = gv.fiches_depuis(lignes, set(), set())
    assert {f.matiere for f in fiches} == {
        "J4D43 — admissibilité — univ Rouen — Gestionnaire en ressources humaines",
        "J4D43 — admissibilité — annexes univ Rennes — Gestionnaire en ressources humaines",
    }
    assert len({gv.slug(f.concours, f.filiere, f.matiere, f.annee) for f in fiches}) == 2


def test_meme_libelle_de_lien_distingue_par_le_fichier():
    lignes = [
        _ligne(
            url="https://concours.univ-lyon1.fr/medias/c3b41_1652192687750-pdf",
            concours=(
                "ITRF BAP C - Assistant ingénieur - C3B41 - "
                "Assistant-e ingénieur-e en instrumentation"
            ),
            epreuve="Epreuve d'admissibilité - 2016_ASI_C3B41_ext_admissibilité_INP Toulouse",
            session="2016",
            remarque="manuel : lien « 2016_ASI_C3B41_ext_admissibilité_INP Toulouse »",
        ),
        _ligne(
            url="https://concours.univ-lyon1.fr/medias/c3b41-annexe_1652192855603-pdf",
            concours=(
                "ITRF BAP C - Assistant ingénieur - C3B41 - "
                "Assistant-e ingénieur-e en instrumentation"
            ),
            epreuve="Epreuve d'admissibilité - 2016_ASI_C3B41_ext_admissibilité_INP Toulouse",
            session="2016",
            remarque="manuel : lien « 2016_ASI_C3B41_ext_admissibilité_INP Toulouse »",
        ),
    ]
    fiches = gv.fiches_depuis(lignes, set(), set())
    matieres = {f.matiere for f in fiches}
    assert len(matieres) == 2
    assert any("annexe" in matiere for matiere in matieres)
    assert all(fiche.tient() for fiche in fiches)


def test_ens_lyon_raccourci_et_evc_distingue():
    ens = _ligne(
        concours="ENS de Lyon — concours Lettres et sciences humaines (séries LA/LV/SH et SES)",
        voie_filiere="Séries LA/LV/SH (A/L)",
        epreuve="Grec (oral) — grec-2017.pdf",
        session="2017",
        url="https://www.ens-lyon.fr/grec-2017.pdf",
        remarque="manuel : ok",
    )
    evc = [
        _ligne(
            concours="EVC praticiens diplômés hors UE",
            voie_filiere="Multispécialités",
            epreuve="Fondamentales + pratiques",
            session="2021",
            url="https://www.cng.sante.fr/fondamentales.zip",
            remarque="manuel : lien « sujets fondamentales »",
        ),
        _ligne(
            concours="EVC praticiens diplômés hors UE",
            voie_filiere="Multispécialités",
            epreuve="Fondamentales + pratiques",
            session="2021",
            url="https://www.cng.sante.fr/pratiques.zip",
            remarque="manuel : pièce complémentaire : lien « sujets pratiques »",
        ),
    ]
    fiches = gv.fiches_depuis([ens, *evc], set(), set())
    par_url = {f.url: f for f in fiches}
    assert par_url[ens["url"]].concours == "ENS de Lyon"
    assert par_url[ens["url"]].matiere == "Grec (oral)"
    assert par_url[ens["url"]].filiere == "Séries LA/LV/SH (A/L)"
    assert {f.matiere for f in fiches if f.domaine == "evc"} == {
        "Fondamentales + pratiques — sujets fondamentales",
        "Fondamentales + pratiques — sujets pratiques",
    }


def test_annales_enm_ne_sont_pas_classees_synthese():
    from bellecopie.redaction import genre_epreuve

    fiches = gv.fiches_depuis(
        [
            _ligne(
                concours="ENM - concours professionnel / complementaire (magistrats)",
                voie_filiere="concours professionnel/complementaire",
                epreuve="Annales (note de synthese et epreuves ecrites)",
                session="2018",
                url="https://www.enm.justice.fr/api/getFile/sujets-2018.zip",
                remarque="manuel : ok",
            )
        ],
        set(),
        set(),
    )
    assert fiches[0].matiere == "Annales écrites"
    assert genre_epreuve(fiches[0].matiere) is None


def test_url_deja_au_registre_ignoree_et_rendu_en_lien_seulement():
    url = "https://www.banquept.fr/documents/2020/si_b_2020_pt.zip"
    fiche = gv.fiches_depuis(
        [
            _ligne(
                concours="Banque PT",
                voie_filiere="PT",
                epreuve="Sciences industrielles B",
                session="2020",
                url=url,
                remarque="manuel : ok",
            )
        ],
        {url},
        set(),
    )
    assert fiche == []
    rendue = gv.Fiche("banque_pt", "Banque PT", "PT", "Sciences industrielles B", 2020, url)
    texte = gv.rendre_module("banque_pt", 2020, [rendue])
    assert "lien_seulement=True" in texte
    assert "www.banquept.fr" in texte
    assert all(len(ligne) <= 100 for ligne in texte.splitlines())


def _rendus_vague2() -> list[dict[str, str]]:
    lignes: list[dict[str, str]] = []
    for numero in gv.LOTS_VAGUE_2:
        with (_RENDUS / f"lot-{numero}.rendu.tsv").open(encoding="utf-8", newline="") as fichier:
            lignes.extend(csv.DictReader(fichier, delimiter="\t", quoting=csv.QUOTE_NONE))
    return lignes


def test_rendus_reels_tiennent_et_laissent_les_douteux_dehors():
    from bellecopie.corpus.index import slug

    lignes = _rendus_vague2()
    fiches = gv.fiches_depuis(lignes, set(), set())
    assert fiches
    assert all(fiche.tient() for fiche in fiches)
    slugs = [slug(f.concours, f.filiere, f.matiere, f.annee) for f in fiches]
    assert len(slugs) == len(set(slugs))
    assert all(re.fullmatch(r"[a-z0-9_-]+", sg) for sg in slugs)
    urls = [f.url for f in fiches]
    assert len(urls) == len(set(urls))
    assert not any("J4E44" in f.matiere for f in fiches)
    par_domaine: dict[str, int] = {}
    for fiche in fiches:
        par_domaine[fiche.domaine] = par_domaine.get(fiche.domaine, 0) + 1
    assert par_domaine["itrf"] > 0
    assert par_domaine["ens_lyon"] > 0
    assert par_domaine["evc"] > 0
    # Les 57 écarts de code ITRF sont douteux : aucun de leurs URL ne devient une fiche.
    douteux = {
        (ligne.get("url") or "").strip()
        for ligne in lignes
        if ligne["statut"] == "douteux" and ligne["url"].startswith("https://")
    }
    assert douteux.isdisjoint(urls)
