import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { donsStripe, lienDonValide, sommeDons } from "./don.ts";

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

describe("total des dons Stripe", () => {
  const session = (montant: number, autre: Partial<Parameters<typeof sommeDons>[0][number]> = {}) => ({
    amount_total: montant, currency: "eur", payment_status: "paid", payment_link: "plink_1", ...autre,
  });

  it("additionne les dons payés par le lien, en euros", () => {
    assert.equal(sommeDons([session(1000), session(550)]), 15.5);
  });

  it("ignore les paiements hors lien, impayés ou dans une autre devise", () => {
    assert.equal(sommeDons([
      session(1000, { payment_link: null }),
      session(1000, { payment_status: "unpaid" }),
      session(1000, { currency: "usd" }),
      session(500),
    ]), 5);
  });

  it("sans clé, rend la main au total recopié", async () => {
    assert.equal(await donsStripe(""), null);
    assert.equal(await donsStripe(undefined), null);
  });
});
