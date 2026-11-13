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
});
