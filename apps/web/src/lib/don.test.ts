import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { lienDonValide } from "./don.ts";

describe("lien de don", () => {
  it("accepte un lien de paiement Stripe", () => {
    assert.equal(lienDonValide("https://buy.stripe.com/test_abc123"), "https://buy.stripe.com/test_abc123");
    assert.equal(lienDonValide(" https://donate.stripe.com/abc "), "https://donate.stripe.com/abc");
  });

  it("ignore tout le reste", () => {
    for (const brut of [
      undefined,
      null,
      "",
      "   ",
      "pas une url",
      "http://buy.stripe.com/abc",
      "https://buy.stripe.com/",
      "https://buy.stripe.com",
      "https://stripe.com/abc",
      "https://buy.stripe.com.exemple.fr/abc",
      "https://exemple.fr/?https://buy.stripe.com/abc",
      "https://user@buy.stripe.com/abc",
      "https://buy.stripe.com:8443/abc",
      "javascript:alert(1)",
    ]) {
      assert.equal(lienDonValide(brut), null, String(brut));
    }
  });
});
