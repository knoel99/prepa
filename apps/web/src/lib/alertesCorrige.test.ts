import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import { htmlCopie } from "./htmlCopie.ts";

const GUIDE = readFileSync(
  new URL("../../../api/catalog/fixtures/demo/corrige-guide_demo_mp_maths-a_2024.md", import.meta.url),
  "utf8",
);

const QUESTION = [
  "### Question 1",
  "",
  "> [!INDICATION]",
  "> Piste $x^2$.",
  "",
  "> [!INDICATION]",
  "> Idée-clé.",
  "",
  "#### Solution",
  "",
  "On a $$a = b$$ donc.",
  "",
  "> [!PIEGE]",
  "> Erreur classique.",
  "",
  "### Question 2",
  "",
  "> [!INDICATION]",
  "> Autre piste.",
  "",
].join("\n");

function compter(html: string, motif: RegExp): number {
  return html.match(motif)?.length ?? 0;
}

describe("encadrés des corrigés", () => {
  for (const blocs of [false, true]) {
    it(`mode guidé, blocs ${blocs ? "actifs" : "inactifs"} : replis numérotés par question`, () => {
      const html = htmlCopie(QUESTION, blocs ? { slug: "demo_mp_maths-a_2024", blocs, guide: true } : { guide: true });
      assert.ok(!html.includes("[!INDICATION]"), "le marqueur ne s'affiche pas");
      assert.ok(!html.includes("<blockquote"));
      const titres = [...html.matchAll(/<summary class="alerte__titre">([^<]+)<\/summary>/g)].map((m) => m[1]);
      assert.deepEqual(titres, ["Indication 1", "Indication 2", "Indication 1"]);
      assert.equal(compter(html, /<summary class="solution__resume">Voir la solution<\/summary>/g), 1);
      // La solution s'arrête avant l'encadré Piège, qui reste visible hors du repli.
      const solution = html.slice(html.indexOf('<details class="solution'), html.indexOf("</details>", html.indexOf('<details class="solution')));
      assert.ok(solution.includes("katex"), "la formule reste rendue dans la solution");
      assert.ok(!solution.includes("alerte--piege"));
      assert.match(html, /<aside class="alerte alerte--piege" role="note" aria-label="Piège"/);
    });
  }

  it("hors mode guidé : encadrés visibles, rien de replié", () => {
    const html = htmlCopie(QUESTION);
    assert.equal(compter(html, /<details/g), 0);
    assert.equal(compter(html, /<aside class="alerte alerte--indication"/g), 3);
    assert.match(html, /<p class="alerte__titre" aria-hidden="true">Indication<\/p>/);
  });

  it("une citation ordinaire reste une citation", () => {
    const html = htmlCopie("> Une citation.\n\n> [!AUTRE]\n> inconnu\n");
    assert.equal(compter(html, /<blockquote/g), 2);
    assert.ok(!html.includes("alerte"));
  });

  it("le corrigé guidé de la démo : tous les types, chaque solution repliée", () => {
    const html = htmlCopie(GUIDE, { slug: "demo_mp_maths-a_2024", blocs: true, guide: true });
    for (const type of ["methode", "piege", "jury"]) {
      assert.ok(html.includes(`alerte--${type}`), type);
    }
    assert.equal(compter(html, /Voir la solution/g), compter(GUIDE, /^#### Solution/gm));
    assert.equal(compter(html, /<summary class="alerte__titre">Indication \d<\/summary>/g), compter(GUIDE, /^> \[!INDICATION\]/gm));
    assert.ok(!/\[!(INDICATION|METHODE|PIEGE|JURY)\]/.test(html));
  });

  // Gabarits rédactionnels (docs/CORRIGES.md, « Épreuves rédactionnelles ») : même rendu,
  // aucune nature ni mode nouveau. Le gabarit est lu dans la doctrine pour rester aligné.
  const DOCTRINE = readFileSync(new URL("../../../../docs/CORRIGES.md", import.meta.url), "utf8");
  function gabarit(nom: string): string {
    const debut = DOCTRINE.indexOf(`### Corrigé guidé — gabarit ${nom}`);
    assert.ok(debut >= 0, nom);
    const bloc = DOCTRINE.slice(debut).match(/```\n([\s\S]*?)```/);
    assert.ok(bloc, nom);
    // Les consignes entre parenthèses deviennent du texte ; « - **I.1** » reste une puce.
    return bloc[1]!.replace(/^ {3}/gm, "");
  }

  for (const nom of ["dissertation", "synthèse"]) {
    it(`gabarit ${nom} : chaque solution repliée, encadrés Piège/Jury visibles`, () => {
      const source = gabarit(nom);
      const html = htmlCopie(source, { guide: true });
      assert.equal(compter(html, /Voir la solution/g), compter(source, /^#### Solution/gm));
      const titres = [...html.matchAll(/<summary class="alerte__titre">([^<]+)<\/summary>/g)].map((m) => m[1]);
      assert.equal(titres.length, compter(source, /^> \[!INDICATION\]/gm));
      // Une indication par section (h2/h3) : la numérotation repart à 1 à chaque fois.
      assert.ok(titres.every((t) => t === "Indication 1"), titres.join(", "));
      assert.match(html, /<aside class="alerte alerte--piege" role="note"/);
      // Le Piège reste hors de tout repli.
      const replis = [...html.matchAll(/<details class="solution[\s\S]*?<\/details>/g)].map((m) => m[0]);
      assert.ok(replis.every((r) => !r.includes("alerte--piege")));
      if (nom === "dissertation") {
        assert.match(html, /<aside class="alerte alerte--jury"/);
        // Les sous-parties du plan sont des puces dans la solution repliée, pas des titres.
        assert.ok(replis.some((r) => r.includes("<li>") && r.includes("I.1")));
      }
    });
  }

  for (const blocs of [false, true]) {
    it(`deux sujets au choix, blocs ${blocs} : solutions H5 et indications par partie`, () => {
      const source = [
        "# Corrigé guidé",
        "## Présentation du sujet",
        "Deux sujets au choix.",
        ...[1, 2].flatMap((n) => [
          `## Sujet ${n} — Intitulé ${n}`,
          "### Analyse du sujet",
          "> [!INDICATION]\n> Interroger les termes.",
          "##### Solution",
          `Analyse ${n}.`,
          "### Plan détaillé",
          "#### Partie I — Premier argument",
          "> [!INDICATION]\n> Trouver un exemple.",
          "> [!INDICATION]\n> Préciser le contexte.",
          "##### Solution",
          `**I.1** — Argument ${n}, avec $x^2$.`,
          "> [!METHODE]\n> Méthode visible.",
          "#### Partie II — Second argument",
          "> [!INDICATION]\n> Envisager une limite.",
          "##### Solution",
          `**II.1** — Limite ${n}.`,
          "> [!PIEGE]\n> Piège visible.",
          "### Bilan",
          `Bilan ${n} visible.`,
        ]),
      ].join("\n\n");
      const html = htmlCopie(source, blocs ? { slug: "iep_1a_questions-contemporaines_2026", blocs, guide: true } : { guide: true });
      const solutions = [...html.matchAll(/<details class="solution repliable">[\s\S]*?<\/details>/g)].map((m) => m[0]);
      assert.equal(solutions.length, 6);
      assert.ok(solutions.every((s) => /<h5\b[^>]*>Solution<\/h5>/.test(s)));
      assert.ok(solutions.every((s) => !s.includes("<h2") && !s.includes("<h3") && !s.includes("<h4")));
      assert.ok(solutions.every((s) => !s.includes("alerte--piege") && !s.includes("alerte--methode")));
      assert.ok(solutions.some((s) => s.includes("katex")));
      const indications = [...html.matchAll(/<summary class="alerte__titre">([^<]+)<\/summary>/g)].map((m) => m[1]);
      assert.deepEqual(indications, ["Indication 1", "Indication 1", "Indication 2", "Indication 1", "Indication 1", "Indication 1", "Indication 2", "Indication 1"]);
      // Les deux types de repli gardent la classe visée par « Tout déplier / replier ».
      assert.equal(compter(html, /<details class="[^"]*repliable"/g), 14);
      for (const texte of ["Bilan 1 visible.", "Bilan 2 visible.", "Méthode visible.", "Piège visible."]) {
        assert.ok(html.includes(texte));
        assert.ok(solutions.every((s) => !s.includes(texte)));
      }
    });
  }

  it("H5 Solution se ferme au sujet suivant sans avaler son titre", () => {
    const html = htmlCopie("## Sujet 1\n\n##### Solution\n\nPremière copie.\n\n## Sujet 2\n\nSuite visible.", { guide: true });
    assert.match(html, /Première copie\.<\/p>\s*<\/details>\s*<h2[^>]*>Sujet 2/);
  });

  it("hors mode guidé, les solutions H5 et les indications restent visibles", () => {
    const html = htmlCopie("#### Partie I\n\n> [!INDICATION]\n> Piste.\n\n##### Solution\n\nRéponse.");
    assert.equal(compter(html, /<details/g), 0);
    assert.match(html, /<h5>Solution<\/h5>/);
  });

  it("les titres voisins et les autres niveaux ne deviennent pas des solutions", () => {
    const source = ["## Solution", "### Solution", "#### Résolution", "##### Solutionnaire", "##### Solutions possibles", "###### Solution"].join("\n\nTexte visible.\n\n");
    const html = htmlCopie(source, { guide: true });
    assert.equal(compter(html, /<details/g), 0);
  });
});
