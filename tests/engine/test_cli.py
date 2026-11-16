"""Routage de `bellecopie copie` : options incompatibles refusées avant tout appel."""

from __future__ import annotations

import pytest

from bellecopie import cli

BASE = ["--concours", "X-ENS", "--filiere", "MP", "--matiere", "Maths A", "--annee", "2022"]


@pytest.mark.parametrize(
    "option",
    [["--sujet", "s.pdf"], ["--rapport", "r.pdf"], ["--programme", "p.md"]],
)
def test_niveau_refuse_les_documents_explicites(option, capsys):
    """Avec --niveau, le corpus fournit les documents : un fichier passé à la main
    serait ignoré en silence."""
    with pytest.raises(SystemExit) as sortie:
        cli._copie(["--niveau", "jury", *option, *BASE])
    assert sortie.value.code == 2
    assert "--niveau" in capsys.readouterr().err
