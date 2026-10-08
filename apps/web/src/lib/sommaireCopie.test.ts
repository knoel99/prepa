import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import { htmlCopie } from "./htmlCopie.ts";
import { arborescence, extraireSommaire, hrefAncre } from "./sommaireCopie.ts";

describe("sommaire lu sur les titres rendus", () => {
  it("reprend les id h2–h4, sans le lien Commenter ni un second slug", () => {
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
    const html = htmlCopie(md, { blocs: true, slug: "x-ens_pc_physique-b_2026" });
    const sommaire = extraireSommaire(html);

    assert.deepEqual(
      sommaire.map((e) => ({ niveau: e.niveau, titre: e.titre })),
      [
        { niveau: 2, titre: "Partie I — Oscillateurs" },
        { niveau: 3, titre: "Question 1" },
        { niveau: 4, titre: "a" },
        { niveau: 2, titre: "Question 2" },
      ],
    );
    for (const entree of sommaire) {
      assert.match(html, new RegExp(`\\bid="${entree.id}"`));
      assert.match(html, new RegExp(`data-ancre="${entree.id}"`));
      assert.equal(entree.titre.includes("Commenter"), false);
      assert.equal(entree.id.startsWith("l"), false);
    }
    assert.equal(sommaire[0]?.id, "partie-i-oscillateurs");
    assert.equal(sommaire[1]?.id, "partie-i-oscillateurs-question-1");
    assert.equal(sommaire[2]?.id, "partie-i-oscillateurs-question-1-a");
  });

  it("affiche la source TeX d'un titre, pas le MathML en double", () => {
    const html = htmlCopie("#### a. $f(x) = x^2$\n", { blocs: true, slug: "x" });
    const id = /<h4\b[^>]*\sid="([^"]*)"/.exec(html)?.[1] ?? "";
    const [entree] = extraireSommaire(html);
    assert.ok(id);
    assert.equal(entree?.id, id);
    assert.equal(entree?.titre, "a. f(x) = x^2");
    assert.equal(entree?.titre.includes("Commenter"), false);
  });

  it("ignore un titre sans id et décode les entités", () => {
    const html = [
      "<h1 id=\"titre\">Copie</h1>",
      "<h2>Sans ancre</h2>",
      '<h2 id="a-b" data-ancre="a-b">A &amp; B<a class="ancre-commentaire" href="/x">Commenter</a></h2>',
      '<p id="paragraphe">Hors sommaire</p>',
    ].join("");
    assert.deepEqual(extraireSommaire(html), [{ id: "a-b", niveau: 2, titre: "A & B" }]);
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

  it("ne choisit pas les titres selon la largeur ; le volet seul le fait", () => {
    const lib = readFileSync(new URL("./sommaireCopie.ts", import.meta.url), "utf8");
    const ui = readFileSync(new URL("../components/SommaireCopie.tsx", import.meta.url), "utf8");
    const viewer = readFileSync(new URL("../components/CopieViewer.tsx", import.meta.url), "utf8");
    const css = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");

    assert.equal(/\b(matchMedia|innerWidth|innerHeight)\b/.test(lib), false);
    assert.match(ui, /min-width: 1280px/);
    assert.match(ui, /aria-label="Sommaire de la copie"/);
    assert.match(ui, /aria-expanded/);
    assert.match(ui, /hrefAncre/);

    const sommaire = viewer.indexOf("<SommaireCopie");
    const article = viewer.indexOf("<article");
    const question = viewer.indexOf("<QuestionBlocs");
    assert.ok(sommaire >= 0 && article > sommaire && question > article);

    assert.match(css, /\.sommaire \{[^}]*position:\s*fixed/);
    assert.match(css, /\.sommaire \{[^}]*left:\s*var\(--largeur-rail\)/);
    assert.match(css, /\.sommaire \{[^}]*transform:\s*translateX\(calc\(-105% - var\(--largeur-rail\)\)\)/);
    assert.match(css, /\.sommaire--marge \{[^}]*position:\s*sticky/);
    assert.match(css, /@media \(min-width: 1280px\) \{[\s\S]*?\.sommaire-barre \{\s*display:\s*none;/);
    assert.match(css, /\.question-bloc \{[^}]*z-index:\s*30/);
    assert.match(css, /\.question-bloc \{[^}]*left:\s*var\(--largeur-rail\)/);
  });
});
