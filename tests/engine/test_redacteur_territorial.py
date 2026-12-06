from collections import Counter

from bellecopie.corpus import banques
from bellecopie.corpus.banques_donnees._redacteur_territorial import DOMAINES, RAPPORTS
from bellecopie.corpus.disciplines import disciplines
from bellecopie.corpus.index import slug

_ANNALES = "https://www.cdg-aura.fr/sites/default/files/Annales/"
_FINANCES_2025 = "https://www.cdg-aura.fr/file/13278/download?token=1cd-mpjs"


def _fiches():
    return [e for e in banques.BANQUES_EXTERNES if e.concours == "Rédacteur territorial"]


def test_neuf_epreuves_ecrites_par_session():
    """Externe : note et quatre séries de questions ; interne et 3e concours : quatre notes."""
    assert Counter(e.annee for e in _fiches()) == {2019: 9, 2021: 9, 2023: 9, 2025: 9}
    attendues = {
        ("Externe", "Note"),
        *(("Externe", f"Questions - {d}") for d in DOMAINES.values()),
        *(("Interne et 3e concours", f"Note - {d}") for d in DOMAINES.values()),
    }
    for annee in RAPPORTS:
        assert {(e.filiere, e.matiere) for e in _fiches() if e.annee == annee} == attendues


def test_slugs_uniques_et_disciplines_connues():
    slugs = [slug(e.concours, e.filiere, e.matiere, e.annee) for e in _fiches()]
    assert len(slugs) == len(set(slugs)) == 36
    assert "redacteur-territorial_externe_note_2025" in slugs
    assert "redacteur-territorial_interne-et-3e-concours_note---droit-civil_2019" in slugs
    for e in _fiches():
        assert disciplines(e.concours, e.filiere, e.matiere), e


def test_sujets_du_cdg_du_rhone_et_rapport_de_la_session():
    for e in _fiches():
        assert e.rapport_url == RAPPORTS[e.annee]
        if (e.annee, e.matiere) == (2025, f"Questions - {DOMAINES['finances']}"):
            assert e.sujet_url == _FINANCES_2025
            continue
        assert e.sujet_url.startswith(_ANNALES) and e.sujet_url.endswith(".pdf")
        assert e.modalite == "écrit"
    sujets = [e.sujet_url for e in _fiches()]
    assert len(sujets) == len(set(sujets))
