"""Lot d'annales : sources du registre, PDF intègres, seules clés prévues, zéro réseau."""

from __future__ import annotations

import hashlib
import importlib.util
import io
import json
import os
import subprocess
import sys
from dataclasses import replace
from pathlib import Path
from urllib.request import Request

import pytest

from bellecopie.corpus.banques import EpreuveExterne
from bellecopie.corpus.index import slug

RACINE = Path(__file__).resolve().parents[2]
SCRIPT = RACINE / "scripts/preparer_lot_annales.py"
spec = importlib.util.spec_from_file_location("preparer_lot_annales", SCRIPT)
publication = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publication)


def pdf(pages=2):
    pymupdf = pytest.importorskip("pymupdf")
    with pymupdf.open() as document:
        for numero in range(pages):
            document.new_page().insert_text((50, 50), f"Page {numero + 1}")
        return document.tobytes()


@pytest.fixture(autouse=True)
def sans_reseau(monkeypatch):
    def interdit(*_args, **_kwargs):
        pytest.fail("Aucun réseau n'est autorisé dans les tests")

    monkeypatch.setattr(publication, "build_opener", interdit)


@pytest.fixture
def lot(monkeypatch, tmp_path):
    epreuve = EpreuveExterne(
        "IEP",
        "1A",
        "Questions contemporaines",
        2019,
        "https://reseau-scpo.fr/IMG/pdf/sujet.pdf",
        "https://reseau-scpo.fr/IMG/pdf/rapport.pdf",
    )
    monkeypatch.setattr(publication, "BANQUES_EXTERNES", [epreuve])
    contenu = pdf()
    objet = {
        "slug": slug(epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee),
        "role": "sujet",
        "url": epreuve.sujet_url,
        "sha256": hashlib.sha256(contenu).hexdigest(),
        "pages": 2,
    }
    manifest = tmp_path / "annales.json"

    def ecrire(objets=None):
        manifest.write_text(json.dumps([objet] if objets is None else objets))
        return manifest

    ecrire()
    appels = []

    def telecharger(url, cible):
        appels.append(url)
        cible.write_bytes(contenu)

    monkeypatch.setattr(publication, "telecharger", telecharger)
    return epreuve, objet, ecrire, contenu, appels


def test_lot_seulement_pdf_du_manifest_et_cles_api(lot, tmp_path):
    from catalog.cles import cle_pdf_fiche

    epreuve, objet, ecrire, contenu, appels = lot
    rapport = objet | {"role": "rapport", "url": epreuve.rapport_url}
    manifest = ecrire([objet, rapport])
    destination = tmp_path / "publication/annales"
    publication.preparer(manifest, destination)
    entrees = publication.lire_manifest(manifest)
    assert len(appels) == 2
    assert {e.cle for e in entrees} == {
        "annales/iep/1a/questions-contemporaines/2019/sujet.pdf",
        "annales/iep/1a/questions-contemporaines/2019/rapport.pdf",
    }
    assert {p.relative_to(destination) for p in destination.rglob("*") if p.is_file()} == {
        e.relatif for e in entrees
    }
    for entree in entrees:
        assert (destination / entree.relatif).read_bytes() == contenu
        assert entree.cle == cle_pdf_fiche(
            epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee, [], entree.role
        )
    assert not (destination.parent / "copies").exists()
    assert not (destination.parent / "corriges").exists()


def test_epreuve_commune_utilise_la_filiere_canonique_api(lot, monkeypatch):
    from catalog.cles import cle_pdf_fiche

    epreuve, objet, ecrire, _, _ = lot
    commune = replace(epreuve, concours="Centrale-Supélec", filiere="MP-MPI")
    monkeypatch.setattr(publication, "BANQUES_EXTERNES", [commune])
    objet["slug"] = slug(commune.concours, commune.filiere, commune.matiere, commune.annee)
    entree = publication.lire_manifest(ecrire())[0]
    assert entree.cle == cle_pdf_fiche(
        commune.concours, commune.filiere, commune.matiere, commune.annee, [], "sujet"
    )
    assert "/mp/" in entree.cle
    assert "mp-mpi" not in entree.cle


@pytest.mark.parametrize(
    "changement",
    [
        {"url": "https://usurpe.fr/sujet.pdf"},
        {"url": "https://reseau-scpo.fr/IMG/pdf/sujet.pdf?autre"},
        {"role": "rapport"},
        {"slug": "iep_1a_questions-contemporaines_2018"},
        {"slug": "annales/iep/1a/questions-contemporaines/2019"},
        {"role": "copie"},
        {"role": ["sujet"]},
        {"pages": 0},
        {"pages": -1},
        {"pages": True},
        {"pages": 2.0},
        {"sha256": "a" * 63},
        {"sha256": "g" * 64},
        {"sha256": "A" * 64},
        {"autre": "scripts/a_executer.py"},
    ],
)
def test_manifest_invalide_refuse_avant_telechargement(lot, tmp_path, changement):
    _, objet, ecrire, _, appels = lot
    destination = tmp_path / "annales"
    with pytest.raises(ValueError):
        publication.preparer(ecrire([objet | changement]), destination)
    assert not appels
    assert not destination.exists()


@pytest.mark.parametrize(
    "concours,lien",
    [
        ("Geipi Polytech", False),
        ("Concours général", False),
        ("ECRICOME", False),
        ("BCE", True),
    ],
)
def test_banques_interdites_meme_url_enregistree(lot, monkeypatch, concours, lien):
    epreuve, objet, ecrire, _, appels = lot
    autre = replace(epreuve, concours=concours, lien_seulement=lien)
    monkeypatch.setattr(publication, "BANQUES_EXTERNES", [autre])
    objet["slug"] = slug(autre.concours, autre.filiere, autre.matiere, autre.annee)
    with pytest.raises(ValueError, match="interdit|lien seulement"):
        publication.lire_manifest(ecrire())
    assert not appels


@pytest.mark.parametrize(
    "url",
    [
        "http://reseau-scpo.fr/sujet.pdf",
        "https://user:motdepasse@reseau-scpo.fr/sujet.pdf",
        "https://user@reseau-scpo.fr/sujet.pdf",
        "https://reseau-scpo.fr:444/sujet.pdf",
        "https://reseau-scpo.fr/sujet.zip",
        "https://reseau-scpo.fr/sujet.zip#sujet.pdf",
        "https://reseau-scpo.fr/sujet.pdf#page=1",
        "https://reseau-scpo.fr/su\njet.pdf",
    ],
)
def test_url_dangereuse_meme_enregistree_refusee(lot, monkeypatch, url):
    epreuve, objet, ecrire, _, _ = lot
    monkeypatch.setattr(publication, "BANQUES_EXTERNES", [replace(epreuve, sujet_url=url)])
    objet["url"] = url
    with pytest.raises(ValueError):
        publication.lire_manifest(ecrire())


def test_html_declare_au_registre_non_converti_en_pdf(lot, monkeypatch):
    epreuve, _, ecrire, _, _ = lot
    monkeypatch.setattr(publication, "BANQUES_EXTERNES", [replace(epreuve, sujet_format="html")])
    with pytest.raises(ValueError, match="Source textuelle"):
        publication.lire_manifest(ecrire())


def test_collision_cle_commune_et_simple_refusee(lot, monkeypatch):
    epreuve, objet, ecrire, _, _ = lot
    simple = replace(epreuve, filiere="MP")
    commune = replace(epreuve, filiere="MP-MPI")
    monkeypatch.setattr(publication, "BANQUES_EXTERNES", [simple, commune])
    objets = [
        objet | {"slug": slug(e.concours, e.filiere, e.matiere, e.annee)} for e in [simple, commune]
    ]
    with pytest.raises(ValueError, match="Clé de publication dupliquée"):
        publication.lire_manifest(ecrire(objets))


def test_slug_ambigu_refuse(lot, monkeypatch):
    epreuve, _, ecrire, _, _ = lot
    monkeypatch.setattr(publication, "BANQUES_EXTERNES", [epreuve, epreuve])
    with pytest.raises(ValueError, match="ambigu"):
        publication.lire_manifest(ecrire())


@pytest.mark.parametrize("donnees", [[], {}, {"annales": []}, [None]])
def test_racine_manifest_invalide(lot, donnees):
    _, _, ecrire, _, _ = lot
    with pytest.raises(ValueError):
        publication.lire_manifest(ecrire(donnees))


def test_champ_json_duplique_refuse(tmp_path):
    manifest = tmp_path / "annales.json"
    manifest.write_text('[{"slug":"a","slug":"b"}]')
    with pytest.raises(ValueError, match="dupliqué"):
        publication.lire_manifest(manifest)


@pytest.mark.parametrize("defaut", ["sha", "pages", "html", "pdf-illisible"])
def test_echec_sur_second_document_ne_publie_pas_de_lot_partiel(lot, monkeypatch, tmp_path, defaut):
    epreuve, objet, ecrire, contenu, _ = lot
    mauvais = b"<html>Erreur 200</html>" if defaut == "html" else b"%PDF-1.7\nnon PDF"
    if defaut in {"sha", "pages"}:
        mauvais = contenu
    rapport = objet | {"role": "rapport", "url": epreuve.rapport_url}
    if defaut in {"html", "pdf-illisible"}:
        rapport["sha256"] = hashlib.sha256(mauvais).hexdigest()
    elif defaut == "sha":
        rapport["sha256"] = "0" * 64
    else:
        rapport["pages"] = 3

    def telecharger(url, cible):
        cible.write_bytes(contenu if url == epreuve.sujet_url else mauvais)

    monkeypatch.setattr(publication, "telecharger", telecharger)
    destination = tmp_path / "annales"
    destination.mkdir()
    with pytest.raises(ValueError):
        publication.preparer(ecrire([objet, rapport]), destination)
    assert list(destination.iterdir()) == []


def test_destination_non_vide_ou_liee_refusee(lot, tmp_path):
    _, _, ecrire, _, appels = lot
    destination = tmp_path / "annales"
    destination.mkdir()
    (destination / "original.pdf").write_bytes(b"original")
    with pytest.raises(ValueError, match="doit être vide"):
        publication.preparer(ecrire(), destination)
    lien = tmp_path / "lien"
    lien.symlink_to(destination, target_is_directory=True)
    with pytest.raises(ValueError, match="sans lien"):
        publication.preparer(ecrire(), lien)
    assert not appels
    assert (destination / "original.pdf").read_bytes() == b"original"


class Reponse(io.BytesIO):
    def __init__(self, contenu, url="https://reseau-scpo.fr/sujet.pdf"):
        super().__init__(contenu)
        self.url = url

    def geturl(self):
        return self.url


@pytest.mark.parametrize("defaut", ["html", "taille", "redirection"])
def test_telechargement_refuse_html_taille_ou_hote_etranger(monkeypatch, tmp_path, defaut):
    reponse = Reponse(b"%PDF-1.7\nabc")
    if defaut == "html":
        reponse = Reponse(b"<html>Erreur</html>")
    elif defaut == "taille":
        monkeypatch.setattr(publication, "TAILLE_MAX", 4)
    else:
        reponse.url = "https://usurpe.fr/sujet.pdf"

    class Ouvreur:
        def open(self, *_args, **_kwargs):
            return reponse

    monkeypatch.setattr(publication, "build_opener", lambda *_: Ouvreur())
    destination = tmp_path / "source.pdf"
    with pytest.raises(ValueError):
        publication.telecharger("https://reseau-scpo.fr/sujet.pdf", destination)
    assert not destination.exists()


@pytest.mark.parametrize("url", ["https://usurpe.fr/sujet.pdf", "http://reseau-scpo.fr/sujet.pdf"])
def test_redirection_refusee_avant_requete_suivante(url):
    with pytest.raises(ValueError):
        publication.RedirectionOfficielle().redirect_request(
            Request("https://reseau-scpo.fr/sujet.pdf"), None, 302, "Found", {}, url
        )


@pytest.mark.parametrize(
    "defaut", ["autre-famille", "autre-sujet", "cle-plate", "doublon", "ignore", "vide"]
)
def test_plan_injecte_ou_incomplet_refuse(lot, tmp_path, defaut):
    _, _, ecrire, _, _ = lot
    manifest = ecrire()
    destination = tmp_path / "annales"
    publication.preparer(manifest, destination)
    cle = publication.lire_manifest(manifest)[0].cle
    cles = [cle]
    nombre, ignores = 1, 0
    if defaut == "autre-famille":
        cles = ["corriges/iep_1a_questions-contemporaines_2019/brut.md"]
    elif defaut == "autre-sujet":
        cles = [cle.replace("sujet.pdf", "rapport.pdf")]
    elif defaut == "cle-plate":
        cles = ["annales/iep_1a_questions-contemporaines_2019/sujet.pdf"]
    elif defaut == "doublon":
        cles.append(cle)
    elif defaut == "ignore":
        ignores = 1
    else:
        cles = []
    plan = tmp_path / "plan.txt"
    plan.write_text(f"dry-run : {nombre} fichier(s), {ignores} ignoré(s).\n" + "\n".join(cles))
    with pytest.raises(ValueError):
        publication.verifier_plan(manifest, destination, plan)


@pytest.mark.parametrize("defaut", ["etranger", "lien", "octets"])
def test_staging_altere_refuse_meme_si_plan_exact(lot, tmp_path, defaut):
    _, _, ecrire, _, _ = lot
    manifest = ecrire()
    destination = tmp_path / "annales"
    publication.preparer(manifest, destination)
    entree = publication.lire_manifest(manifest)[0]
    if defaut == "etranger":
        (destination / "etranger.md").write_text("interdit")
    elif defaut == "lien":
        (destination / "lien").symlink_to(destination, target_is_directory=True)
    else:
        (destination / entree.relatif).write_bytes(b"%PDF-1.7\nmodifie")
    plan = tmp_path / "plan.txt"
    plan.write_text("dry-run : 1 fichier(s), 0 ignoré(s).\n" + entree.cle + "\n")
    with pytest.raises(ValueError):
        publication.verifier_plan(manifest, destination, plan)


def test_dry_run_django_miroir_reel_sans_secret_ni_reseau(lot, tmp_path):
    pytest.importorskip("django")
    _, objet, ecrire, _, _ = lot
    manifest = ecrire()
    destination = tmp_path / "annales"
    publication.preparer(manifest, destination)
    environnement = {k: v for k, v in os.environ.items() if not k.startswith("R2_")}
    environnement.update(DJANGO_DEBUG="true", DATABASE_URL="", PYTHONPATH=str(RACINE / "src"))
    resultat = subprocess.run(
        [
            sys.executable,
            "manage.py",
            "sync_docs_to_r2",
            "--dir",
            str(destination),
            "--prefix",
            "annales",
            "--dry-run",
        ],
        cwd=RACINE / "apps/api",
        env=environnement,
        capture_output=True,
        text=True,
        check=True,
    )
    plan = tmp_path / "plan-reel.txt"
    plan.write_text(resultat.stdout)
    publication.verifier_plan(manifest, destination, plan)
    assert resultat.stdout.splitlines() == [
        "dry-run : 1 fichier(s), 0 ignoré(s).",
        "annales/iep/1a/questions-contemporaines/2019/sujet.pdf",
    ]
    # La même clé est celle du bouton API, sans réécriture par le mode canonique.
    assert publication.lire_manifest(manifest)[0].slug == objet["slug"]


def test_workflow_lit_manifest_fixe_avec_code_master_et_plan_miroir():
    workflow = (RACINE / ".github/workflows/publication-r2.yml").read_text()
    assert "          - annales\n" in workflow
    assert "ref: master\n          path: code" in workflow
    assert "if: env.TYPE == 'sujets' || env.TYPE == 'annales'" in workflow
    assert "if: env.TYPE == 'rapports' || env.TYPE == 'annales'" in workflow
    assert "--manifest donnees/data/generated/lots/annales.json" in workflow
    assert "python3 -I code/scripts/preparer_lot_annales.py" in workflow
    assert "python3 -I donnees/" not in workflow
    assert 'if [ "$TYPE" = rapports ] || [ "$TYPE" = annales ]; then' in workflow
    assert 'args=(--dir "$GITHUB_WORKSPACE/publication/annales" --prefix annales)' in workflow
    assert 'code/scripts/preparer_lot_annales.py" \\\n              --manifest ' in workflow


def test_redeploiement_api_groupe_apres_publication():
    """Un seul deploy hook par rafale de publications : attente commune et annulable."""
    redeployer = (RACINE / ".github/workflows/redeployer-api.yml").read_text()
    assert "group: redeploiement-api\n      cancel-in-progress: true" in redeployer
    assert "sleep $((ATTENTE * 60))" in redeployer
    for nom in ("publication-r2.yml", "publication-sujets.yml"):
        workflow = (RACINE / ".github/workflows" / nom).read_text()
        assert "uses: ./.github/workflows/redeployer-api.yml" in workflow
        assert "curl" not in workflow.split("redeployer:")[1]
        assert '-X POST "$HOOK"' not in workflow
    r2 = (RACINE / ".github/workflows/publication-r2.yml").read_text()
    # Concurrence au niveau du job : l'attente du redéploiement ne bloque pas la suivante.
    assert "\nconcurrency:" not in r2
    assert "if: needs.publier.outputs.envoye == 'true'" in r2
