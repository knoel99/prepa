import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { lireFixtureDemo } from "./fixturesDemo.ts";
import {
  FICHIERS_SPECIMEN,
  QUESTION_SPECIMEN,
  lireSpecimen,
  specimenDepuis,
  tranche,
} from "./specimenCorrige.ts";

const sujet = lireFixtureDemo(FICHIERS_SPECIMEN.sujet);
const rapport = lireFixtureDemo(FICHIERS_SPECIMEN.rapport);
const corrige = lireFixtureDemo(FICHIERS_SPECIMEN.corrige);
const source = specimenDepuis(sujet, rapport, corrige);

function compter(texte: string, motif: string): number {
  return texte.split(motif).length - 1;
}

describe("spécimen de l'accueil (fixtures réelles)", () => {
  it("reprend des sous-chaînes exactes des fichiers de démonstration", () => {
    assert.ok(sujet.includes(source.notations));
    assert.ok(sujet.includes(source.enonce));
    assert.ok(corrige.includes(source.corrige));
    assert.ok(rapport.includes(source.jury));
  });

  it("isole la question 2a : indications, solution, piège, sans figure", () => {
    assert.equal(compter(source.corrige, "[!INDICATION]"), 2);
    assert.ok(source.corrige.includes("#### Solution"));
    assert.ok(source.corrige.includes("[!PIEGE]"));
    assert.equal(source.corrige.includes("!["), false);
    assert.equal(source.corrige.includes("### Question"), false);
    assert.ok(source.enonce.startsWith("Montrer que"));
    assert.ok(source.notations.startsWith("Dans tout le problème"));
    assert.ok(source.notations.includes("matrice de Gram"));
    assert.ok(source.jury.includes("noyaux"));
  });

  it("rend le HTML des corrigés guidés, sans lien Commenter", () => {
    const specimen = lireSpecimen();
    assert.ok(specimen);
    assert.equal(specimen.question, QUESTION_SPECIMEN);
    for (const attendu of ["Indication 1", "Indication 2", "Voir la solution", "alerte--piege", "katex"]) {
      assert.ok(specimen.corrige.includes(attendu), attendu);
    }
    for (const html of [specimen.notations, specimen.enonce, specimen.corrige, specimen.jury]) {
      assert.equal(html.includes("Commenter"), false);
      assert.equal(html.includes("ancre-commentaire"), false);
      assert.equal(html.includes("katex-error"), false);
    }
    assert.ok(specimen.jury.includes("katex"));
  });

  it("lève si un repère manque", () => {
    assert.throws(() => tranche("abc", "x", "c"), /Repère absent/);
    assert.throws(() => tranche("abc", "a", "x"), /Repère absent/);
    assert.equal(tranche("[a] b [c]", "[a]", "[c]"), "b");
    assert.equal(tranche("[a] b [c]", "[a]", "[c]", true), "[a] b");
  });
});
