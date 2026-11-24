"""Prompt public : dérivé des vrais prompts, agnostique, sans réseau."""

from __future__ import annotations

import re

import pytest

from bellecopie.generation.prompt_public import (
    AVERTISSEMENT,
    Production,
    libelle_modele,
    programmes,
    prompt_public,
)
from bellecopie.prompts import copy as prompts_copy

INTERDITS = re.compile(
    r"belle\s*copie|labellecopie|sujet-corriges|sujets et corrigés\.ai|bellecopie|claude-code|"
    r"Claude Code|manifeste|data/|scripts/|tests/|\.py\b|R2\b|\bfront\b|schematic|skill",
    re.I,
)


def _mines(**kw):
    return prompt_public(
        concours="Mines-Ponts",
        filiere="MP",
        matiere="Maths 2",
        annee=2026,
        sujet_url="/api/catalog/documents/annales/mines-ponts/mp/maths-2/2026/sujet.pdf",
        rapport_url=None,
        **kw,
    )


def test_documents_sujet_rapport_absent_et_programmes_du_millesime():
    docs = _mines()["documents"]
    assert [d["type"] for d in docs] == ["sujet", "rapport", "programme", "programme"]
    assert docs[0]["url"].endswith("/sujet.pdf")
    assert docs[1]["url"] is None and "Pas de rapport" in docs[1]["note"]
    assert [d["libelle"] for d in docs[2:]] == [
        "Programme officiel MPSI — mathématiques (2021)",
        "Programme officiel MP — mathématiques (2021)",
    ]
    assert all(d["url"].startswith("https://") for d in docs[2:])


def test_millesime_2013_avant_la_bascule():
    libelles = [lien.libelle for lien in programmes("MP", "Maths A", 2018)]
    assert libelles == [
        "Programme officiel MPSI — mathématiques (2013)",
        "Programme officiel MP — mathématiques (2013)",
    ]


def test_filiere_ou_matiere_hors_table_sans_lien_invente():
    for filiere, matiere in (("BCPST", "Œnologie"), ("XYZ", "Maths"), ("MP", "Français")):
        liens = programmes(filiere, matiere, 2026)
        assert len(liens) == 1 and liens[0].url is None and liens[0].note


def _verifier_signature_publique(prompt):
    assert "**Rédaction** · GPT-6.2 Astra Ultra standard" in prompt
    assert "**Révision** · GPT-6.2 Sol High ultrafast" in prompt
    assert " · effort non renseigné" in prompt and " · vitesse non renseignée" in prompt
    assert "modèle non renseigné" in prompt
    assert "modèle exact non renseigné (famille GPT-6)" in prompt


@pytest.mark.parametrize("mode", ["brut", "guide"])
def test_prompts_derives_du_moteur_et_de_la_doctrine(mode):
    prompt = _mines()["prompts"][mode]
    # En-tête du moteur, paramétré.
    assert prompt.startswith(
        prompts_copy._ENTETES["concours"].format(
            concours="Mines-Ponts", matiere="Maths 2", filiere="MP"
        )
    )
    # Règles de rédaction reprises du prompt système (pas recopiées).
    assert "Justifie chaque interversion" in prompt
    assert "programmes MPSI, MP joints" in prompt
    # Doctrine : numérotation, outils au programme du bon millésime, avertissement.
    assert AVERTISSEMENT in prompt
    _verifier_signature_publique(prompt)
    assert "numérotation exacte du sujet" in prompt
    # Sans rapport : interdiction d'attribuer quoi que ce soit au jury.
    assert "Aucun rapport du jury n'est joint" in prompt
    assert "<fidelite_au_rapport>" not in prompt


def test_guide_porte_la_structure_et_les_alertes():
    guide = _mines()["prompts"]["guide"]
    assert "# Mines-Ponts MP — Maths 2 2026 · Corrigé guidé" in guide
    for alerte in (
        "[!INDICATION]",
        "[!METHODE]",
        "[!PIEGE]",
        "[!JURY]",
        "#### Solution",
        "## Bilan",
    ):
        assert alerte in guide
    assert "ne contient jamais le résultat" in guide
    brut = _mines()["prompts"]["brut"]
    assert "Zéro bloc d'encadré pédagogique" in brut
    assert "· Corrigé brut" in brut


def test_avec_rapport_reprend_la_fidelite_au_rapport():
    r = prompt_public(
        concours="X-ENS",
        filiere="MP",
        matiere="Maths A",
        annee=2024,
        sujet_url="https://banque/s.pdf",
        rapport_url="https://banque/r.pdf",
    )
    assert "<fidelite_au_rapport>" in r["prompts"]["brut"]
    assert "le rapport du jury de cette épreuve" in r["prompts"]["guide"]


def test_matiere_non_mathematique_garde_les_regles_generales():
    r = prompt_public(
        concours="CCINP",
        filiere="MP",
        matiere="Physique",
        annee=2026,
        sujet_url="https://banque/s.pdf",
        rapport_url=None,
    )
    assert "Justifie chaque interversion" not in r["prompts"]["brut"]
    assert "Cite explicitement toute question antérieure" in r["prompts"]["brut"]
    assert "physique-chimie" in r["documents"][2]["libelle"]


@pytest.mark.parametrize("annee", [2018, 2026])
def test_texte_agnostique(annee):
    production = Production(
        copie_modele="claude-opus-5",
        copie_niveau="programme",
        copie_effort="high",
        corrige_modele="claude-opus-5-5",
        figures=3,
        a_corrige=True,
    )
    r = (
        _mines(production=production)
        if annee == 2026
        else prompt_public(
            concours="X",
            filiere="MP",
            matiere="Maths B",
            annee=annee,
            sujet_url=None,
            rapport_url=None,
        )
    )
    textes = [*r["prompts"].values(), *r["production"], *r["conseils"]]
    textes += [d["libelle"] + d["note"] for d in r["documents"]]
    for texte in textes:
        assert not INTERDITS.search(texte), INTERDITS.search(texte)


def test_production_honnete():
    p = Production(
        copie_modele="claude-opus-4-8",
        copie_niveau="programme",
        copie_effort="high",
        corrige_modele="claude-opus-5-5",
        rapport_reference=True,
        figures=1,
        a_corrige=True,
    )
    lignes = _mines(production=p)["production"]
    assert "Claude Opus 4.8" in lignes[0] and "sans rapport du jury" in lignes[0]
    assert "Claude Opus 5.5" in lignes[1] and "session antérieure" in lignes[1]
    assert "1 schéma a ensuite été dessiné et inséré" in lignes[2]
    inconnu = _mines(production=Production(a_corrige=True))["production"][0]
    assert inconnu == (
        "1. Une première copie IA a été rédigée ; le modèle et les documents fournis "
        "ne sont pas consignés dans nos métadonnées."
    )
    sans = _mines()["production"]
    assert len(sans) == 1 and "Aucun corrigé" in sans[0]


def test_libelle_modele():
    assert libelle_modele("claude-opus-4-8") == "Claude Opus 4.8"
    assert libelle_modele("claude-opus-5") == "Claude Opus 5"
    assert libelle_modele("claude-sonnet-4-6-20260101") == "Claude Sonnet 4.6"
    assert libelle_modele("gpt-5.5") == "gpt-5.5"


def test_rapport_de_la_session_precedente_quand_celui_de_l_annee_manque():
    r = prompt_public(
        concours="X-ENS",
        filiere="MP",
        matiere="Maths A",
        annee=2026,
        sujet_url="https://banque/s.pdf",
        rapport_url=None,
        rapport_anterieur_url="https://banque/r2025.pdf",
    )
    rapport = r["documents"][1]
    assert rapport["type"] == "rapport_anterieur"
    assert rapport["libelle"] == "Rapport du jury 2025 de la même épreuve (PDF)"
    assert "le rapport du jury 2025 de la même épreuve" in r["prompts"]["brut"]
    assert "cite-le « rapport 2025 »" in r["prompts"]["guide"]
    assert "<fidelite_au_rapport>" not in r["prompts"]["brut"]


def test_les_liens_publics_ne_renvoient_pas_le_programme_mp():
    """PSI, PT et TSI pointent leurs URL du manifeste. ECG n'hérite pas des maths MP."""
    from bellecopie.corpus.manifest import CORPUS

    urls_mp = {
        CORPUS["programmes/programme_mpsi_maths_2021.pdf"],
        CORPUS["programmes/programme_mp_maths_2021.pdf"],
        CORPUS["programmes/programme_mpsi_maths.pdf"],
        CORPUS["programmes/programme_mp_maths.pdf"],
    }

    def urls(filiere: str, matiere: str) -> list[str | None]:
        return [lien.url for lien in programmes(filiere, matiere, 2026)]

    assert urls("PSI", "Maths") == [
        CORPUS["programmes/programme_pcsi_maths_2021.pdf"],
        CORPUS["programmes/programme_psi_maths_2021.pdf"],
    ]
    assert urls("PT", "Maths A") == [
        CORPUS["programmes/programme_ptsi_maths_2021.pdf"],
        CORPUS["programmes/programme_pt_maths_2021.pdf"],
    ]
    assert urls("TSI", "Maths") == [
        CORPUS["programmes/programme_tsi1_maths_2021.pdf"],
        CORPUS["programmes/programme_tsi_maths_2021.pdf"],
    ]
    assert urls("ECG", "Maths approfondies") == [
        CORPUS["programmes/programme_ecg1_maths-approfondies_2021.pdf"],
        CORPUS["programmes/programme_ecg2_maths-approfondies_2021.pdf"],
    ]
    for trouves in (
        urls("PSI", "Maths"),
        urls("PT", "Maths A"),
        urls("TSI", "Maths"),
        urls("ECG", "Maths approfondies"),
    ):
        assert urls_mp.isdisjoint(trouves)


def test_matieres_du_registre_2026_sans_erreur():
    """Matières des banques 2026 (SI, modélisation, LV) : jamais de KeyError."""
    for filiere, matiere in (
        ("PSI", "Sciences industrielles"),
        ("PC", "Modélisation de systèmes physiques"),
        ("MP", "Langue vivante"),
        ("ATS", "Mathématiques"),
    ):
        liens = programmes(filiere, matiere, 2026)
        assert liens and all(lien.libelle for lien in liens)
    from bellecopie.corpus.manifest import CORPUS

    assert (
        programmes("ATS", "Mathématiques", 2026)[0].url
        == CORPUS["programmes/programme_ats_maths_2021.pdf"]
    )
    assert programmes("MP", "Anglais", 2026)[0].url is None


# --------------------------------------------------------------------------- rédactionnel


def _ecg(matiere: str, rapport_url: str | None = None):
    return prompt_public(
        concours="HEC",
        filiere="ECG",
        matiere=matiere,
        annee=2025,
        sujet_url="https://banque/s.pdf",
        rapport_url=rapport_url,
    )


@pytest.mark.parametrize("matiere", ["Culture générale", "ESH", "HGGMC", "Synthèse de textes"])
def test_redactionnel_sans_numerotation(matiere):
    r = _ecg(matiere)
    for mode in ("brut", "guide"):
        prompt = r["prompts"][mode]
        assert "numérotation exacte du sujet" not in prompt
        assert "Toutes les questions" not in prompt
        # Aucune règle d'analyse ou d'algèbre : la copie rédigée a ses propres règles.
        assert "matrice nilpotente" not in prompt
        assert "Justifie chaque interversion" not in prompt
        assert "**Formules aérées**" not in prompt
        assert "**Références exactes**" in prompt
        assert AVERTISSEMENT in prompt
        _verifier_signature_publique(prompt)
        assert not INTERDITS.search(prompt), INTERDITS.search(prompt)
    assert "<copie_redigee>" in r["prompts"]["brut"]
    assert "**Problématique** : …" in r["prompts"]["brut"]
    guide = r["prompts"]["guide"]
    assert f"# HEC ECG — {matiere} 2025 · Corrigé guidé" in guide
    for titre in ("## Présentation du sujet", "## Problématique", "## Plan détaillé", "## Bilan"):
        assert titre in guide
    assert "### Partie I — " in guide and "#### Solution" in guide
    assert "[!INDICATION]" in guide and "[!PIEGE]" in guide
    assert r["conseils"][0].startswith("Joignez le PDF du sujet en entier")


def test_dissertation_gabarit_et_documents():
    r = _ecg("Culture générale")
    guide = r["prompts"]["guide"]
    assert "## Analyse du sujet" in guide and "## Références et exemples" in guide
    assert "## Analyse du dossier" not in guide
    assert "**Synthèse**" not in guide
    assert "sans titre ni numérotation apparente" in r["prompts"]["brut"]
    # Culture générale : thème annuel, pas de programme du BO inventé.
    programme = r["documents"][-1]
    assert programme["url"] is None and "thème" in programme["note"]
    # Les documents éventuels du sujet en font partie.
    assert "ces documents font partie du sujet" in r["prompts"]["brut"]


def test_synthese_dossier_documentaire_en_entier():
    r = _ecg("Étude et synthèse de textes")
    sujet = r["documents"][0]
    assert "dossier documentaire fait partie du sujet" in sujet["note"]
    assert "tous les documents compris" in sujet["note"]
    programme = r["documents"][-1]
    assert programme["url"] is None and "dossier documentaire" in programme["note"]
    for mode in ("brut", "guide"):
        prompt = r["prompts"][mode]
        assert "Le dossier fait partie du sujet et entre en entier" in prompt
        assert "lis chaque document en totalité" in prompt
    brut = r["prompts"]["brut"]
    assert "sans avis personnel" in brut and "`*(N mots)*`" in brut
    guide = r["prompts"]["guide"]
    assert "## Analyse du dossier" in guide and "### Document 1 — " in guide
    assert "## Références et exemples" not in guide
    assert "**Références vérifiables" not in guide
    assert "**Exemples précis**" not in guide


def test_resume_de_texte_suit_le_texte():
    """Résumé de texte : gabarit synthèse, mais un seul texte restitué dans son ordre."""
    r = _ecg("Résumé de texte (ICN-ISC)")
    brut = r["prompts"]["brut"]
    assert "Rédige le résumé complet du texte joint" in brut
    assert "dans l'ordre du texte" in brut and "`*(N mots)*`" in brut
    assert "confrontation problématisée" not in brut
    assert "numérotation exacte du sujet" not in brut
    guide = r["prompts"]["guide"]
    assert "les deux ou trois mouvements du texte" in guide
    assert "## Analyse du dossier" in guide
    # La synthèse de textes garde sa consigne de confrontation.
    assert "confrontation problématisée" in _ecg("Synthèse de textes")["prompts"]["brut"]


def test_etude_de_cas_garde_la_numerotation_et_les_annexes():
    r = _ecg("Management")
    brut = r["prompts"]["brut"]
    assert "numérotation exacte du sujet" in brut
    assert "toutes les annexes font partie du sujet et entrent en entier" in brut
    assert "matrice nilpotente" not in brut
    assert "**Références exactes**" in brut
    assert "annexes" in r["documents"][0]["note"]


def test_epreuves_a_questions_inchangees():
    """Français-philosophie et maths ECG ne basculent pas dans la variante rédactionnelle."""
    for matiere in ("Français-philosophie", "Maths approfondies"):
        r = _ecg(matiere)
        assert "numérotation exacte du sujet" in r["prompts"]["brut"]
        assert "<copie_redigee>" not in r["prompts"]["brut"]
        assert r["documents"][0]["note"] == ""


def test_redactionnel_avec_rapport_reprend_la_fidelite():
    r = _ecg("ESH", rapport_url="https://banque/r.pdf")
    assert "<fidelite_au_rapport>" in r["prompts"]["guide"]
    assert "le rapport du jury de cette épreuve" in r["prompts"]["brut"]


def _ecricome():
    from bellecopie.corpus.banques import BANQUES_EXTERNES

    return [e for e in BANQUES_EXTERNES if e.lien_seulement]


@pytest.mark.parametrize("anterieur", [False, True])
def test_ecricome_jamais_de_rapport_a_joindre_sans_avertissement(anterieur):
    """ECRICOME (lien seulement) : le « rapport » du registre est le PDF d'annales, qui contient
    le corrigé officiel. Aucune pièce ni aucun prompt ne propose de le joindre tel quel."""
    epreuves = [e for e in _ecricome() if e.rapport_url]
    assert epreuves
    for e in epreuves:
        r = prompt_public(
            concours=e.concours,
            filiere=e.filiere,
            matiere=e.matiere,
            annee=e.annee,
            sujet_url=e.sujet_url,
            rapport_url=None if anterieur else e.rapport_url,
            rapport_anterieur_url=e.rapport_url if anterieur else None,
        )
        rapports = [d for d in r["documents"] if d["type"].startswith("rapport") and d["url"]]
        assert len(rapports) == 1, e
        assert "corrigé officiel" in rapports[0]["libelle"]
        assert "Ne le joignez pas tel quel" in rapports[0]["note"]
        assert "extrayez-en" in rapports[0]["note"]
        for prompt in r["prompts"].values():
            assert "extraites des annales officielles sans le corrigé officiel" in prompt
            assert "Aucun corrigé officiel n'est joint" in prompt
            assert "le rapport du jury de cette épreuve ;" not in prompt
            assert "le rapport du jury de cette épreuve." not in prompt


def test_rapport_ordinaire_inchange():
    r = prompt_public(
        concours="BCE",
        filiere="ECG",
        matiere="Maths approfondies (ESSEC-HEC)",
        annee=2025,
        sujet_url="https://banque/s.pdf",
        rapport_url="https://banque/r.pdf",
    )
    rapport = r["documents"][1]
    assert rapport["libelle"] == "Rapport du jury de l'épreuve (PDF)" and rapport["note"] == ""
    assert "Aucun corrigé officiel" not in r["prompts"]["brut"]
    assert "le rapport du jury de cette épreuve" in r["prompts"]["brut"]


def test_prompt_attribue_le_releve_de_l_intitule_bl():
    from bellecopie.generation.prompt_public import documents

    pieces = documents(
        filiere="BL",
        matiere="Économie",
        annee=2026,
        sujet_url="https://pe-dm.pages-perso.free.fr/sujets/economie.html",
        rapport_url=None,
    )
    assert "Que peut-on attendre d’une banque centrale ?" in pieces[0].libelle
    assert "Metzger-Debrune" in pieces[0].libelle
    assert "copies" in pieces[0].note


def test_deux_sujets_economiques_du_meme_feuillet():
    for numero, titre in enumerate(
        [
            "Économie — la fin de la croissance",
            "Économie — les instruments de la politique climatique",
        ],
        start=1,
    ):
        resultat = prompt_public(
            concours="ENS-PSL",
            filiere="Sélection internationale Lettres",
            matiere=titre,
            annee=2022,
            sujet_url="https://www.ens.psl.eu/sites/default/files/eco-ecrits-sil2022.pdf",
            rapport_url=None,
        )
        assert f"Sujet individuel {numero}" in resultat["documents"][0]["libelle"]
