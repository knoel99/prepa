import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import {
  GRIS_ERREUR,
  SEUIL_CALCUL_LONG,
  ancre,
  decouperCalculsLongs,
  htmlCopie,
  normaliserMaths,
  reparerConversion,
  reparerFormule,
} from "./htmlCopie.ts";

describe("html d'une copie", () => {
  it("ancre, MathML, et aucun nœud hast dans le HTML", () => {
    const html = htmlCopie(
      [
        "## Question 1.a",
        "",
        "Soit $E$ un espace.",
        "",
        "$$",
        "\\langle u, v \\rangle",
        "$$",
        "",
        "<script>alert(1)</script>",
        "",
        "[lien](javascript:alert(1))",
        "",
        "> une remarque",
        "",
        "---",
      ].join("\n"),
    );

    assert.match(html, /<h2\b[^>]*\bid="question-1-a"/);
    assert.equal(ancre("Question 1.a"), "question-1-a");
    assert.match(html, /<math\b/);
    assert.match(html, /class="katex"/);
    assert.match(html, /class="katex-mathml"/);
    assert.equal(html.includes("node="), false);
    assert.equal(html.includes("<script"), false);
    assert.match(html, /alert\(1\)/);
    assert.match(html, /href=""/);
    assert.match(html, /<blockquote\b/);
    assert.match(html, /<hr\b/);
    assert.match(html, /\bmy-5\b/);
    assert.match(html, /leading-\[1\.9\]/);
    assert.match(html, /\bmt-12\b/);
    assert.match(html, /\bpt-8\b/);
    assert.match(html, /\bmy-6\b/);
    assert.match(html, /\bmy-10\b/);
    assert.equal(html.startsWith("<"), true);
  });

  it("la page n'appelle le dessin que dans le navigateur", () => {
    const source = readFileSync(new URL("../components/CopieViewer.tsx", import.meta.url), "utf8");
    const effet = source.indexOf("useEffect");
    assert.match(source, /["']use client["']/);
    assert.ok(effet > 0);
    assert.equal(source.slice(0, effet).includes("htmlCopie("), false);
    assert.match(source, /import\("@\/lib\/htmlCopie"\)/);
    assert.equal(source.includes("__html: htmlCopie"), false);
  });

  it("au téléphone, la copie reste à la largeur de l'écran", () => {
    const css = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");
    const regle = (selecteur: string): string => {
      const debut = css.indexOf(`\n${selecteur} {`);
      assert.ok(debut >= 0, `règle absente : ${selecteur}`);
      return css.slice(debut, css.indexOf("}", debut));
    };

    const prose = regle(".copie-prose");
    assert.match(prose, /overflow-wrap: anywhere;/);
    assert.match(prose, /word-break: break-word;/);
    assert.match(prose, /min-width: 0;/);
    for (const selecteur of [".copie-prose pre", ".copie-prose .katex-display", ".copie-prose table"]) {
      assert.match(regle(selecteur), /overflow-x: auto;/);
      assert.match(regle(selecteur), /max-width: 100%;/);
    }
    assert.match(regle(".copie-prose .katex-display"), /overflow-y: hidden;/);
    assert.match(regle(".copie-prose .katex-display"), /margin-block: 1\.5rem;/);
    assert.match(regle(".copie-prose"), /line-height: 1\.75;/);
    assert.match(regle(".copie-prose table"), /display: block;/);

    const viewer = readFileSync(new URL("../components/CopieViewer.tsx", import.meta.url), "utf8");
    assert.match(viewer, /className="copie-prose min-w-0 max-w-full /);
    const layout = readFileSync(new URL("../app/layout.tsx", import.meta.url), "utf8");
    assert.match(layout, /<main className="[^"]*\bmin-w-0\b[^"]*"/);

    const html = htmlCopie(["```", "x".repeat(200), "```", "", "$$", "a+b", "$$"].join("\n"));
    assert.match(html, /<pre>/);
    assert.match(html, /class="katex-display"/);

    // Formule en ligne trop large : elle défile dans son cadre.
    const enLigne = regle(".copie-prose .katex");
    for (const decl of [
      /display: inline-block;/,
      /max-width: 100%;/,
      /overflow-x: auto;/,
      /overflow-y: hidden;/,
      /vertical-align: middle;/,
      /padding-block: 0\.5em;/,
      /margin-block: -0\.5em;/,
      /scrollbar-width: none;/,
    ]) {
      assert.match(enLigne, decl);
    }
    assert.match(css, /\.copie-prose \.katex::-webkit-scrollbar \{[\s\S]*?display: none;/);
    const centree = regle(".copie-prose .katex-display > .katex");
    assert.match(centree, /display: block;/);
    assert.match(centree, /overflow: visible;/);
    assert.match(centree, /text-align: center;/);
    const display = regle(".copie-prose .katex-display");
    assert.match(display, /font-size: 0\.92em;/);
    assert.match(display, /scrollbar-width: none;/);
    assert.match(css, /\.copie-prose \.katex-display::-webkit-scrollbar \{[\s\S]*?display: none;/);
    const pre = regle(".copie-prose pre");
    assert.match(pre, /scrollbar-width: none;/);
    assert.match(css, /\.copie-prose pre::-webkit-scrollbar \{[\s\S]*?display: none;/);
    const erreur = regle(".copie-prose .katex-error");
    assert.match(erreur, /color: #6b6b6b;/);
    assert.match(erreur, /background: transparent;/);
  });
});
