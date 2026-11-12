import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { cleClient, Limiteur } from "./limite.ts";

describe("Limiteur", () => {
  it("refuse au-delà du plafond puis rouvre après la fenêtre", () => {
    const l = new Limiteur(2, 1000);
    assert.ok(l.verifier("a", 0).autorise);
    assert.ok(l.verifier("a", 100).autorise);
    const refus = l.verifier("a", 200);
    assert.equal(refus.autorise, false);
    if (!refus.autorise) assert.equal(refus.reessayerDansS, 1);
    assert.ok(l.verifier("b", 200).autorise);
    assert.ok(l.verifier("a", 1001).autorise);
  });
});

describe("cleClient", () => {
  it("prend le premier relais de X-Forwarded-For", () => {
    assert.equal(cleClient(new Headers({ "x-forwarded-for": "1.2.3.4, 10.0.0.1" })), "1.2.3.4");
    assert.equal(cleClient(new Headers()), "inconnu");
  });
});
