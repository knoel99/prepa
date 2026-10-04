import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { banquesAffichees, libelleBanque } from "./banques.ts";

describe("libellé de banque", () => {
  it("affiche toujours X-ENS, sans tenir compte de la casse stockée", () => {
    for (const stocke of ["x", "X", "x-ens", "X-ENS", " x-ens "]) {
      assert.equal(libelleBanque(stocke), "X-ENS");
    }
  });

  it("affiche Mines-Ponts et Centrale-Supélec, et laisse les autres tels quels", () => {
    assert.equal(libelleBanque("mines-ponts"), "Mines-Ponts");
    assert.equal(libelleBanque("centrale-supelec"), "Centrale-Supélec");
    assert.equal(libelleBanque("Centrale-Supélec"), "Centrale-Supélec");
    assert.equal(libelleBanque("ccinp"), "ccinp");
    assert.equal(libelleBanque("Démo"), "Démo");
  });

  it("ordonne X-ENS, Mines-Ponts, Centrale-Supélec, puis le reste, Démo en dernier", () => {
    assert.deepEqual(
      banquesAffichees([
        "ccinp",
        "Démo",
        "centrale-supelec",
        "x",
        "agro-veto",
        "X-ENS",
        "mines-ponts",
        "x-ens",
      ]),
      ["X-ENS", "Mines-Ponts", "Centrale-Supélec", "agro-veto", "ccinp", "Démo"],
    );
  });
});
