"""Sortie LaTeX des copies : enveloppe le corps produit par le modèle et compile en PDF.

Le modèle rend un document LaTeX complet, à préambule imposé (`prompts.copy.PREAMBULE_LATEX`).
On ne fait ici que deux choses : garantir qu'un préambule est bien présent, et compiler.

`pdflatex` tourne en mode non-stop : une erreur isolée dans un schéma n'empêche pas le PDF
de sortir. On ne considère l'échec que si aucun PDF n'est produit — la copie `.tex` reste
alors sur disque, corrigeable à la main.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path

from ..prompts.copy import PREAMBULE_LATEX

# Deux passes : la seconde fixe les références et la position des flottants.
_PASSES = 2
_TIMEOUT_S = 300
_AUXILIAIRES = (".aux", ".out", ".toc")


def document_complet(corps: str) -> str:
    """Le document tel qu'il sera écrit : clôture Markdown retirée, préambule ajouté si besoin.

    Le modèle encadre parfois son LaTeX d'une clôture ```latex … ``` : laissée en place,
    elle suffit à faire échouer la compilation.
    """
    corps = re.sub(r"\A\s*```[a-zA-Z]*\n|\n```\s*\Z", "", corps.strip())
    if "\\documentclass" in corps:
        return corps
    if "\\begin{document}" in corps:
        return f"{PREAMBULE_LATEX}\n{corps}\n"
    return f"{PREAMBULE_LATEX}\n\\begin{{document}}\n{corps}\n\\end{{document}}\n"


_ENV = re.compile(r"\\(begin|end)\s*\{([A-Za-z*]+)\}")


def equilibrer_environnements(texte: str) -> tuple[str, list[str]]:
    """Ferme les environnements laissés ouverts. Renvoie (texte corrigé, corrections).

    Le défaut de loin le plus fréquent d'un document LaTeX écrit par un modèle est
    l'environnement oublié — typiquement un `\\begin{axis}` sans son `\\end{axis}` à
    l'intérieur d'un `tikzpicture`. LaTeX n'en réchappe pas : le `\\end{document}` tombe
    dans un environnement ouvert et la compilation s'arrête sans produire de PDF. On
    referme donc, avant le premier `\\end` d'un environnement englobant, tout ce qui a été
    ouvert après lui. Réparation purement syntaxique : elle ne touche à aucun contenu.
    """
    pile: list[str] = []
    insertions: list[tuple[int, str]] = []
    corrections: list[str] = []

    for m in _ENV.finditer(texte):
        genre, env = m.group(1), m.group(2)
        if genre == "begin":
            pile.append(env)
        elif env in pile:
            while pile[-1] != env:
                orphelin = pile.pop()
                insertions.append((m.start(), f"\\end{{{orphelin}}}\n"))
                corrections.append(f"\\end{{{orphelin}}} inséré avant \\end{{{env}}}")
            pile.pop()

    for orphelin in reversed(pile):  # jamais refermés : on clôt en fin de document
        insertions.append((len(texte), f"\\end{{{orphelin}}}\n"))
        corrections.append(f"\\end{{{orphelin}}} ajouté en fin de document")

    # Tri stable sur la seule position : deux fermetures au même endroit gardent
    # l'ordre d'imbrication (la plus interne d'abord).
    morceaux: list[str] = []
    precedent = 0
    for position, ajout in sorted(insertions, key=lambda i: i[0]):
        morceaux += [texte[precedent:position], ajout]
        precedent = position
    morceaux.append(texte[precedent:])
    return "".join(morceaux), corrections


def erreurs(log: Path, limite: int = 5) -> list[str]:
    """Les premières erreurs LaTeX du journal de compilation (lignes « ! … »)."""
    if not log.exists():
        return []
    texte = log.read_text(encoding="utf-8", errors="replace")
    return [ligne.strip() for ligne in re.findall(r"^!.*$", texte, re.M)][:limite]


def _compiler_passes(moteur: str, tex: Path) -> None:
    # Le corps vient du modèle : ni shell-escape, ni \input d'un fichier hors du dossier
    # (kpathsea « paranoid » : pas de chemin absolu ni de ..) qui finirait dans le PDF publié.
    env = {**os.environ, "openin_any": "p", "openout_any": "p"}
    for _ in range(_PASSES):
        try:
            subprocess.run(
                [
                    moteur,
                    "-no-shell-escape",
                    "-interaction=nonstopmode",
                    "-halt-on-error=0",
                    tex.name,
                ],
                cwd=tex.parent,
                capture_output=True,
                timeout=_TIMEOUT_S,
                env=env,
            )
        except subprocess.TimeoutExpired:
            print(f"  [latex] compilation interrompue après {_TIMEOUT_S} s.")
            return


def compiler(tex: Path) -> Path | None:
    """Compile `tex` en PDF dans son dossier. Renvoie le PDF, ou None si rien n'est produit.

    En cas d'échec, une réparation syntaxique (environnements non refermés) est tentée
    une fois avant d'abandonner.
    """
    moteur = shutil.which("pdflatex") or shutil.which("lualatex")
    if moteur is None:
        print("  [latex] ni pdflatex ni lualatex : PDF non produit, .tex conservé.")
        return None

    pdf = tex.with_suffix(".pdf")
    pdf.unlink(missing_ok=True)
    _compiler_passes(moteur, tex)

    if not pdf.exists():
        repare, corrections = equilibrer_environnements(tex.read_text(encoding="utf-8"))
        if corrections:
            print(f"  [latex] échec — réparation des environnements ({len(corrections)}) :")
            for c in corrections[:5]:
                print(f"    {c}")
            tex.write_text(repare, encoding="utf-8")
            _compiler_passes(moteur, tex)

    log = tex.with_suffix(".log")
    if not pdf.exists():
        print(f"  [latex] échec de compilation — .tex conservé : {tex}")
        for err in erreurs(log):
            print(f"    {err}")
        return None

    for suffixe in _AUXILIAIRES:
        tex.with_suffix(suffixe).unlink(missing_ok=True)
    log.unlink(missing_ok=True)
    return pdf


def demo() -> None:
    """Auto-contrôle : un corps nu doit être enveloppé, et compiler s'il y a un moteur."""
    assert "\\documentclass" in document_complet("Bonjour.")
    assert document_complet("\\documentclass{article}\\begin{document}x\\end{document}").startswith(
        "\\documentclass"
    )
    # Un corps déjà pourvu de \begin{document} ne doit pas être enveloppé deux fois.
    enveloppe = document_complet("\\begin{document}x\\end{document}")
    assert enveloppe.count("\\begin{document}") == 1, enveloppe
    # Une clôture Markdown autour du document doit disparaître.
    fence = document_complet("```latex\n\\documentclass{article}\n```")
    assert "```" not in fence, fence

    # Le défaut réel rencontré en production : \begin{axis} jamais refermé dans un tikzpicture.
    casse = (
        "\\begin{document}\n\\begin{figure}\n\\begin{tikzpicture}\n\\begin{axis}\n"
        "\\addplot{x};\n\\end{tikzpicture}\n\\end{figure}\n\\end{document}\n"
    )
    repare, corrections = equilibrer_environnements(casse)
    assert corrections == ["\\end{axis} inséré avant \\end{tikzpicture}"], corrections
    assert repare.index("\\end{axis}") < repare.index("\\end{tikzpicture}")
    # Un document déjà équilibré doit ressortir intact.
    assert equilibrer_environnements("\\begin{a}\\end{a}") == ("\\begin{a}\\end{a}", [])
    # Un environnement jamais refermé du tout est clos en fin de document.
    _, tardif = equilibrer_environnements("\\begin{itemize}\n")
    assert tardif == ["\\end{itemize} ajouté en fin de document"], tardif
    print("generation.latex : OK")


if __name__ == "__main__":
    demo()
