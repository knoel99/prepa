"""Réinsertion des tableaux renvoyés à part par Mistral OCR (``table_format="markdown"``)."""

from types import SimpleNamespace

from bellecopie.conversion.ocr import page_markdown


def _page(markdown, tables):
    return SimpleNamespace(
        markdown=markdown,
        tables=[SimpleNamespace(id=i, content=c) for i, c in tables],
    )


def test_tableau_reinsere_a_la_place_du_lien():
    page = _page("Avant\n\n[tbl-0.md](tbl-0.md)\n\nAprès", [("tbl-0.md", "| a | b |\n|---|---|")])
    texte = page_markdown(page)
    assert "tbl-0.md" not in texte
    assert texte.index("Avant") < texte.index("| a | b |") < texte.index("Après")


def test_tableau_sans_lien_ajoute_en_fin_de_page():
    texte = page_markdown(_page("Texte", [("tbl-3.md", "| x |")]))
    assert texte.startswith("Texte") and texte.rstrip().endswith("| x |")


def test_page_sans_tableau_inchangee():
    assert page_markdown(SimpleNamespace(markdown="Seul", tables=None)) == "Seul"
