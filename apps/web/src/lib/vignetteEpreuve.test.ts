import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { titreEpreuve } from "./seo.ts";
import { vignetteDepuisSlug } from "./vignetteEpreuve.ts";

describe("vignette d'une fiche", () => {
  it("recompose le titre affiché depuis le slug", () => {
    const vignette = vignetteDepuisSlug("agro-veto_bcpst_anglais_2026");
    assert.deepEqual(vignette, {
      concours: "Agro-Véto",
      filiere: "BCPST",
      matiere: "Anglais",
      annee: 2026,
    });
    assert.ok(vignette);
    assert.equal(titreEpreuve(vignette), "Agro-Véto BCPST Anglais 2026");
  });

  it("restaure l'accent de Démo et la graphie de Maths A", () => {
    assert.deepEqual(vignetteDepuisSlug("demo_mp_maths-a_2024"), {
      concours: "Démo",
      filiere: "MP",
      matiere: "Maths A",
      annee: 2024,
    });
  });

  it("refuse un chemin qui n'est pas une épreuve", () => {
    assert.equal(vignetteDepuisSlug("accueil"), null);
    assert.equal(vignetteDepuisSlug("x-ens_mp_maths-a_2024_opus"), null);
  });
});
