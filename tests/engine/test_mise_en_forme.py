"""Règles de mise en forme des corrigés. Aucun réseau, aucune écriture R2."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from bellecopie.conversion.mise_en_forme import (
    CLES_PROTEGEES,
    CleProtegeeError,
    appliquer,
    cle_copie,
    decouper,
    exiger_non_protegee,
    gabarit_pandoc,
    markdown_pandoc,
    rendre_pdf,
)

_EXEMPLE = """\
# Concours X — Mathématiques B

## Première Partie

**Question 3a**

**Stratégie.** On intègre, puis on conclut.
**Rédaction.** Pour $x \\in [0,1]$,
$$
\\int_0^1 f(t) dt = 1.
$$
D'où $I = 1$. $\\square$

**Question 3b**

On reprend le calcul : $u_n = n$. $\\square$
"""


def test_titre_et_questions_dans_l_ordre():
    resultat = appliquer(_EXEMPLE)
    assert resultat.rapport.titre == "Concours X — Mathématiques B"
    assert resultat.rapport.questions == ["3a", "3b"]
    assert resultat.rapport.ordre_sujet
    assert "### Question 3a" in resultat.markdown
    assert "### Question 3b" in resultat.markdown
    assert "**Question" not in resultat.markdown
    assert resultat.markdown.index("### Question 3a") < resultat.markdown.index("### Question 3b")


def test_q_abrege_devient_question():
    md = "# Titre\n\n### Q14\n\nLa fonction $g$ est bornée sur $]0,+\\infty[$, donc $A = 0$.\n"
    resultat = appliquer(md)
    assert resultat.rapport.questions == ["14"]
    assert "### Question 14" in resultat.markdown
    assert "### Question Q14" not in resultat.markdown


def test_question_q_conserve_la_lettre():
    md = (
        "# Titre\n\n**Question Q1**\n\n"
        "On rédige une justification assez longue pour cette première question.\n\n"
        "**Question Q2.**\n\n"
        "On rédige encore une justification assez longue pour la suivante.\n"
    )
    resultat = appliquer(md)
    assert resultat.rapport.questions == ["Q1", "Q2"]
    assert "### Question Q1" in resultat.markdown
    assert "### Question Q2" in resultat.markdown
    assert "**Question" not in resultat.markdown
    deuxieme = appliquer(resultat.markdown)
    assert deuxieme.markdown == resultat.markdown
    assert deuxieme.rapport.questions == ["Q1", "Q2"]


def test_question_etoile_sort_du_gras():
    md = (
        "# Titre\n\n**Question 6** (\\*)\n\n"
        "On rédige une justification assez longue pour cette question étoilée.\n\n"
        "**Question 7**(*)\n\n"
        "On rédige encore une justification assez longue pour la suivante.\n\n"
        "**Question 12** ( * )\n\n"
        "On rédige une troisième justification assez longue, marqueurs compris.\n\n"
        "**Question Q8** (\\*)\n\n"
        "On rédige une quatrième justification assez longue avec la lettre Q.\n"
    )
    resultat = appliquer(md)
    assert resultat.rapport.questions == ["6", "7", "12", "Q8"]
    assert "### Question 6 (\\*)" in resultat.markdown
    assert "### Question 7 (*)" in resultat.markdown
    assert "### Question 12 ( * )" in resultat.markdown
    assert "### Question Q8 (\\*)" in resultat.markdown
    assert "**Question" not in resultat.markdown
    deuxieme = appliquer(resultat.markdown)
    assert deuxieme.markdown == resultat.markdown
    assert deuxieme.rapport.questions == ["6", "7", "12", "Q8"]


def test_question_etoile_ne_mange_pas_la_suite():
    md = (
        "# Titre\n\n**Question 6** (\\*) suite du libellé\n\n"
        "On rédige une justification assez longue qui reste dans le document.\n"
    )
    resultat = appliquer(md)
    assert resultat.rapport.questions == []
    assert "**Question 6** (\\*) suite du libellé" in resultat.markdown


def test_question_romaine_et_partie():
    md = (
        "# Titre\n\n**Question I.1**\n\n"
        "On rédige une justification assez longue pour la partie romaine.\n\n"
        "**Question II.3**\n\n"
        "On rédige encore une justification assez longue pour la suivante.\n\n"
        "Question III.7\n\n"
        "On rédige une troisième justification assez longue, hors gras.\n\n"
        "**Question A1.1**\n\n"
        "On rédige une quatrième justification assez longue pour la partie A.\n"
    )
    resultat = appliquer(md)
    assert resultat.rapport.questions == ["I.1", "II.3", "III.7", "A1.1"]
    assert "### Question I.1" in resultat.markdown
    assert "### Question II.3" in resultat.markdown
    assert "### Question III.7" in resultat.markdown
    assert "### Question A1.1" in resultat.markdown
    assert "**Question" not in resultat.markdown
    deuxieme = appliquer(resultat.markdown)
    assert deuxieme.markdown == resultat.markdown


def test_question_tiret_plage_et_phrase_hors_titre():
    md = (
        "# Titre\n\n**Questions 8 et 9**\n\n"
        "On rédige une justification assez longue pour la plage.\n\n"
        "**Question 12 — question rédactionnelle**\n\n"
        "On rédige encore une justification assez longue pour le tiret.\n\n"
        "**Q8 — mouvement global des pièces.** Chaque branche traite une extrémité.\n\n"
        "On rédige une troisième justification assez longue après le mouvement.\n\n"
        "**Q1** : un état initial, puis une phrase de contenu qui n'est pas un titre.\n\n"
        "On rédige une quatrième justification assez longue pour le renvoi.\n\n"
        "**Q Q Q**\n\n"
        "On rédige une cinquième justification assez longue pour le faux titre.\n"
    )
    resultat = appliquer(md)
    assert "### Questions 8 et 9" in resultat.markdown
    assert "### Question 12 — question rédactionnelle" in resultat.markdown
    assert "### Question 8 — mouvement global des pièces." in resultat.markdown
    assert "Chaque branche traite une extrémité." in resultat.markdown
    assert "### Question 8 — mouvement global des pièces. Chaque branche" not in resultat.markdown
    assert "**Q1** : un état initial" in resultat.markdown
    assert "**Q Q Q**" in resultat.markdown
    deuxieme = appliquer(resultat.markdown)
    assert deuxieme.markdown == resultat.markdown


def test_question_libelle_point_et_sous_numero():
    md = (
        "# Titre\n\n**Q1. Nombre d'électrons de valence**\n\n"
        "On rédige une justification assez longue pour ce libellé.\n\n"
        "**Question 1.(a)**\n\n"
        "On rédige encore une justification assez longue pour la sous-question.\n\n"
        "**Question 1 Stratégie.** Question de culture scientifique récente.\n"
    )
    resultat = appliquer(md)
    assert "### Question 1. Nombre d'électrons de valence" in resultat.markdown
    assert "#### Question 1.(a)" in resultat.markdown
    assert "### Question 1 Stratégie." in resultat.markdown
    assert "Question de culture scientifique récente." in resultat.markdown
    assert "### Question 1 Stratégie. Question de culture" not in resultat.markdown
    assert "**Question" not in resultat.markdown
    assert "**Q1." not in resultat.markdown


def test_hierarchie_partie_question_sous_question():
    md = (
        "# Titre\n\n"
        "**Partie I — Deux exemples**\n\n"
        "**I — Équation réduite de** $\\mathscr{E}$\n\n"
        "**Question 2**\n\n"
        "On rédige une justification assez longue pour la question principale.\n\n"
        "**Question 2 (a)**\n\n"
        "On rédige une justification assez longue pour la sous-question a.\n\n"
        "**Question 3.1**\n\n"
        "On rédige une justification assez longue pour la sous-question numérotée.\n\n"
        "Partie 1 — Question 4\n\n"
        "On rédige une justification assez longue pour la question préfacée.\n\n"
        "**Partie 1 — Question 4 (b)**\n\n"
        "On rédige une justification assez longue pour la sous-question préfacée.\n\n"
        "# Question 5\n\n"
        "On rédige une justification assez longue qui ne doit pas rester en titre 1.\n\n"
        "I. L'expérience de la nature commence bien par une révélation d'ordre et continue.\n\n"
        "Partie Grandeur Valeur\n\n"
        "**II. Une nature qui échappe : l'épreuve de l'énigme.** Si la nature n'était pas là.\n\n"
        "**I. Apparte-** Autarcie du Nautilus, cellule de tableau à laisser.\n"
    )
    resultat = appliquer(md)
    texte = resultat.markdown
    assert "## Partie I — Deux exemples" in texte
    assert r"## I — Équation réduite de $\mathscr{E}$" in texte
    assert "\n### Question 2\n" in texte
    assert "#### Question 2 (a)" in texte
    assert "#### Question 3.1" in texte
    assert "### Partie 1 — Question 4" in texte
    assert "#### Partie 1 — Question 4 (b)" in texte
    assert "### Question 5" in texte
    assert "\n# Question 5\n" not in texte
    assert "I. L'expérience de la nature commence" in texte
    assert "## I. L'expérience" not in texte
    assert "Partie Grandeur Valeur" in texte
    assert "## Partie Grandeur" not in texte
    assert "## II. Une nature qui échappe : l'épreuve de l'énigme." in texte
    assert "Si la nature n'était pas là." in texte
    assert "## II. Une nature qui échappe : l'épreuve de l'énigme. Si la nature" not in texte
    assert "## I. Apparte-" not in texte
    assert "**I. Apparte-** Autarcie du Nautilus" in texte
    deuxieme = appliquer(texte)
    assert deuxieme.markdown == texte
    decimal = appliquer(
        "# Titre\n\n**Question 1.10**\n\n"
        "On rédige une justification assez longue pour la question 1.10.\n"
    )
    assert "#### Question 1.10" in decimal.markdown
    assert "#### Question 1,10" not in decimal.markdown
    assert appliquer(decimal.markdown).markdown == decimal.markdown


def test_titres_h1_recolles():
    md = (
        "# Physique et Sciences de\n# l'Ingénieur\n\n## Partie\n\n"
        "**Question 1**\n\nOn rédige la réponse en phrases, avec $v = 1$.\n"
    )
    resultat = appliquer(md)
    assert resultat.rapport.titre == "Physique et Sciences de l'Ingénieur"


def test_ordre_non_reordonne():
    md = (
        "# Titre\n\n**Question 3b**\n\n"
        "Une phrase assez longue pour compter comme justification écrite.\n\n"
        "**Question 3a**\n\n"
        "Une autre phrase assez longue pour compter comme justification écrite.\n"
    )
    resultat = appliquer(md)
    assert resultat.rapport.questions == ["3b", "3a"]
    assert not resultat.rapport.ordre_sujet
    assert resultat.markdown.index("### Question 3b") < resultat.markdown.index("### Question 3a")


def test_commentaire_apres_le_carre_n_est_pas_le_resultat():
    md = (
        "# Titre\n\n**Question 1**\n\n"
        "On conclut donc $u_n = n$. $\\square$\n\n"
        "**Commentaire.** Le cas $\\alpha = 2$ est le piège déjà signalé plus haut.\n"
    )
    resultat = appliquer(md)
    assert r"\boxed{u_n = n}" in resultat.markdown
    assert r"\boxed{\alpha = 2}" not in resultat.markdown
    assert r"$\alpha = 2$" in resultat.markdown


def test_dernier_resultat_encadre_et_idempotent():
    resultat = appliquer(_EXEMPLE)
    assert resultat.rapport.resultats_encadres == 2
    assert r"\int_0^1 f(t)\, \mathrm{d}t = 1." in resultat.markdown
    assert r"$x \in [0,1]$" in resultat.markdown
    assert r"\boxed{I = 1}" in resultat.markdown
    assert r"\boxed{u_n = n}" in resultat.markdown
    assert r"\square" in resultat.markdown
    deuxieme = appliquer(resultat.markdown)
    assert deuxieme.markdown == resultat.markdown
    assert deuxieme.rapport.resultats_encadres == 0


def test_differentielle_ne_double_pas_un_espace_fin():
    md = (
        "# T\n\n**Question 2**\n\n"
        "On pose $t \\, dt$ dans une phrase de justification déjà suffisante ici.\n"
    )
    resultat = appliquer(md)
    assert r"\mathrm{d}t" in resultat.markdown
    assert r"\," + r"\," not in resultat.markdown


def test_differentielle_iso_pas_indice_ni_commande():
    md = (
        "# Titre\n\n**Question 1**\n\n"
        r"On écrit $\frac{dy}{dx}$ et $\int f(x)dx$, pas $\dim$ ni $x_d$, "
        r"et déjà $\mathrm{d}t$ dans $\text{dx}$."
        "\n"
    )
    resultat = appliquer(md)
    texte = resultat.markdown
    assert r"\frac{\mathrm{d}y}{\mathrm{d}x}" in texte
    assert r"f(x)\, \mathrm{d}x" in texte
    assert r"\dim" in texte
    assert "x_d" in texte
    assert r"\mathrm{d}t" in texte
    assert r"\text{dx}" in texte
    assert r"\mathrm{\mathrm{d}}" not in texte


def test_nombres_si_pas_la_numerotation():
    md = (
        "# Titre\n\n## Partie 2.3\n\n**Question 7.1**\n\n"
        "La mesure vaut 9.81 m, soit 100000 unités, et la question 2.2 n'est pas une mesure. "
        r"L'axe porte $0 0.5 1 1.5$, et l'énoncé en $2.2$ reste un renvoi. "
        "Le code `1.5 dx` ne change pas.\n"
    )
    resultat = appliquer(md)
    texte = resultat.markdown
    assert "9,81 m" in texte
    assert "100\u00a0000" in texte
    assert "question 2.2 n'est" in texte
    assert "Partie 2.3" in texte
    assert "#### Question 7.1" in texte
    assert r"$0 0{,}5 1 1{,}5$" in texte
    assert r"en $2.2$" in texte
    assert "`1.5 dx`" in texte


def test_liste_a_virgules_laisee():
    md = "# Titre\n\n**Question 1**\n\nLes valeurs $1,0,2$ coïncident avec le cours déjà cité.\n"
    resultat = appliquer(md)
    assert "$1,0,2$" in resultat.markdown


def test_question_sans_phrase_signalee_sans_etre_completee():
    md = "# Titre\n\n**Question 1**\n\n$u_n = n$.\n"
    resultat = appliquer(md)
    assert resultat.rapport.sans_justification == ["1"]
    assert "On " not in resultat.markdown.split("### Question 1", 1)[1]


def test_code_fence_intacte():
    md = (
        "# Titre\n\n**Question 1**\n\n"
        "On explique le programme ci-dessous en une phrase complète.\n\n"
        "```\ndx = 1.5\n```\n"
    )
    resultat = appliquer(md)
    assert "```\ndx = 1.5\n```" in resultat.markdown


def test_pandoc_et_gabarit():
    resultat = appliquer(_EXEMPLE)
    pandoc = markdown_pandoc(resultat.markdown, resultat.rapport.titre)
    assert 'linestretch: "1.5"' in pandoc
    assert "margin=2.2cm" in pandoc
    assert not pandoc.split("---", 2)[-1].lstrip().startswith("# Concours")
    gabarit = gabarit_pandoc().read_text(encoding="utf-8")
    assert r"\usepackage{amsmath,amssymb,amsthm,mathrsfs}" in gabarit
    assert "linestretch" in gabarit
    assert "geometry" in gabarit
    assert "pdfstandard" in gabarit
    assert "space-and-a-half" in gabarit
    assert r"\newcommand{\dd}{\mathrm{d}}" in gabarit


def test_cles_protegees_refusees():
    noms = {
        "copies/mines-ponts/pc/chimie/2026/claude-code.md": (
            "copie_mines-ponts_pc_chimie_2026_claude-code_latex.md"
        ),
        "copies/x-ens/mpi/informatique-c/2026/opus.md": (
            "copie_x-ens_mpi_informatique-c_2026_opus_latex.md"
        ),
        "copies/agro-veto/tb/algorithmique-et-informatique/2026/claude-code.md": (
            "copie_agro-veto_tb_algorithmique-et-informatique_2026_claude-code_latex.md"
        ),
        "copies/ccinp/mp/sciences-industrielles/2026/claude-code.md": (
            "copie_ccinp_mp_sciences-industrielles_2026_claude-code_latex.md"
        ),
        "copies/x-ens/mp/maths-a/2022/sonnet-programme.md": (
            "copie_x-ens_mp_maths-a_2022_sonnet-programme.md"
        ),
        "copies/x-ens/mp/maths-a/2022/haiku-annales.md": (
            "copie_x-ens_mp_maths-a_2022_haiku-annales.md"
        ),
    }
    assert set(noms) == CLES_PROTEGEES
    for cle, nom in noms.items():
        assert cle_copie(nom) == cle
        with pytest.raises(CleProtegeeError):
            exiger_non_protegee(Path(nom))


def test_cle_maths_b():
    assert cle_copie("copie_x_mp_maths-b_2026_opus_latex.md") == "copies/x/mp/maths-b/2026/opus.md"


def test_rendre_pdf_laisse_le_markdown_jumeau(tmp_path: Path):
    if not shutil.which("pandoc") or not shutil.which("pdflatex"):
        pytest.skip("pandoc ou pdflatex absent")
    jumeau = tmp_path / "copie.md"
    jumeau.write_text("reste", encoding="utf-8")
    rendre_pdf(markdown_pandoc("# Titre\n\nUne phrase courte.\n", "Titre"), tmp_path / "copie.pdf")
    assert jumeau.read_text(encoding="utf-8") == "reste"
    assert (tmp_path / "copie.pdf").is_file()


def test_decouper_echappe_le_dollar():
    segs = decouper(r"texte \$ et $dx$")
    assert ("math", "$dx$") in segs
    assert any(genre == "texte" and r"\$" in contenu for genre, contenu in segs)
