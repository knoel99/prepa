import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { modePartage } from "./partage.ts";

describe("mode de partage", () => {
  it("ouvre la feuille native seulement sur mobile", () => {
    assert.equal(modePartage(true, true), "natif");
    assert.equal(modePartage(false, true), "presse-papiers");
    assert.equal(modePartage(true, false), "presse-papiers");
  });
});
