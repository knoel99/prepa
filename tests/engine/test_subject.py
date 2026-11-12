"""Commande et découpage en mémoire du générateur de sujets, sans appel réseau."""

from __future__ import annotations

from pathlib import Path

from bellecopie.generation.subject import (
    SubjectRequest,
    commande_pour_epreuve,
    generate_subject,
    generer_sujet_memoire,
)
from bellecopie.llm.base import GenerationResult


class _Fournisseur:
    name = "faux"
    model = "modele-faux"

    def generate(
        self,
        system,
        instructions,
        documents,
        max_tokens=64000,
        effort="high",
        output_schema=None,
    ):
        assert "X-ENS" in system
        assert isinstance(documents, list)
        return GenerationResult(
            text="<sujet>Énoncé inédit</sujet><copie>Solution</copie><notice>Fiche</notice>",
            meta={"stop_reason": "end_turn", "duree_hms": "0:00:01", "cout_usd": None},
        )


def test_commande_maths_a_sans_disque(monkeypatch):
    monkeypatch.setattr(
        "bellecopie.generation.subject.programme_pour_annee",
        lambda *args, **kwargs: [],
    )
    commande = commande_pour_epreuve("A", 2024, themes=["réduction"])
    assert commande.concours == "X-ENS"
    assert commande.filiere == "MP"
    assert commande.matiere == "Maths A"
    assert commande.annee == 2024
    assert commande.themes == ["réduction"]
    assert commande.references
    assert commande.rapports_reference
    assert "sujet de référence" in " ".join(commande.consignes)


def test_memoire_decoupe_les_balises(monkeypatch):
    monkeypatch.setattr("bellecopie.generation.subject.get_provider", lambda nom: _Fournisseur())
    commande = SubjectRequest(
        concours="X-ENS",
        filiere="MP",
        matiere="Maths A",
        annee=2026,
        references=[Path("sujet.pdf")],
    )
    produit = generer_sujet_memoire(commande, provider_name="faux", afficher=False)
    assert produit.sujet == "Énoncé inédit"
    assert produit.copie == "Solution"
    assert produit.notice == "Fiche"
    assert produit.nom == "faux"
    assert produit.model == "modele-faux"


def test_cli_ecrit_sans_ecraser_les_annales(tmp_path, monkeypatch):
    monkeypatch.setattr("bellecopie.generation.subject.get_provider", lambda nom: _Fournisseur())
    monkeypatch.setattr("bellecopie.config.SUBJECTS_DIR", tmp_path)
    commande = SubjectRequest(
        concours="X-ENS",
        filiere="MP",
        matiere="Maths A",
        annee=2026,
        themes=["formes quadratiques"],
    )
    sortie = generate_subject(commande, provider_name="faux")
    assert sortie.parent == tmp_path
    assert sortie.name.startswith("sujet_")
    assert sortie.read_text(encoding="utf-8") == "Énoncé inédit"
    copies = list(tmp_path.glob("copie_sujet_*.md"))
    assert len(copies) == 1
    assert copies[0].read_text(encoding="utf-8") == "Solution"
    # Tout ce qui est écrit reste à plat dans le dossier des sujets générés :
    # aucun fichier ne part vers un sous-dossier (annales, sources).
    assert all(p.parent == tmp_path and p.is_file() for p in tmp_path.rglob("*"))
