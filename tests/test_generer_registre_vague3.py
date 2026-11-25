"""Fiches de la vague 3 : sujets et corrigés trouvés, lien seulement, douteux écartés."""

import importlib.util
import re
import sys
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "generer_registre_vague3",
    Path(__file__).parents[1] / "scripts" / "generer_registre_vague3.py",
)
gv = importlib.util.module_from_spec(_SPEC)
sys.modules["generer_registre_vague3"] = gv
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
        "concours": "Agrégation",
        "voie_filiere": "Concours externe de l'agrégation",
        "epreuve": (
            "Section arts / Option A arts plastiques / Sujet de l'épreuve de pratique plastique"
        ),
        "session": "2018",
        "url": "https://media.devenirenseignant.gouv.fr/file/arts.pdf",
        "remarque": "manuel : ok",
    }
    base.update(champs)
    return base


def test_sujet_trouve_raccourci_et_douteux_ecarte():
    douteux = _ligne(
        statut="douteux",
        url="https://media.devenirenseignant.gouv.fr/file/audio.mp3",
        epreuve="Section musique / Fichier audio",
    )
    fiches = gv.fiches_depuis([_ligne(), douteux], set(), set())
    assert len(fiches) == 1
    fiche = fiches[0]
    assert fiche.domaine == "agregation"
    assert fiche.concours == "Agrégation"
    assert fiche.filiere == "Externe"
    assert "pratique plastique" in fiche.matiere
    assert "arts" in fiche.matiere
    assert fiche.annee == 2018
    assert fiche.tient()


def test_rapport_unique_se_rattache_et_un_corrige_est_une_fiche():
    sujet = _ligne()
    rapport = _ligne(
        type="rapport_jury",
        epreuve="Section arts / Option A arts plastiques / Rapport du jury",
        url="https://media.devenirenseignant.gouv.fr/file/rapport.pdf",
    )
    autre = _ligne(
        epreuve=(
            "Section arts / Option A arts plastiques / "
            "Sujet de l'épreuve écrite d'histoire de l'art"
        ),
        url="https://media.devenirenseignant.gouv.fr/file/histoire.pdf",
    )
    corrige = _ligne(
        type="corrige_officiel",
        concours="Bac technologique",
        voie_filiere="STI2D",
        epreuve="Enseignement de spécialité (écrit)",
        session="2024",
        url="https://sti.eduscol.education.fr/corrige.pdf",
        remarque=(
            "manuel : pièce complémentaire de la ligne précédente : lien « Corrigé Bac STI2D 2024 »"
        ),
    )
    sujet_sti = _ligne(
        concours="Bac technologique",
        voie_filiere="STI2D",
        epreuve="Enseignement de spécialité (écrit)",
        session="2024",
        url="https://sti.eduscol.education.fr/sujet.pdf",
        remarque="manuel : lien « Sujet Bac STI2D 2024 - Métropole (PDF) »",
    )
    fiches = gv.fiches_depuis([sujet, rapport, autre, sujet_sti, corrige], set(), set())
    par_url = {fiche.url: fiche for fiche in fiches}
    assert par_url[sujet["url"]].rapport_url == rapport["url"]
    assert par_url[autre["url"]].rapport_url == rapport["url"]
    assert par_url[sujet_sti["url"]].matiere.startswith("Bac STI2D 2024")
    corr = par_url[corrige["url"]]
    assert corr.matiere.startswith("Corrigé — ")
    assert "Bac STI2D 2024" in corr.matiere
    assert corr.domaine == "bac_sti"
    assert corr.tient()
    assert not any(fiche.url == rapport["url"] for fiche in fiches)


def test_un_pdf_nomme_corrige_reste_sujet_si_la_colonne_le_dit():
    sujet = _ligne(
        concours="Bac technologique",
        voie_filiere="STI2D",
        epreuve="Enseignement de spécialité (écrit)",
        session="2019",
        url="https://sti.eduscol.education.fr/sujet.pdf",
        remarque="manuel : lien « Sujet STI2D Nouvelle-Calédonie 2019 »",
    )
    homonyme = _ligne(
        concours="Bac technologique",
        voie_filiere="STI2D",
        epreuve="Enseignement de spécialité (écrit)",
        session="2019",
        url=(
            "https://sti.eduscol.education.fr/12012-corrige-sujet-sti2d-nouvelle-caledonie-2019.pdf"
        ),
        remarque=(
            "manuel : pièce complémentaire de la ligne précédente : "
            "lien « 12012-corrige-sujet-sti2d-nouvelle-caledonie-2019.pdf »"
        ),
    )
    fiches = gv.fiches_depuis([sujet, homonyme], set(), set())
    assert [fiche.matiere.startswith("Corrigé") for fiche in fiches] == [False, False]
    assert homonyme["url"] in {fiche.url for fiche in fiches}


def test_vague4_suit_la_colonne_type():
    lignes = gv.lire_rendus(_RENDUS, gv.LOTS_VAGUE_4)
    fiches = gv.fiches_depuis(lignes, set(), set())
    corriges = [fiche for fiche in fiches if fiche.matiere.startswith("Corrigé — ")]
    assert len(corriges) == 7
    piece = next(fiche for fiche in fiches if "14188-21-2accdmame2" in fiche.url)
    assert not piece.matiere.startswith("Corrigé")
    sujet = next(
        fiche for fiche in fiches if fiche.url.endswith("7249-concours-general-sti2d-2015.pdf")
    )
    assert sujet.domaine == "concours_general"
    assert not sujet.matiere.startswith("Corrigé")


def test_rendu_en_lien_seulement_et_lignes_courtes():
    fiche = gv.Fiche(
        "bac_sti",
        "Bac technologique",
        "STI2D",
        "Enseignement de spécialité",
        2024,
        "https://sti.eduscol.education.fr/sujet.pdf",
        "https://sti.eduscol.education.fr/rapport.pdf",
    )
    texte = gv.rendre_module("bac_sti", 2024, [fiche])
    assert "lien_seulement=True" in texte
    assert "sti.eduscol.education.fr" in texte
    assert "https://sti.eduscol.education.fr/rapport.pdf" in texte
    assert all(len(ligne) <= 100 for ligne in texte.splitlines())


def _rendus_vague3() -> list[dict[str, str]]:
    return gv.lire_rendus(_RENDUS)


def test_rendus_reels_tiennent_et_laissent_les_douteux_dehors():
    from bellecopie.corpus.index import slug

    lignes = _rendus_vague3()
    fiches = gv.fiches_depuis(lignes, set(), set())
    assert fiches
    assert all(fiche.tient() for fiche in fiches)
    slugs = [slug(f.concours, f.filiere, f.matiere, f.annee) for f in fiches]
    assert len(slugs) == len(set(slugs))
    assert all(re.fullmatch(r"[a-z0-9_-]+", sg) for sg in slugs)
    urls = [f.url for f in fiches]
    assert len(urls) == len(set(urls))
    douteux = {
        (ligne.get("url") or "").strip()
        for ligne in lignes
        if ligne["statut"] == "douteux" and (ligne.get("url") or "").startswith("https://")
    }
    assert douteux.isdisjoint(urls)
    par_domaine: dict[str, int] = {}
    for fiche in fiches:
        par_domaine[fiche.domaine] = par_domaine.get(fiche.domaine, 0) + 1
    assert par_domaine["agregation"] > 100
    assert par_domaine["caplp"] > 20
    assert par_domaine["bac_sti"] > 100
    corriges = [fiche for fiche in fiches if fiche.matiere.startswith("Corrigé — ")]
    assert len(corriges) == 44
    assert all(fiche.domaine == "bac_sti" for fiche in corriges)
    sujets_nommes = {
        fiche.url
        for fiche in fiches
        if fiche.url.endswith("12012-corrige-sujet-sti2d-nouvelle-caledonie-2019.pdf")
        or fiche.url.endswith("11330-corrige-sujet-bac-sti2d-polynesie-2019.pdf")
    }
    assert len(sujets_nommes) == 2
    assert all(
        not fiche.matiere.startswith("Corrigé") for fiche in fiches if fiche.url in sujets_nommes
    )
    assert any(fiche.rapport_url for fiche in fiches if fiche.domaine == "agregation")


def test_vague5_partage_une_url_en_deux_fiches_et_ecarte_les_douteux():
    from bellecopie.corpus.index import slug

    lignes = gv.lire_rendus(_RENDUS, gv.LOTS_VAGUE_5)
    fiches = gv.fiches_depuis(lignes, set(), set())
    assert all(fiche.tient() for fiche in fiches)
    slugs = [slug(f.concours, f.filiere, f.matiere, f.annee) for f in fiches]
    assert len(slugs) == len(set(slugs))
    douteux = {
        (ligne.get("url") or "").strip()
        for ligne in lignes
        if ligne["statut"] == "douteux" and (ligne.get("url") or "").startswith("https://")
    }
    assert douteux and douteux.isdisjoint(fiche.url for fiche in fiches)
    commun = [
        fiche
        for fiche in fiches
        if fiche.url.endswith(
            "cgm-2022-sujet-commun-cuisine-commercialisation-et-services-en-restaurationpdf-98310.pdf"
        )
    ]
    assert {fiche.matiere.split(" - ", 1)[0] for fiche in commun} == {
        "Commercialisation et services en restauration",
        "Cuisine",
    }
    annee_2026 = [
        fiche for fiche in fiches if fiche.url.endswith("26-cgm-cuicsr-e2-sujet-129367.pdf")
    ]
    assert len(annee_2026) == 2
    assert all(fiche.annee == 2026 for fiche in annee_2026)
    # Déjà au registre (competitions_2026) : les deux spécialités restent deux fiches.
    deja = {commun[0].url, annee_2026[0].url}
    encore = [fiche for fiche in gv.fiches_depuis(lignes, deja, set()) if fiche.url in deja]
    assert len(encore) == 4
    assert not any(fiche.matiere.startswith("Corrigé — ") for fiche in fiches)
    assert {fiche.domaine for fiche in fiches} >= {
        "cgm",
        "gendarmerie",
        "police",
        "securite_civile",
    }


def test_vague6_garde_calameo_l_annee_bts_et_le_type():
    from bellecopie.corpus.index import slug

    lignes = gv.lire_rendus(_RENDUS, gv.LOTS_VAGUE_6)
    fiches = gv.fiches_depuis(lignes, set(), set())
    assert all(fiche.tient() for fiche in fiches)
    slugs = [slug(f.concours, f.filiere, f.matiere, f.annee) for f in fiches]
    assert len(slugs) == len(set(slugs))
    enac = [fiche for fiche in fiches if fiche.domaine == "enac"]
    assert enac
    assert all("calameo.com/read/" in fiche.url for fiche in enac)
    bts = [fiche for fiche in fiches if fiche.domaine == "bts"]
    assert {fiche.annee for fiche in bts} - {2015}
    corrections = [fiche for fiche in bts if "correction" in fiche.url]
    assert corrections
    assert all(not fiche.matiere.startswith("Corrigé") for fiche in corrections)
    assert any("(archive)" in fiche.matiere and fiche.url.endswith(".zip") for fiche in fiches)
    finances = [
        ligne["url"]
        for ligne in lignes
        if ligne["concours"].startswith("DGFiP") and ligne["statut"] == "trouve"
    ]
    assert finances
    assert set(finances).isdisjoint(fiche.url for fiche in fiches)


def test_vague7_date_le_document_et_ecarte_le_douteux():
    from bellecopie.corpus.index import slug

    lignes = gv.lire_rendus(_RENDUS, gv.LOTS_VAGUE_7)
    fiches = gv.fiches_depuis(lignes, set(), set())
    assert all(fiche.tient() for fiche in fiches)
    slugs = [slug(f.concours, f.filiere, f.matiere, f.annee) for f in fiches]
    assert len(slugs) == len(set(slugs))
    douteux = {ligne["url"] for ligne in lignes if ligne["statut"] == "douteux"}
    assert douteux and douteux.isdisjoint(fiche.url for fiche in fiches)
    assert any(fiche.annee == 2025 and "CTL25" in fiche.url for fiche in fiches)
    cpe = next(fiche for fiche in fiches if "307335" in fiche.url)
    assert cpe.annee == 2021 and cpe.domaine == "cpe"
    ensa = next(fiche for fiche in fiches if fiche.domaine == "ensa")
    assert ensa.annee == 2026 and ensa.concours == "ENSA Bourges"
    assert any(
        fiche.matiere.startswith("Corrigé — ") for fiche in fiches if fiche.domaine == "delf"
    )
