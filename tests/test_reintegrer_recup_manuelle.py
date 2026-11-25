import importlib.util
import sys
from pathlib import Path

import pytest

_SPEC = importlib.util.spec_from_file_location(
    "reintegrer_recup_manuelle",
    Path(__file__).parents[1] / "scripts" / "reintegrer_recup_manuelle.py",
)
rm = importlib.util.module_from_spec(_SPEC)
sys.modules["reintegrer_recup_manuelle"] = rm
_SPEC.loader.exec_module(rm)

COLONNES = [
    "lot",
    "concours",
    "voie_filiere",
    "epreuve",
    "session",
    "zone",
    "type",
    "statut",
    "url",
    "page_consultee",
    "sha256",
    "remarque",
]


def _ligne(**champs: str) -> dict[str, str]:
    base = {c: "" for c in COLONNES}
    base.update(
        lot="A",
        concours="Bac général",
        voie_filiere="Terminale",
        epreuve="Philosophie",
        session="2026",
        zone="toutes zones",
        type="sujet",
        statut="bloque",
        page_consultee=rm.PAGE_EDUCATION,
    )
    base.update(champs)
    return base


def test_remplace_la_ligne_et_insere_la_piece_apres():
    lot = [
        _ligne(epreuve="Français", url="ancien"),
        _ligne(),
        _ligne(epreuve="Mathématiques", statut="trouve", page_consultee="https://exemple.fr"),
    ]
    rendu = _ligne(statut="trouve", url="https://exemple.fr/philo.pdf", remarque="manuel : ok")
    piece = _ligne(
        statut="trouve",
        url="https://exemple.fr/philo-j2.pdf",
        remarque="manuel : pièce supplémentaire, jour 2",
    )
    sortie, remplacees, pieces = rm.reintegrer(lot, [rendu, piece])
    assert (remplacees, pieces) == (1, 1)
    assert [ligne["epreuve"] for ligne in sortie] == [
        "Français",
        "Philosophie",
        "Philosophie",
        "Mathématiques",
    ]
    assert sortie[1]["url"].endswith("philo.pdf")
    assert sortie[2]["url"].endswith("philo-j2.pdf")
    assert sortie[0]["url"] == "ancien"
    assert sortie[3]["statut"] == "trouve"


def test_deux_lignes_identiques_sont_toutes_les_deux_remplacees():
    lot = [_ligne(sha256="a"), _ligne(sha256="b")]
    rendu = _ligne(statut="absent", url="", remarque="manuel : pas sur la page")
    sortie, remplacees, _ = rm.reintegrer(lot, [rendu, dict(rendu)])
    assert remplacees == 2
    assert [ligne["statut"] for ligne in sortie] == ["absent", "absent"]


def test_une_ligne_hors_reprise_reste_en_place():
    autre = _ligne(epreuve="CFG", statut="bloque")
    lot = [_ligne(), autre]
    rendu = _ligne(statut="trouve", url="https://exemple.fr/a.pdf", remarque="manuel : ok")
    sortie, _, _ = rm.reintegrer(lot, [rendu])
    assert sortie[1] == autre


def test_second_passage_reconnu_comme_deja_fait():
    lot = [_ligne()]
    rendu = _ligne(statut="trouve", url="https://exemple.fr/a.pdf", remarque="manuel : ok")
    sortie, _, _ = rm.reintegrer(lot, [rendu])
    assert rm.deja_reintegre(sortie, [rendu], COLONNES)
    assert not rm.deja_reintegre(lot, [rendu], COLONNES)


def test_piece_sans_principale_est_refusee():
    lot = [_ligne()]
    piece = _ligne(remarque="manuel : pièce supplémentaire")
    with pytest.raises(ValueError, match="sans ligne principale"):
        rm.reintegrer(lot, [piece])


def test_piece_complementaire_suit_la_ligne_douteuse():
    lot = [_ligne(statut="douteux", page_consultee="https://www.cng.sante.fr/annales")]
    rendu = _ligne(
        statut="trouve",
        url="https://www.cng.sante.fr/a.zip",
        remarque="manuel : lien « Session 2015 »",
    )
    piece = _ligne(
        statut="trouve",
        url="https://www.cng.sante.fr/b.zip",
        remarque="manuel : pièce complémentaire de la ligne précédente",
    )
    sortie, remplacees, pieces = rm.reintegrer(
        lot, [rendu, piece], remplacable=rm.remplacable_reprise
    )
    assert (remplacees, pieces) == (1, 1)
    assert [ligne["url"] for ligne in sortie] == [
        "https://www.cng.sante.fr/a.zip",
        "https://www.cng.sante.fr/b.zip",
    ]


def test_corrige_insere_apres_son_sujet_malgre_un_type_different():
    lot = [_ligne(statut="douteux", page_consultee="https://sti.eduscol.education.fr/fiche")]
    sujet = _ligne(
        statut="trouve",
        url="https://sti.eduscol.education.fr/sujet.pdf",
        remarque="manuel : lien « sujet »",
    )
    corrige = _ligne(
        type="corrige_officiel",
        statut="trouve",
        url="https://sti.eduscol.education.fr/corrige.pdf",
        remarque="manuel : pièce complémentaire de la ligne précédente : lien « corrigé »",
    )
    sortie, remplacees, pieces = rm.reintegrer(
        lot, [sujet, corrige], remplacable=rm.remplacable_reprise
    )
    assert (remplacees, pieces) == (1, 1)
    assert [ligne["type"] for ligne in sortie] == ["sujet", "corrige_officiel"]
    assert sortie[1]["url"].endswith("corrige.pdf")


def test_guillemet_fermant_retombe_sur_lepreuve_du_lot():
    lot = [_ligne(epreuve='Section \\"titre', statut="douteux", page_consultee="https://x.fr")]
    rendu = _ligne(
        epreuve='Section \\"titre"',
        statut="trouve",
        url="https://exemple.fr/a.pdf",
        remarque="manuel : ok",
    )
    alignees = rm.aligner_guillemet([rendu], lot, rm.remplacable_reprise)
    assert alignees[0]["epreuve"] == lot[0]["epreuve"]
    sortie, remplacees, _ = rm.reintegrer(lot, alignees, remplacable=rm.remplacable_reprise)
    assert remplacees == 1
    assert sortie[0]["epreuve"] == 'Section \\"titre'
    assert sortie[0]["statut"] == "trouve"


def _citer(texte: str) -> str:
    """Cite un champ comme un csv qui double les guillemets."""
    return '"' + texte.replace('"', '""') + '"'


def test_url_unique_reprend_l_identite_du_lot():
    lot = [
        _ligne(
            epreuve='Section \\"titre coupé',
            statut="bloque",
            url="https://media.devenirenseignant.gouv.fr/file/a.pdf",
            page_consultee="https://www.devenirenseignant.gouv.fr/page",
        )
    ]
    rendu = _ligne(
        epreuve='Section \\"titre coupé et différent',
        statut="trouve",
        url="https://media.devenirenseignant.gouv.fr/file/a.pdf",
        sha256="a" * 64,
        remarque="manuel : ok",
    )
    alignees = rm.aligner_url([rendu], lot, rm.remplacable_reprise)
    assert alignees[0]["epreuve"] == lot[0]["epreuve"]
    sortie, remplacees, _ = rm.reintegrer(lot, alignees, remplacable=rm.remplacable_reprise)
    assert remplacees == 1
    assert sortie[0]["statut"] == "trouve"
    assert sortie[0]["epreuve"] == lot[0]["epreuve"]
    assert sortie[0]["sha256"] == "a" * 64


def test_dequoter_un_champ_cite(tmp_path):
    epreuve = 'Section \\"titre'
    remarque = 'manuel : lien « "titre" »'
    assert rm._dequoter_champ(_citer(epreuve)) == epreuve
    assert rm._dequoter_champ(_citer(remarque)) == remarque
    chemin = tmp_path / "lot-27.rendu.tsv"
    chemin.write_text(
        "lot\tepreuve\tremarque\n" + f"F\t{_citer(epreuve)}\t{_citer(remarque)}\n",
        encoding="utf-8",
    )
    _, lignes = rm.lire(chemin, dequoter=True)
    assert lignes[0]["epreuve"] == epreuve
    assert lignes[0]["remarque"] == remarque
    _, brut = rm.lire(chemin)
    assert brut[0]["epreuve"].startswith('"')


def test_complement_n_ecrase_pas_le_bloc_incomplet():
    lot = [
        _ligne(
            session="2021",
            statut="incomplet",
            url="https://eduscol.education.gouv.fr/metropole.pdf",
        ),
        _ligne(session="2024", statut="bloque", url="https://eduscol.education.gouv.fr/autre.pdf"),
    ]
    piece = _ligne(
        session="2021",
        url="https://eduscol.education.gouv.fr/etranger.pdf",
        remarque="manuel : pièce complémentaire sans réécrire le bloc Métropole",
    )
    assert rm.est_complement(piece)
    sortie, nombre = rm.inserer_pieces_apres(lot, [piece])
    assert nombre == 1
    assert sortie[0]["statut"] == "incomplet"
    assert sortie[1]["url"].endswith("etranger.pdf")
    assert sortie[2]["session"] == "2024"


def test_pieces_seules_suivent_le_groupe_deja_ecrit():
    lot = [
        _ligne(session="2024", url="https://eduscol.education.gouv.fr/ancien.pdf"),
        _ligne(session="2025", url="https://eduscol.education.gouv.fr/sujet.pdf", statut="trouve"),
        _ligne(session="2026", url="https://eduscol.education.gouv.fr/suivant.pdf"),
    ]
    piece = _ligne(
        session="2025",
        url="https://eduscol.education.gouv.fr/archive.zip",
        remarque="manuel : pièce complémentaire de la ligne déjà traitée",
    )
    sortie, nombre = rm.inserer_pieces_apres(lot, [piece])
    assert nombre == 1
    assert [ligne["url"].rsplit("/", 1)[-1] for ligne in sortie] == [
        "ancien.pdf",
        "sujet.pdf",
        "archive.zip",
        "suivant.pdf",
    ]


def test_ecrire_brut_preserve_les_barres_obliques(tmp_path):
    colonnes = list(rm.COLONNES_ID) + ["statut", "remarque"]
    ligne = _ligne(remarque=r"manuel : libellé \"sujet\"")
    chemin = tmp_path / "lot-H.tsv"
    rm.ecrire_brut(chemin, colonnes, [ligne])
    _, relu = rm.lire(chemin)
    assert relu[0]["remarque"] == ligne["remarque"]
    assert '\\"' in chemin.read_text(encoding="utf-8")
