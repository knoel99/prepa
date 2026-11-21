import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { hoteDocument } from "./affichageFiche.ts";

describe("hôte d'un lien externe", () => {
  it("nomme le site réel, sans www, et retombe sur « site externe »", () => {
    assert.equal(hoteDocument("https://www.vmaths.fr/sujets/x2019.pdf"), "vmaths.fr");
    assert.equal(hoteDocument("https://www.ens.psl.eu/rapport.pdf"), "ens.psl.eu");
    assert.equal(hoteDocument("https://bibmath.net/r.pdf"), "bibmath.net");
    assert.equal(hoteDocument("pas une url"), "site externe");
    assert.equal(hoteDocument(""), "site externe");
  });
});
