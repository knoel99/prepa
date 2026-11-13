import assert from "node:assert/strict";
import { describe, it } from "node:test";

import fc from "fast-check";

import { borner, cleQuestion, extraireQuestion, MAX_CARACTERES, sommaire } from "./texte.ts";

const DOC = [
  "# Corrigé",
  "## Partie I",
  "### Question 1",
  "réponse 1",
  "#### Solution",
  "détail 1",
  "### Question 2a",
  "réponse 2a",
  "### Question 2b",
  "réponse 2b",
  "### Question 20",
  "réponse 20",
  "```",
  "### faux titre dans un bloc de code",
  "```",
  "## Partie II",
  "### Question 3",
  "réponse 3",
].join("\n");

describe("cleQuestion", () => {
  it("rapproche les graphies d'un même numéro", () => {
    assert.equal(cleQuestion("Question 2.a"), "2a");
    assert.equal(cleQuestion("**Question 2a**"), "2a");
    assert.equal(cleQuestion("Q 2 a"), "2a");
    assert.equal(cleQuestion("Question 12 (b)"), "12b");
  });
});

describe("extraireQuestion", () => {
  it("rend la question avec ses sous-sections, rien d'autre", () => {
    const r = extraireQuestion(DOC, "1");
    assert.ok(r.ok);
    assert.match(r.texte, /réponse 1/);
    assert.match(r.texte, /détail 1/);
    assert.doesNotMatch(r.texte, /réponse 2a/);
  });

  it("préfère l'égalité : 2a ne prend pas 2b", () => {
    const r = extraireQuestion(DOC, "2a");
    assert.ok(r.ok);
    assert.match(r.texte, /réponse 2a/);
    assert.doesNotMatch(r.texte, /réponse 2b/);
  });

  it("2 prend 2a et 2b mais jamais 20", () => {
    const r = extraireQuestion(DOC, "Question 2");
    assert.ok(r.ok);
    assert.match(r.texte, /réponse 2a/);
    assert.match(r.texte, /réponse 2b/);
    assert.doesNotMatch(r.texte, /réponse 20/);
  });

  it("1 ne prend pas 12 ni 20", () => {
    const r = extraireQuestion("### Question 12\nx\n### Question 1\ny", "1");
    assert.ok(r.ok);
    assert.equal(r.texte, "### Question 1\ny");
  });

  it("ignore les titres dans les blocs de code", () => {
    const r = extraireQuestion(DOC, "faux");
    assert.equal(r.ok, false);
  });

  it("rend le sommaire quand la question est inconnue", () => {
    const r = extraireQuestion(DOC, "99");
    assert.equal(r.ok, false);
    if (!r.ok) assert.ok(r.sommaire.some((e) => e.titre === "Question 3"));
  });

  it("une partie entière contient ses questions sans doublon", () => {
    const r = extraireQuestion(DOC, "Partie II");
    assert.ok(r.ok);
    assert.match(r.texte, /réponse 3/);
  });

  it("sommaire : niveaux 2 à 4 seulement", () => {
    const s = sommaire(DOC);
    assert.ok(s.every((e) => e.niveau >= 2 && e.niveau <= 4));
    assert.ok(!s.some((e) => e.titre.startsWith("Corrigé")));
  });

  it("corrigé de dissertation : sections nommées, Partie I ne prend pas Partie II", () => {
    const dissertation = [
      "# Corrigé guidé",
      "## Problématique",
      "la tension",
      "## Plan détaillé",
      "### Partie I — Sauver les images",
      "première",
      "### Partie II — Les images sauvent",
      "deuxième",
      "### Partie III — Au-delà",
      "troisième",
      "## Bilan",
    ].join("\n");
    const p = extraireQuestion(dissertation, "Problématique");
    assert.ok(p.ok);
    assert.match(p.texte, /la tension/);
    const un = extraireQuestion(dissertation, "Partie I");
    assert.ok(un.ok);
    assert.match(un.texte, /première/);
    assert.doesNotMatch(un.texte, /deuxième|troisième/);
    const deux = extraireQuestion(dissertation, "Partie II");
    assert.ok(deux.ok);
    assert.match(deux.texte, /deuxième/);
    assert.doesNotMatch(deux.texte, /troisième/);
  });
});

describe("numérotation qui repart à 1 à chaque exercice", () => {
  const GUIDE = [
    "# Corrigé guidé",
    "## Exercice 1 — Suites",
    "### Question 1",
    "suite q1",
    "#### Solution",
    "suite sol1",
    "### Question 3",
    "suite q3",
    "## Exercice 2 — Séries",
    "### Question 1",
    "série q1",
    "### Question 3",
    "série q3",
    "## Exercice 21 — Intégrales",
    "### Question 3",
    "intégrale q3",
  ].join("\n");

  for (const demande of ["Exercice 2 Q3", "Exercice 2, question 3", "Exercice 2 > Question 3", "exercice 2 q 3"]) {
    it(`« ${demande} » ne rend que la question 3 de l'exercice 2`, () => {
      const r = extraireQuestion(GUIDE, demande);
      assert.ok(r.ok);
      assert.equal(r.texte, "### Question 3\nsérie q3");
      assert.deepEqual(r.titres, ["Exercice 2 > Question 3"]);
    });
  }

  it("sans exercice, rend chaque question 1, titres qualifiés par l'exercice", () => {
    const r = extraireQuestion(GUIDE, "1");
    assert.ok(r.ok);
    assert.match(r.texte, /suite q1/);
    assert.match(r.texte, /suite sol1/);
    assert.match(r.texte, /série q1/);
    assert.deepEqual(r.titres, ["Exercice 1 > Question 1", "Exercice 2 > Question 1"]);
  });

  it("le sommaire propose la demande qualifiée, qui ramène la bonne question", () => {
    const entrees = sommaire(GUIDE).filter((e) => e.titre === "Question 3");
    assert.deepEqual(
      entrees.map((e) => e.question),
      ["Exercice 1 > Question 3", "Exercice 2 > Question 3", "Exercice 21 > Question 3"],
    );
    const r = extraireQuestion(GUIDE, entrees[2]!.question);
    assert.ok(r.ok);
    assert.equal(r.texte, "### Question 3\nintégrale q3");
    // Une question unique garde sa clé simple.
    assert.equal(sommaire(DOC).find((e) => e.titre === "Question 2a")?.question, "2a");
  });

  it("un exercice entier se demande toujours", () => {
    const r = extraireQuestion(GUIDE, "Exercice 2");
    assert.ok(r.ok);
    assert.match(r.texte, /série q1/);
    assert.doesNotMatch(r.texte, /intégrale|suite/);
  });
});

describe("borner", () => {
  it("laisse intact un texte court", () => {
    assert.deepEqual(borner("abc", 10), { texte: "abc", tronque: false, totalCaracteres: 3 });
  });

  it("ne dépasse jamais le plafond (propriété)", () => {
    fc.assert(
      fc.property(fc.string({ maxLength: 500 }), fc.integer({ min: 1, max: 200 }), (t, max) => {
        const b = borner(t, max);
        assert.ok(b.texte.length <= max);
        assert.equal(b.totalCaracteres, t.length);
        assert.equal(b.tronque, t.length > max);
        assert.ok(t.startsWith(b.texte));
      }),
    );
  });

  it("plafond par défaut", () => {
    assert.equal(borner("x".repeat(MAX_CARACTERES + 5)).texte.length, MAX_CARACTERES);
  });
});
