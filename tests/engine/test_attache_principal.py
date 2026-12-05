"""Examen professionnel d’attaché principal territorial : une fiche par session vérifiée."""

from bellecopie.corpus import banques
from bellecopie.corpus.disciplines import disciplines

_SUJETS = {
    2017: "https://www.cdg76.fr/wp-content/uploads/2020/10/sujet-examen-professionnel-attache-principal-admissibilite.pdf",
    2019: "https://www.cdg-aura.fr/file/6356/download?token=MXifFdsS",
    2021: "https://www.cdg31.fr/sites/default/files/file/file/ep_attache_ppal_annales_note_2021.pdf",
    2023: "https://www.cdg-aura.fr/file/11355/download?token=H8HJac3_",
    2025: "https://www.cdg-aura.fr/file/13008/download?token=k6sb2AK1",
}
_MIROIRS = {
    2017: {
        "Miroir CDG 31": "https://www.cdg31.fr/sites/default/files/file/file/ep_attache_ppal_annales_note_2017.pdf",
    },
    2019: {},
    2021: {"Miroir CDG 69": "https://www.cdg-aura.fr/file/9357/download?token=5cemK1Pn"},
    2023: {
        "Miroir CDG Martinique": "https://www.cdg-martinique.fr/wp-content/uploads/2025/04/Exam-Pro-Attache-Principal-2023.pdf",
    },
    2025: {
        "Miroir CDG Martinique": "https://www.cdg-martinique.fr/wp-content/uploads/2025/04/Attache-Ppal-2025-Note.pdf",
    },
}
_ARRETE = (
    "rapport",
    "Arrêté du 17 mars 1988 fixant l'épreuve",
    "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000844123/",
)


def _fiches():
    return [e for e in banques.BANQUES_EXTERNES if e.concours == "Attaché principal territorial"]


def _identifiant(annee: int) -> str:
    return f"attache-principal-territorial_administrative_redaction-d-une-note_{annee}"


def test_une_fiche_par_session_verifiee_sans_2015():
    """Sessions tenues : 2015 et les années impaires jusqu'en 2025.

    2016, 2018, 2020, 2022 et 2024 n'ont pas de session (calendrier FNCDG, périodicité
    de deux ans). 2015 a eu lieu, mais le dossier complet n'est plus en ligne.
    """
    annees = sorted(e.annee for e in _fiches())
    assert annees == [2017, 2019, 2021, 2023, 2025]
    assert not {2015, 2016, 2018, 2020, 2022, 2024} & set(annees)
    for e in _fiches():
        assert (e.filiere, e.matiere, e.modalite) == (
            "Administrative",
            "Rédaction d'une note",
            "écrit",
        )
        assert disciplines(e.concours, e.filiere, e.matiere) == ("culture",)
        assert e.rapport_url is None


def test_seul_le_sujet_canonique_est_telecharge():
    tous = banques.telechargements()
    for e in _fiches():
        chemin = f"annales/{_identifiant(e.annee)}/sujet.pdf"
        assert e.telechargements() == {chemin: _SUJETS[e.annee]}
        assert tous[chemin] == _SUJETS[e.annee]


def test_miroirs_et_arrete_en_documents_complementaires():
    telecharges = set(banques.telechargements().values())
    for annee, sujet in _SUJETS.items():
        pieces = banques.complements_epreuve(_identifiant(annee), sujet)
        miroirs = {("sujet", libelle, url) for libelle, url in _MIROIRS[annee].items()}
        assert {(p.onglet, p.libelle, p.url) for p in pieces} == {*miroirs, _ARRETE}
        assert not set(_MIROIRS[annee].values()) & telecharges
