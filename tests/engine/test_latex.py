"""Enveloppe LaTeX des copies (generation/latex.py) : préambule unique, environnements fermés."""

from __future__ import annotations

import re

from hypothesis import given
from hypothesis import strategies as st

from bellecopie.generation.latex import document_complet, equilibrer_environnements

_ENV = re.compile(r"\\(begin|end)\{([A-Za-z*]+)\}")


def _ouverts(texte: str) -> list[str]:
    """Environnements encore ouverts en fin de texte (les \\end orphelins sont ignorés)."""
    pile: list[str] = []
    for genre, env in _ENV.findall(texte):
        if genre == "begin":
            pile.append(env)
        elif env in pile:
            while pile.pop() != env:
                pass
    return pile


_jeton = st.one_of(
    st.sampled_from(["axis", "tikzpicture", "align*", "itemize"]).flatmap(
        lambda e: st.sampled_from([f"\\begin{{{e}}}", f"\\end{{{e}}}"])
    ),
    st.sampled_from(["x", "$a$", "\n", "texte "]),
)


@given(st.lists(_jeton, max_size=40).map("".join))
def test_equilibrage_ferme_tout_et_est_idempotent(texte):
    corrige, corrections = equilibrer_environnements(texte)
    assert _ouverts(corrige) == []
    # Réparation purement syntaxique : le texte d'origine reste, dans l'ordre.
    assert _ENV.sub("", corrige).replace("\n", "") == _ENV.sub("", texte).replace("\n", "")
    assert equilibrer_environnements(corrige) == (corrige, [])
    assert (corrections == []) == (corrige == texte)


def test_axis_oublie_dans_tikzpicture():
    texte = "\\begin{tikzpicture}\\begin{axis}\\addplot{x};\\end{tikzpicture}"
    corrige, corrections = equilibrer_environnements(texte)
    assert (
        corrige == "\\begin{tikzpicture}\\begin{axis}\\addplot{x};\\end{axis}\n\\end{tikzpicture}"
    )
    assert corrections == ["\\end{axis} inséré avant \\end{tikzpicture}"]


@given(
    st.sampled_from(
        [
            "Corps $x$.",
            "\\begin{document}\nCorps.\n\\end{document}",
            "```latex\nCorps.\n```",
            "```latex\n\\begin{document}\nCorps.\n\\end{document}\n```",
        ]
    )
)
def test_un_seul_preambule_et_un_seul_document(corps):
    doc = document_complet(corps)
    assert doc.count("\\documentclass") == 1
    assert doc.count("\\begin{document}") == 1
    assert doc.count("\\end{document}") == 1
    assert "```" not in doc
    assert document_complet(doc) == doc.strip()  # déjà complet : laissé tel quel


def test_document_deja_complet_intact():
    doc = "\\documentclass{article}\n\\begin{document}\nX\n\\end{document}"
    assert document_complet(doc) == doc


def test_plusieurs_oublis_refermes_dans_l_ordre_d_imbrication():
    # Trouvé par la propriété ci-dessus : deux insertions au même endroit étaient
    # triées par leur texte, d'où un \end{axis} avant \end{tikzpicture}, que LaTeX refuse.
    corrige, _ = equilibrer_environnements("\\begin{axis}\\begin{tikzpicture}")
    assert corrige.endswith("\\end{tikzpicture}\n\\end{axis}\n")
    corrige, _ = equilibrer_environnements("\\begin{a}\\begin{z}\\begin{b}\\end{a}")
    assert corrige == "\\begin{a}\\begin{z}\\begin{b}\\end{b}\n\\end{z}\n\\end{a}"


def test_compilation_sans_shell_escape_ni_lecture_hors_dossier(tmp_path, monkeypatch):
    """Le corps vient du modèle : \\input{/…/.env} ne doit pas entrer dans le PDF publié."""
    from bellecopie.generation import latex

    appels = []
    monkeypatch.setattr(latex.subprocess, "run", lambda cmd, **kw: appels.append((cmd, kw)))
    latex._compiler_passes("pdflatex", tmp_path / "copie.tex")
    assert appels
    for cmd, kw in appels:
        assert "-no-shell-escape" in cmd
        assert kw["env"]["openin_any"] == "p"
        assert kw["env"]["openout_any"] == "p"
