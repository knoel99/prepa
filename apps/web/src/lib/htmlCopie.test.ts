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
