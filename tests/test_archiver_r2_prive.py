from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

_SPEC = importlib.util.spec_from_file_location(
    "archiver_r2_prive", Path(__file__).parents[1] / "scripts" / "archiver_r2_prive.py"
)
archiver = importlib.util.module_from_spec(_SPEC)
sys.modules["archiver_r2_prive"] = archiver
_SPEC.loader.exec_module(archiver)

VARIABLES_R2 = (
    "R2_ARCHIVES_BUCKET",
    "R2_ARCHIVES_ENDPOINT",
    "R2_ARCHIVES_ACCESS_KEY_ID",
    "R2_ARCHIVES_SECRET_ACCESS_KEY",
    "R2_ENDPOINT_URL",
    "R2_ENDPOINT",
    "R2_ACCOUNT_ID",
)


class ErreurS3(Exception):
    def __init__(self, code: str = "404", statut: int = 404, message: str = ""):
        self.response = {
            "Error": {"Code": code, "Message": message},
            "ResponseMetadata": {"HTTPStatusCode": statut},
        }


class FauxS3:
    def __init__(
        self,
        *,
        tete_interdite: bool = False,
        liste_interdite: bool = False,
        message_interdit: str = "Access Denied",
    ) -> None:
        self.objets: dict[str, dict] = {}
        self.puts: list[str] = []
        self.tete_interdite = tete_interdite
        self.liste_interdite = liste_interdite
        self.message_interdit = message_interdit

    def head_object(self, Bucket: str, Key: str) -> dict:
        if self.tete_interdite:
            raise ErreurS3("AccessDenied", 403, self.message_interdit)
        objet = self.objets.get(Key)
        if objet is None:
            raise ErreurS3()
        return {"ContentLength": objet["ContentLength"], "Metadata": dict(objet["Metadata"])}

    def put_object(
        self,
        Bucket: str,
        Key: str,
        Body: bytes,
        ContentType: str,
        Metadata: dict,
    ) -> dict:
        contenu = Body if isinstance(Body, bytes) else bytes(Body)
        self.objets[Key] = {
            "Body": contenu,
            "ContentType": ContentType,
            "Metadata": {str(cle).lower(): valeur for cle, valeur in Metadata.items()},
            "ContentLength": len(contenu),
        }
        self.puts.append(Key)
        return {
            "ETag": f'"etag-{Key}"',
            "ResponseMetadata": {"HTTPStatusCode": 200},
        }

    def list_objects_v2(
        self, Bucket: str, Prefix: str, ContinuationToken: str | None = None
    ) -> dict:
        if self.liste_interdite:
            raise ErreurS3("AccessDenied", 403, self.message_interdit)
        cles = sorted(cle for cle in self.objets if cle.startswith(Prefix))
        return {"Contents": [{"Key": cle} for cle in cles], "IsTruncated": False}


def _git(depot: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=depot, check=True, capture_output=True)


def _ecrire(chemin: Path, contenu: bytes | str) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(contenu, bytes):
        chemin.write_bytes(contenu)
    else:
        chemin.write_text(contenu, encoding="utf-8")


@pytest.fixture
def depot(tmp_path: Path) -> Path:
    racine = tmp_path / "depot"
    racine.mkdir()
    _git(racine, "init", "-q", "-b", "master")
    _git(racine, "config", "user.email", "test@example.invalid")
    _git(racine, "config", "user.name", "Test")
    annales = racine / "data" / "sources" / "annales"
    _ecrire(annales / "x-ens" / "sujet.pdf", b"%PDF-1.4 partage\n")
    _ecrire(annales / "lisezmoi.txt", "hors archive PDF\n")
    _git(racine, "add", "-f", "data/sources/annales")
    _git(racine, "commit", "-q", "-m", "premier")
    _git(racine, "tag", "archive/un")
    _ecrire(annales / "ccinp" / "sujet.pdf", b"%PDF-1.4 extra\n")
    _git(racine, "add", "-f", "data/sources/annales/ccinp/sujet.pdf")
    _git(racine, "commit", "-q", "-m", "second")
    _git(racine, "tag", "archive/deux")
    _ecrire(annales / "ignore" / "sujet.pdf", b"%PDF-1.4 hors archive\n")
    _git(racine, "add", "-f", "data/sources/annales/ignore/sujet.pdf")
    _git(racine, "commit", "-q", "-m", "hors archive")
    _git(racine, "tag", "v1.0")
    corriges = racine / "data" / "generated" / "corriges"
    _ecrire(corriges / "revue_alpha.md", "revue alpha\n")
    _ecrire(corriges / "revue_beta.md", "revue beta\n")
    _ecrire(corriges / "_lot" / "revue_nested.md", "revue imbriquee\n")
    _ecrire(corriges / "corrige-brut_x.md", "brut\n")
    return racine


@pytest.fixture
def sans_r2(monkeypatch: pytest.MonkeyPatch) -> None:
    for nom in VARIABLES_R2:
        monkeypatch.delenv(nom, raising=False)


def _configurer_r2(monkeypatch: pytest.MonkeyPatch, faux: FauxS3) -> None:
    monkeypatch.setenv("R2_ARCHIVES_BUCKET", "seau-test")
    monkeypatch.setenv("R2_ARCHIVES_ENDPOINT", "https://exemple.invalid")
    monkeypatch.setenv("R2_ARCHIVES_ACCESS_KEY_ID", "identifiant-test")
    monkeypatch.setenv("R2_ARCHIVES_SECRET_ACCESS_KEY", "secret-test")
    monkeypatch.setattr(archiver, "ouvrir_client", lambda config: faux)


def test_inventaire_dedoublonne_et_ignore_tag_hors_archive(depot: Path) -> None:
    inventaire = archiver.inventorier(depot)
    assert inventaire.tags == ("archive/deux", "archive/un")
    assert [pdf.chemin for pdf in inventaire.pdfs] == ["ccinp/sujet.pdf", "x-ens/sujet.pdf"]
    partage = next(pdf for pdf in inventaire.pdfs if pdf.chemin == "x-ens/sujet.pdf")
    assert partage.tags == ("archive/deux", "archive/un")
    assert [revue.nom for revue in inventaire.revues] == ["revue_alpha.md", "revue_beta.md"]


def test_inventaire_cli_sans_secrets(
    depot: Path, sans_r2: None, capsys: pytest.CaptureFixture[str]
) -> None:
    assert archiver.main(["--inventaire", "--depot", str(depot)]) == 0
    comptes = json.loads(capsys.readouterr().out)
    assert comptes["tags"] == 2
    assert comptes["pdfs"] == 2
    assert comptes["revues"] == 2
    assert comptes["octets_pdfs"] > 0
    assert comptes["octets_revues"] > 0


def test_archiver_sans_config_r2_echoue(depot: Path, sans_r2: None) -> None:
    assert archiver.main(["--archiver", "--depot", str(depot)]) == 1


def test_sans_option_refuse_l_envoi(depot: Path, sans_r2: None) -> None:
    with pytest.raises(SystemExit) as sortie:
        archiver.main(["--depot", str(depot)])
    assert sortie.value.code == 2


def test_archiver_refuse_inventaire_vide(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    racine = tmp_path / "vide"
    racine.mkdir()
    _git(racine, "init", "-q", "-b", "master")
    _git(racine, "config", "user.email", "test@example.invalid")
    _git(racine, "config", "user.name", "Test")
    _ecrire(racine / "README.md", "vide\n")
    _git(racine, "add", "README.md")
    _git(racine, "commit", "-q", "-m", "init")
    faux = FauxS3()
    _configurer_r2(monkeypatch, faux)
    assert archiver.main(["--archiver", "--depot", str(racine)]) == 1
    assert faux.puts == []


def test_endpoint_url_prime_sur_endpoint() -> None:
    env = {
        "R2_ENDPOINT_URL": "https://exemple.invalid/depuis-url",
        "R2_ENDPOINT": "https://exemple.invalid/depuis-endpoint",
    }
    assert archiver.resoudre_endpoint(env) == "https://exemple.invalid/depuis-url"


def test_compte_r2_construit_url() -> None:
    compte = "a" * 32
    assert (
        archiver.resoudre_endpoint({"R2_ACCOUNT_ID": compte})
        == f"https://{compte}.r2.cloudflarestorage.com"
    )


def test_compte_r2_invalide_ne_construit_pas_url() -> None:
    assert archiver.resoudre_endpoint({"R2_ACCOUNT_ID": "pas-un-identifiant"}) == ""
    assert archiver.resoudre_endpoint({"R2_ACCOUNT_ID": "A" * 32}) == ""


def test_archiver_puis_second_run_sans_reput_inchanges(
    depot: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    faux = FauxS3()
    _configurer_r2(monkeypatch, faux)
    assert archiver.main(["--archiver", "--depot", str(depot)]) == 0
    assert set(faux.puts) == {
        "archive-git-annales/ccinp/sujet.pdf",
        "archive-git-annales/x-ens/sujet.pdf",
        "archive-git-revues/revue_alpha.md",
        "archive-git-revues/revue_beta.md",
        "archive-git-manifest.json",
    }
    manifeste = json.loads(faux.objets["archive-git-manifest.json"]["Body"].decode("utf-8"))
    assert set(manifeste) == {"genere_le", "pdfs", "revues", "tags"}
    faux.puts.clear()
    assert archiver.main(["--archiver", "--depot", str(depot)]) == 0
    assert faux.puts == ["archive-git-manifest.json"]
    assert "archive-git-annales/ignore/sujet.pdf" not in faux.objets
    assert "archive-git-revues/revue_nested.md" not in faux.objets


def test_verification_echoue_si_cle_manquante(depot: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    faux = FauxS3()
    _configurer_r2(monkeypatch, faux)
    assert archiver.main(["--archiver", "--depot", str(depot)]) == 0
    del faux.objets["archive-git-annales/x-ens/sujet.pdf"]
    bilan, extras = archiver.verifier(faux, "seau-test", archiver.inventorier(depot))
    assert "archive-git-annales/x-ens/sujet.pdf" in bilan.manquants
    assert not archiver.bilan_ok(bilan, extras)


CLES_ARCHIVE = {
    "archive-git-annales/ccinp/sujet.pdf",
    "archive-git-annales/x-ens/sujet.pdf",
    "archive-git-revues/revue_alpha.md",
    "archive-git-revues/revue_beta.md",
    "archive-git-manifest.json",
}


def test_head_403_avant_envoi_passe_par_put_object(
    depot: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    faux = FauxS3(tete_interdite=True)
    _configurer_r2(monkeypatch, faux)
    assert archiver.main(["--archiver", "--depot", str(depot)]) == 0
    assert set(faux.puts) == CLES_ARCHIVE
    sortie = capsys.readouterr().out
    assert "Vérification :" in sortie


def test_list_403_se_replie_sur_head_object(
    depot: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    faux = FauxS3(liste_interdite=True)
    _configurer_r2(monkeypatch, faux)
    assert archiver.main(["--archiver", "--depot", str(depot)]) == 0
    assert set(faux.puts) == CLES_ARCHIVE
    sortie = capsys.readouterr().out
    assert "Vérification : head_object" in sortie


def test_jeton_ecriture_seule_verifie_par_recus_put(
    depot: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    faux = FauxS3(tete_interdite=True, liste_interdite=True)
    _configurer_r2(monkeypatch, faux)
    assert archiver.main(["--archiver", "--depot", str(depot)]) == 0
    assert set(faux.puts) == CLES_ARCHIVE
    sortie = capsys.readouterr().out
    assert "Vérification : reçus put_object" in sortie


def test_clienterror_journalise_sans_secret(
    depot: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    from botocore.exceptions import ClientError

    secret = "secret-test"
    identifiant = "identifiant-test"
    endpoint = "https://exemple.invalid"
    message = f"Access Denied for {endpoint} key={identifiant} secret={secret} bucket=seau-test"

    class FauxS3ClientError(FauxS3):
        def put_object(self, Bucket, Key, Body, ContentType, Metadata):
            raise ClientError(
                {
                    "Error": {"Code": "AccessDenied", "Message": message},
                    "ResponseMetadata": {"HTTPStatusCode": 403},
                },
                "PutObject",
            )

    faux = FauxS3ClientError(tete_interdite=True, message_interdit=message)
    _configurer_r2(monkeypatch, faux)
    assert archiver.main(["--archiver", "--depot", str(depot)]) == 1
    journal = capsys.readouterr().err
    assert "put_object" in journal
    assert "403" in journal
    assert "AccessDenied" in journal
    assert "Access Denied" in journal
    assert secret not in journal
    assert identifiant not in journal
    assert endpoint not in journal
    assert "exemple.invalid" not in journal


def test_verification_echoue_si_cle_en_trop(depot: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    faux = FauxS3()
    _configurer_r2(monkeypatch, faux)
    assert archiver.main(["--archiver", "--depot", str(depot)]) == 0
    faux.objets["archive-git-annales/en-trop.pdf"] = {
        "Body": b"%PDF",
        "ContentType": "application/pdf",
        "Metadata": {"sha256": "0" * 64},
        "ContentLength": 4,
    }
    bilan, extras = archiver.verifier(faux, "seau-test", archiver.inventorier(depot))
    assert extras == ("archive-git-annales/en-trop.pdf",)
    assert bilan.pdfs_presents == bilan.pdfs_attendus + 1
    assert not archiver.bilan_ok(bilan, extras)
