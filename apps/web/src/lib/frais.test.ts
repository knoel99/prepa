import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { couvertureFrais, FRAIS } from "./frais.ts";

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
});
