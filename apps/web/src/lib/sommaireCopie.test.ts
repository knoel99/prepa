import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { rendreCopie } from "./htmlCopie.ts";
import { arborescence, hrefAncre } from "./sommaireCopie.ts";

describe("sommaire relevé sur les titres rendus", () => {
  it("reprend les id h2–h4 posés sur la copie, sans second slug", () => {
    const md = [
      "## Partie I — Oscillateurs",
      "",
      "### Question 1",
      "",
      "#### a",
      "",
      "Texte.",
      "",
      "## Question 2",
    ].join("\n");
    const { html, sommaire } = rendreCopie(md);

    assert.deepEqual(
      sommaire.map((e) => ({ niveau: e.niveau, titre: e.titre })),
      [
        { niveau: 2, titre: "Partie I — Oscillateurs" },
        { niveau: 3, titre: "Question 1" },
        { niveau: 4, titre: "a" },
        { niveau: 2, titre: "Question 2" },
      ],
    );
    for (const entree of sommaire) assert.match(html, new RegExp(`\\bid="${entree.id}"`));
    assert.equal(sommaire[0]?.id, "partie-i-oscillateurs");
    assert.equal(sommaire[1]?.id, "partie-i-oscillateurs-question-1");
    assert.equal(sommaire[2]?.id, "partie-i-oscillateurs-question-1-a");
    assert.equal(sommaire.some((e) => e.titreHtml !== undefined), false);
  });

  it("garde le HTML KaTeX d'un titre à formule, et un texte sans MathML ni source TeX", () => {
    const md = [
      "## I. Quelques propriétés de $\\mathrm{O}_n(\\mathbb{R})$",
      "",
      "### Question 3 : $\\abs{x} \\leq \\norm{M}$",
    ].join("\n");
    const { html, sommaire } = rendreCopie(md);
    const [i, q3] = sommaire;
    for (const e of [i, q3]) {
      assert.ok(e?.titreHtml);
      assert.match(e.titreHtml, /<span class="katex">/);
      assert.equal(/\\|\$|<annotation/.test(e.titre), false);
      assert.equal(/<script|\son\w+=/i.test(e.titreHtml), false);
      assert.match(html, new RegExp(`\\bid="${e.id}"`));
    }
    assert.equal(i?.titre, "I. Quelques propriétés de On(R)");
    assert.ok(i?.titreHtml?.startsWith('I. Quelques propriétés de <span class="katex">'));
    // Les macros du lecteur (\abs, \norm) passent : pas de repli gris.
    assert.equal(q3?.titreHtml?.includes("katex-error"), false);
    // h3 et h4 : le titre est déjà un lien vers lui-même, le sommaire n'en reprend que le contenu.
    assert.equal(q3?.titreHtml?.includes("ancre-titre"), false);
  });

  it("échappe le texte d'un titre et ignore le HTML brut du Markdown", () => {
    const { sommaire } = rendreCopie("## A < B & <b onclick=x>C</b> $x$\n");
    assert.equal(sommaire[0]?.titre, "A < B & <b onclick=x>C</b> x");
    assert.match(sommaire[0]?.titreHtml ?? "", /^A &#x3C; B &#x26; &#x3C;b onclick=x>C&#x3C;\/b> <span class="katex">/);
  });

  it("range les sous-questions sous la partie, même sans h3", () => {
    const arbre = arborescence([
      { id: "partie", niveau: 2, titre: "Partie" },
      { id: "a", niveau: 4, titre: "a" },
      { id: "q", niveau: 3, titre: "Question" },
      { id: "autre", niveau: 2, titre: "Autre" },
    ]);
    assert.equal(arbre.length, 2);
    assert.deepEqual(
      arbre[0]?.enfants.map((n) => n.id),
      ["a", "q"],
    );
    assert.equal(arbre[1]?.enfants.length, 0);
    assert.deepEqual(
      arbre[0]?.enfants.map((n) => n.cle),
      ["1", "2"],
    );
  });

  it("encode le fragment tel que le titre rendu", () => {
    assert.equal(hrefAncre("exercice-i-requêtes-sql"), "#exercice-i-requ%C3%AAtes-sql");
  });
});
