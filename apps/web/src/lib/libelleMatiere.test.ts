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
      "Modélisation de systèmes physiques ou chimiques",
    );
  });

  it("remet l'accent des identifiants concernés", () => {
    assert.equal(libelleMatiere("composition-francaise"), "Composition française");
    assert.equal(libelleMatiere("francais"), "Français");
    assert.equal(libelleMatiere("francais-a"), "Français A");
    assert.equal(libelleMatiere("geologie"), "Géologie");
    assert.equal(libelleMatiere("genie-civil"), "Génie civil");
    assert.equal(libelleMatiere("culture-generale"), "Culture générale");
    assert.equal(libelleMatiere("humanites"), "Humanités");
    assert.equal(libelleMatiere("redaction"), "Rédaction");
    assert.equal(libelleMatiere("synthese-de-textes"), "Synthèse de textes");
    assert.equal(libelleMatiere("maths-appliquees"), "Maths appliquées");
    assert.equal(libelleMatiere("informatique-et-modelisation"), "Informatique et modélisation");
  });

  it("laisse le repli quand l'identifiant n'est pas dans la table", () => {
    assert.equal(libelleMatiere("biologie"), "Biologie");
    assert.equal(libelleMatiere("anglais"), "Anglais");
    assert.equal(libelleMatiere("foo---bar"), "foo---bar");
  });

  it("met les sigles connus en capitales, mot par mot", () => {
    assert.equal(libelleMatiere("esh"), "ESH");
    assert.equal(libelleMatiere("hggmc"), "HGGMC");
    assert.equal(libelleMatiere("svt"), "SVT");
    assert.equal(libelleMatiere("physique-et-si"), "Physique et SI");
  });

  it("affiche Physique B avec un tiret demi-cadratin", () => {
    assert.equal(libelleMatiere("physique-b---chimie"), "Physique B – Chimie");
    assert.equal(libelleMatiere("physique-b---thermodynamique"), "Physique B – Thermodynamique");
  });

  it("laisse un nom déjà rédigé", () => {
    assert.equal(libelleMatiere("Maths A"), "Maths A");
    assert.equal(libelleMatiere("Mathématiques appliquées"), "Mathématiques appliquées");
  });
});
