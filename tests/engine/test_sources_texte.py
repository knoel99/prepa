"""Sources QC du Réseau ScPo : extraction fidèle, provenance et parcours texte hors ligne."""

from __future__ import annotations

import hashlib
import json
from dataclasses import replace
from datetime import datetime, timezone

import pytest

from bellecopie import config
from bellecopie.benchmark.levels import LEVELS, composer
from bellecopie.corpus import banques, download
from bellecopie.corpus.index import chemins_epreuve
from bellecopie.corpus.manifest import CORPUS
from bellecopie.corpus.sources_texte import (
    enregistrer_source_html,
    extraire_questions_contemporaines,
    source_html_presente,
)
from bellecopie.generation.prompt_public import prompt_public

# Fragments des pages officielles (les épreuves voisines ne sont pas un sujet QC).
_SECTIONS = {
    2024: """<p><strong>- Epreuve de Questions contemporaines (9h à 12h)</strong></p>
<p>Sujet 1&nbsp;: Le corps est-il objet de pouvoir&nbsp;?<br class='autobr' />
OU<br class='autobr' />
Sujet 2&nbsp;: L’Homme est-il ce qu’il mange&nbsp;?</p>
<p><strong>Epreuves d’Histoire et de Langues vivantes (14h à 17h)</strong></p>""",
    2025: """<p><span class="spip-puce ltr"><b>–</b></span>&nbsp;<strong>\
Epreuve de Questions contemporaines (9h à 12h) </strong></p>
<p>Sujet 1&nbsp;: La solidarité, vecteur de citoyenneté.<br class='autobr' />
OU<br class='autobr' />
Sujet 2&nbsp;: Le <a href="" class="spip_url"></a>corps, une affaire d&#8217;Etat&nbsp;?</p>
<hr class="spip" />
<p><strong>Epreuves d&#8217;Histoire et de Langues vivantes (14h à 17h) </strong></p>""",
    2026: """<p><strong>Épreuve de Questions contemporaines (9h à 12h) </strong></p>
<p>Sujet 1&nbsp;:  Les politiques publiques de solidarité sont-elles adaptées \
aux enjeux contemporains&nbsp;?<br class='autobr' />
OU<br class='autobr' />
Sujet 2&nbsp;: La défense du Vivant doit-elle tenir compte d’enjeux sociaux&nbsp;?</p>
<p><strong>Épreuves d&#8217;Histoire et de Langues vivantes (14h à 17h) </strong></p>""",
}
_ATTENDUS = {
    2024: (
        "- Epreuve de Questions contemporaines (9h à 12h)\n"
        "Sujet 1 : Le corps est-il objet de pouvoir ?\nOU\n"
        "Sujet 2 : L’Homme est-il ce qu’il mange ?\n"
    ),
    2025: (
        "– Epreuve de Questions contemporaines (9h à 12h)\n"
        "Sujet 1 : La solidarité, vecteur de citoyenneté.\nOU\n"
        "Sujet 2 : Le corps, une affaire d’Etat ?\n"
    ),
    2026: (
        "Épreuve de Questions contemporaines (9h à 12h)\n"
        "Sujet 1 : Les politiques publiques de solidarité sont-elles adaptées aux enjeux "
        "contemporains ?\nOU\n"
        "Sujet 2 : La défense du Vivant doit-elle tenir compte d’enjeux sociaux ?\n"
    ),
}


def _html(annee: int = 2026) -> bytes:
    return (
        '<nav>Sujet 1 : lien du menu</nav><div class="content">'
        + _SECTIONS[annee]
        + '<p><a href="histoire.pdf">Histoire</a></p></div><footer>À propos</footer>'
    ).encode()


def _epreuve(annee: int = 2026):
    return next(
        e
        for e in banques.BANQUES_EXTERNES
        if (e.concours, e.matiere, e.annee) == ("IEP", "Questions contemporaines", annee)
    )


@pytest.mark.parametrize("annee", [2024, 2025, 2026])
def test_texte_exact_deux_options_et_horaire_sans_epreuve_voisine(annee):
    assert (
        extraire_questions_contemporaines(_html(annee), _epreuve(annee).sujet_url)
        == _ATTENDUS[annee]
    )


def test_consignes_intermediaires_et_texte_inline_conserves():
    # Consigne fictive pour tester la conservation d'un paragraphe supplémentaire.
    html = _html().replace(
        b"<p>Sujet 1", b"<p>Consigne : <em>lire</em> les deux propositions.</p><p>Sujet 1"
    )
    texte = extraire_questions_contemporaines(html, _epreuve().sujet_url)
    assert "Consigne : lire les deux propositions.\nSujet 1 :" in texte


@pytest.mark.parametrize(
    ("ancien", "nouveau"),
    [
        (b'class="content"', b'class="nouveau-contenu"'),
        (b"OU<br", b"ET<br"),
        (b"Sujet 2", b"Sujet 3"),
        (b"Sujet 1", b"Sujet 2"),
        (b"Histoire et de Langues vivantes", b"autres epreuves"),
        (b"</div><footer>", b"<footer>"),
        (b"</div><footer>", b'</div><div class="content"></div><footer>'),
    ],
)
def test_structure_changee_refusee(ancien, nouveau):
    with pytest.raises(ValueError, match="source ScPo"):
        extraire_questions_contemporaines(_html().replace(ancien, nouveau), _epreuve().sujet_url)


@pytest.mark.parametrize(
    "url",
    [
        "https://reseau-scpo.fr/annales-2027",
        "https://autre.fr/annales-2026",
        "https://reseau-scpo.fr/annales-2026?autre=1",
    ],
)
def test_autre_source_non_auditee_refusee(url):
    with pytest.raises(ValueError, match="sans extracteur audité"):
        extraire_questions_contemporaines(_html(), url)


def test_original_provenance_empreintes_et_date_collecte(tmp_path):
    dest = tmp_path / "sujet.txt"
    date = datetime(2026, 11, 17, 18, 12, 23, tzinfo=timezone.utc)
    url = _epreuve().sujet_url
    enregistrer_source_html(_html(), url, dest, date_collecte=date)
    recu = json.loads((tmp_path / "sujet.provenance.json").read_text())
    assert source_html_presente(dest)
    assert dest.read_text() == _ATTENDUS[2026]
    assert (tmp_path / "sujet.html").read_bytes() == _html()
    assert recu["url"] == url
    assert recu["date_collecte_utc"] == date.isoformat()
    assert recu["format_source"] == "html"
    assert recu["sha256_html"] == hashlib.sha256(_html()).hexdigest()
    assert recu["sha256_texte"] == hashlib.sha256(dest.read_bytes()).hexdigest()
    assert not list(tmp_path.glob("*.pdf"))
    (tmp_path / "sujet.provenance.json").unlink()
    assert not source_html_presente(dest)


def test_pas_de_faux_pdf_ni_artefact_en_cas_de_rejet(tmp_path):
    with pytest.raises(ValueError, match="jamais vers .pdf"):
        enregistrer_source_html(_html(), _epreuve().sujet_url, tmp_path / "sujet.pdf")
    with pytest.raises(ValueError):
        enregistrer_source_html(
            b"<html>Erreur serveur</html>", _epreuve().sujet_url, tmp_path / "sujet.txt"
        )
    assert not list(tmp_path.iterdir())


def test_registre_html_explicite_et_parcours_pdf_lien_seulement_inchanges():
    html = [e for e in banques.BANQUES_EXTERNES if e.sujet_format == "html"]
    assert {(e.concours, e.matiere, e.annee) for e in html} == {
        ("IEP", "Questions contemporaines", 2024),
        ("IEP", "Questions contemporaines", 2025),
        ("IEP", "Questions contemporaines", 2026),
    }
    for e in html:
        assert CORPUS[f"{e.dossier}/sujet.txt"] == e.sujet_url
        assert f"{e.dossier}/sujet.pdf" not in CORPUS
        assert replace(e, lien_seulement=True).telechargements() == {}
        assert replace(e, sujet_format=None).telechargements().get(f"{e.dossier}/sujet.txt") is None
    e = next(e for e in banques.BANQUES_EXTERNES if e.concours == "IEP" and e.matiere == "Histoire")
    assert e.telechargements()[f"{e.dossier}/sujet.pdf"] == e.sujet_url


def test_resolution_stricte_du_slug_et_composition_document_texte(monkeypatch, tmp_path):
    monkeypatch.setattr(config, "ANNALES_DIR", tmp_path)
    monkeypatch.setattr("bellecopie.corpus.programme_pour_annee", lambda *a: [])
    for annee in (2024, 2025, 2026):
        ep = _epreuve(annee)
        chemins = chemins_epreuve(ep.matiere, annee, ep.concours, ep.filiere)
        assert chemins.sujet == tmp_path / ep.dossier.removeprefix("annales/") / "sujet.txt"
        enregistrer_source_html(_html(annee), ep.sujet_url, chemins.sujet)
        for niveau in LEVELS:
            plan = composer(niveau, ep.concours, ep.filiere, ep.matiere, annee)
            docs = plan.documents if plan.documents is not None else plan.epreuve.documents()
            sujet = next(d for d in docs if d.label == "sujet")
            assert sujet.path == chemins.sujet
            assert sujet.path.read_text() == _ATTENDUS[annee]
    # Un .txt isolé dans une autre épreuve ne change jamais sa résolution en PDF.
    autre = chemins_epreuve("Histoire", 2026, "IEP", "1A")
    autre.sujet.parent.mkdir(parents=True)
    autre.sujet.with_suffix(".txt").write_text("Un document étranger au registre HTML")
    assert chemins_epreuve("Histoire", 2026, "IEP", "1A").sujet.suffix == ".pdf"


def test_cli_extraction_et_idempotence_du_triplet(monkeypatch, tmp_path):
    monkeypatch.setattr(config, "SOURCES_DIR", tmp_path)
    appels = []

    def lire(url):
        appels.append(url)
        return _html()

    monkeypatch.setattr(download, "_lire", lire)
    ep = _epreuve()
    args = ["--only", ep.dossier]
    assert download.main([*args, "--dry-run"]) == 0
    assert not appels
    assert download.main(args) == 0
    dest = tmp_path / ep.dossier / "sujet.txt"
    assert source_html_presente(dest)
    assert download.main(args) == 0
    assert appels == [ep.sujet_url]
    dest.with_suffix(".provenance.json").unlink()
    assert download.main(args) == 0
    assert len(appels) == 2
    assert not list(tmp_path.rglob("*.pdf"))


@pytest.mark.parametrize("annee", [2024, 2025, 2026])
def test_prompt_public_html_et_lien_officiel_sans_faux_pdf(annee):
    ep = _epreuve(annee)
    resultat = prompt_public(
        concours=ep.concours,
        filiere=ep.filiere,
        matiere=ep.matiere,
        annee=ep.annee,
        sujet_url=ep.sujet_url,
        rapport_url=ep.rapport_url,
    )
    sujet = resultat["documents"][0]
    assert sujet["url"] == ep.sujet_url
    assert sujet["libelle"] == "Sujet officiel (page HTML)"
    assert "fichier texte" in sujet["note"] and "OU" in sujet["note"]
    for prompt in resultat["prompts"].values():
        assert "Le texte officiel du sujet fait foi" in prompt
        assert "PDF du sujet" not in prompt
    assert "PDF" not in resultat["conseils"][0]
