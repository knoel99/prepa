import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import { formuleEnLigne, htmlCopie } from "./htmlCopie.ts";
import { arborescence, extraireSommaire, hrefAncre, texteDeTex } from "./sommaireCopie.ts";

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

  it("rend les maths d'un titre avec KaTeX, texte brut propre à côté", () => {
    const md = [
      "## I. Quelques propriétés de $\\mathrm{O}_n(\\mathbb{R})$",
      "",
      "## II. Calcul différentiel sur \\(\\mathrm{O}_n(\\mathbb{R})\\) et $\\mathrm{SL}_n(\\mathbb{R})$",
      "",
      "### Question 3 : $\\abs{x} \\leq \\norm{M}$",
    ].join("\n");
    const html = htmlCopie(md, { blocs: true, slug: "mines-ponts_mp_maths-2_2026" });
    const [i, ii, q3] = extraireSommaire(html, formuleEnLigne);

    // Texte brut : ni `\mathrm`, ni `\mathbb`, ni `$` — sûr dans un attribut.
    assert.equal(i?.titre, "I. Quelques propriétés de O_n(ℝ)");
    assert.equal(ii?.titre, "II. Calcul différentiel sur O_n(ℝ) et SL_n(ℝ)");
    assert.equal(q3?.titre, "Question 3 : |x| ≤ ‖M‖");
    for (const e of [i, ii, q3]) {
      assert.equal(/\\|\$/.test(e?.titre ?? ""), false);
      assert.ok(e?.titreHtml);
      // Le HTML affiché est celui de KaTeX, sans source TeX visible hors annotation.
      assert.match(e.titreHtml, /<span class="katex">/);
      const visible = e.titreHtml.replace(/<annotation\b[\s\S]*?<\/annotation>/g, "").replace(/<[^>]+>/g, "");
      assert.equal(visible.includes("\\mathrm"), false);
      assert.equal(e.titreHtml.includes("Commenter"), false);
      assert.equal(/<script|\son\w+=/i.test(e.titreHtml), false);
    }
    assert.ok(i?.titreHtml?.startsWith("I. Quelques propriétés de <span class=\"katex\">"));
    // Les macros du lecteur (\abs, \norm) passent : pas de repli.
    assert.equal(q3?.titreHtml?.includes("katex-error"), false);
    assert.match(q3?.titreHtml ?? "", /<annotation encoding="application\/x-tex">\\abs\{x\}/);
    // Ancres inchangées : elles viennent du HTML de la copie.
    assert.match(html, new RegExp(`\\bid="${i?.id}"`));
  });

  it("retombe sur le texte brut si une formule ne se rend pas, sans planter", () => {
    const html = htmlCopie("## Partie $\\inconnue{x}$ et $y^2$\n", { blocs: true, slug: "x" });
    const [entree] = extraireSommaire(html, (tex) => (tex.includes("inconnue") ? null : formuleEnLigne(tex)));
    assert.equal(entree?.titre, "Partie inconnue x et y^2");
    assert.match(entree?.titreHtml ?? "", /^Partie inconnue x et <span class="katex">/);
    const [leve] = extraireSommaire(
      htmlCopie("## $a+b$\n", { blocs: true, slug: "x" }),
      () => {
        throw new Error("KaTeX");
      },
    );
    assert.equal(leve?.titre, "a+b");
    assert.equal(leve?.titreHtml, "a+b");
    // Sans moteur ni formule : pas de HTML, le texte suffit.
    assert.equal(extraireSommaire(htmlCopie("## Partie I\n", { blocs: true, slug: "x" }), formuleEnLigne)[0]?.titreHtml, undefined);
  });

  it("échappe le texte autour des formules et ignore gras et code", () => {
    const html = htmlCopie("## **A** < `B` & $x$\n", { blocs: true, slug: "x" });
    const [entree] = extraireSommaire(html, formuleEnLigne);
    assert.equal(entree?.titre, "A < B & x");
    assert.ok(entree?.titreHtml?.startsWith("A &lt; B &amp; <span"));
  });

  it("lit une formule en texte brut", () => {
    assert.equal(texteDeTex("\\mathrm{SL}_n(\\mathbb{R})"), "SL_n(ℝ)");
    assert.equal(texteDeTex("\\mathcal{M}_n(\\mathbb K) \\to \\R"), "M_n(𝕂) → ℝ");
    assert.equal(texteDeTex("\\left( \\frac{a}{b} \\right)"), "( (a)/(b) )");
    assert.equal(texteDeTex("\\operatorname{Tr}(A^{\\top})"), "Tr(A^⊤)");
    assert.equal(texteDeTex("(z_n)_{n\\in\\mathbb{N}}"), "(z_n)_(n∈ℕ)");
    assert.equal(texteDeTex("e^{i\\theta}"), "e^(iθ)");
  });

  it("garde un texte brut lisible du titre, sans le MathML en double", () => {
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
    // Corrigé guidé : un lien vers « Solution » ouvre le `<details>` replié,
    // et un titre replié (sans boîte) ne devient pas le titre courant.
    assert.match(ui, /closest\("details"\)[\s\S]*?\.open = true/);
    assert.match(ui, /getClientRects\(\)\.length > 0/);
    // Formules : HTML KaTeX dans le lien, texte brut dans `title` / `aria-label`.
    assert.match(ui, /title=\{noeud\.titre\}/);
    assert.match(viewer, /extraireSommaire\(rendu, formuleEnLigne\)/);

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
