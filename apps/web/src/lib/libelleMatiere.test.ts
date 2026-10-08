import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { libelleMatiere } from "./libelleMatiere.ts";

describe("libellé de matière", () => {
  it("met un slug en forme", () => {
    assert.equal(libelleMatiere("chimie-a"), "Chimie A");
    assert.equal(libelleMatiere("maths-pc"), "Maths PC");
    assert.equal(libelleMatiere("informatique-b"), "Informatique B");
    assert.equal(libelleMatiere("physique"), "Physique");
  });

  it("garde les petits mots en minuscules", () => {
    assert.equal(
      libelleMatiere("modelisation-de-systemes-physiques-ou-chimiques"),
      "Modelisation de systemes physiques ou chimiques",
    );
  });

  it("laisse un nom déjà rédigé", () => {
    assert.equal(libelleMatiere("Maths A"), "Maths A");
    assert.equal(libelleMatiere("Mathématiques appliquées"), "Mathématiques appliquées");
  });
});
