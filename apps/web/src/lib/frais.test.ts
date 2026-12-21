import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { avance, couvertureFrais, coutAnnuel, FRAIS } from "./frais.ts";

describe("frais du site", () => {
  it("additionne euros et dollars convertis, par fournisseur", () => {
    const c = couvertureFrais(FRAIS, 0);
    assert.deepEqual(c.lignes.map((l) => l.fournisseur), ["Gandi", "Render", "GitHub", "Cloudflare"]);
    assert.equal(c.lignes[0].euros, 241.06);
    assert.equal(c.lignes[1].dollars, 43.9);
    assert.equal(c.total, 284.62); // 241,06 € + 46,63 $ / 1,0704
    assert.equal(c.part, 0);
  });

  it("borne la part couverte à 100 %", () => {
    assert.equal(couvertureFrais(FRAIS, 100).part, 100 / 284.62);
    assert.equal(couvertureFrais(FRAIS, 10_000).part, 1);
    assert.equal(couvertureFrais([], 5).part, 0);
  });

  it("estime le coût annuel sur la dernière facture de chaque poste", () => {
    // Domaines 116,93 + 7,20 € ; Render 25,03 $ × 12 et GitHub 2,73 $ × 12, convertis.
    assert.equal(coutAnnuel(FRAIS), 435.34);
    assert.equal(coutAnnuel([]), 0);
  });

  it("compte l'avance des dons sur les frais à venir", () => {
    assert.deepEqual(avance(10, 284.62, 435.34), { surplus: 0, part: 0, mois: 0 });
    assert.deepEqual(avance(284.62 + 36.28, 284.62, 435.34), { surplus: 36.28, part: 36.28 / 435.34, mois: 1 });
    assert.equal(avance(2000, 284.62, 435.34).part, 1);
    assert.equal(avance(2000, 284.62, 435.34).mois, 47);
  });
});
