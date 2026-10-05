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

describe("ancres de titre, indépendantes du viewport", () => {
  it("laisse les id de h2 tels quels et ancre h3/h4 sur le parent", () => {
    const md = [
      "## Exercice I — Requêtes SQL",
      "",
      "### Question 1",
      "",
      "#### a",
      "",
      "#### a",
      "",
      "### Question 1",
      "",
      "## Exercice I — Requêtes SQL",
      "",
      "### Question 1",
      "",
      "## Question 1.a",
      "",
      "## I.1 — Mesures du champ de pesanteur de la planète",
      "",
      "#### Question 1.a",
      "",
      "### Question 2",
    ].join("\n");

    const html = htmlCopie(md);
    assert.equal(htmlCopie(md), html);
    assert.deepEqual(titres(html), [
      { tag: "h2", id: "exercice-i-requêtes-sql" },
      { tag: "h3", id: "exercice-i-requêtes-sql-question-1" },
      { tag: "h4", id: "exercice-i-requêtes-sql-question-1-a" },
      { tag: "h4", id: "exercice-i-requêtes-sql-question-1-a-2" },
      { tag: "h3", id: "exercice-i-requêtes-sql-question-1-2" },
      { tag: "h2", id: "exercice-i-requêtes-sql" },
      { tag: "h3", id: "exercice-i-requêtes-sql-question-1-3" },
      { tag: "h2", id: "question-1-a" },
      { tag: "h2", id: "i-1-mesures-du-champ-de-pesanteur-de-la-planète" },
      { tag: "h4", id: "i-1-mesures-du-champ-de-pesanteur-de-la-planète-question-1-a" },
      { tag: "h3", id: "i-1-mesures-du-champ-de-pesanteur-de-la-planète-question-2" },
    ]);

    const question = "exercice-i-requêtes-sql-question-1";
    assert.match(html, new RegExp(`<h3\\b[^>]*\\bid="${question}"`));
    assert.match(html, new RegExp(`<a\\b[^>]*href="#${encodeURIComponent(question)}"[^>]*class="ancre-titre"`));
    assert.equal(html.includes("ancre-commentaire"), false);
    assert.match(html, /<h2\b[^>]*\bid="question-1-a"[^>]*>Question 1\.a<\/h2>/);
  });

  it("propose de commenter le titre quand l'épreuve est connue", () => {
    const html = htmlCopie("## Question 1.a\n\n### Suite\n", { slug: "ccinp_mpi_maths-1_2026" });
    assert.match(html, /<h2\b[^>]*\bid="question-1-a"/);
    assert.match(html, /class="ancre-commentaire"/);
    assert.match(html, /href="\/epreuves\/ccinp_mpi_maths-1_2026\?doc=discussions(?:&amp;|&#x26;)ancre_question=question-1-a"/);
    assert.match(html, /<h3\b[^>]*\bid="question-1-a-suite"/);
    assert.equal(htmlCopie("## Question 1.a\n", { slug: "../auth" }).includes("ancre-commentaire"), false);
  });

  it("ne choisit ni le niveau ni l'id selon la largeur", () => {
    const source = readFileSync(new URL("./htmlCopie.ts", import.meta.url), "utf8");
    const css = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");
    assert.equal(/\b(matchMedia|innerWidth|innerHeight|visualViewport)\b/.test(source), false);
    assert.match(source, /tag === "h2"/);
    assert.match(source, /noeud\.properties\.id = ancre\(toText\(noeud\)\)/);
    assert.match(css, /text-size-adjust:\s*100%/);
    assert.match(css, /\.copie-prose h2 \{[^}]*font-size:\s*1\.25rem/);
    assert.match(css, /\.copie-prose h3 \{[^}]*font-size:\s*1\.125rem/);
    assert.match(css, /\.copie-prose h4 \{[^}]*font-size:\s*1\.0625rem/);
    assert.doesNotMatch(css, /@media[^{]*\{[^}]*copie-prose h[234]/);
  });
});
