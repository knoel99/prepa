import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { describe, it } from "node:test";

import {
  creerValeurs,
  ouvrirTransaction,
  scellerTransaction,
  transactionUtilisable,
  type TransactionOauth,
} from "./transaction.ts";

const SECRET = "secret-de-test";

function transaction(partiel: Partial<TransactionOauth> = {}): TransactionOauth {
  return {
    fournisseur: "github",
    state: "etat-fixe",
    nonce: "nonce-fixe",
    verifier: "verificateur",
    redirectUri: "https://exemple.test/compte/oauth/github/retour",
    echeance: Date.now() + 60_000,
    depuis: "connexion",
    ...partiel,
  };
}

describe("transaction oauth", () => {
  it("produit un défi S256 de 43 caractères", () => {
    const valeurs = creerValeurs();
    assert.equal(valeurs.challenge.length, 43);
    assert.equal(createHash("sha256").update(valeurs.verifier).digest("base64url"), valeurs.challenge);
    assert.notEqual(valeurs.state, valeurs.nonce);
  });

  it("refuse un état différent, un délai passé ou un autre fournisseur", () => {
    const tx = transaction();
    assert.equal(transactionUtilisable(tx, "github", tx.state), true);
    assert.equal(transactionUtilisable(tx, "github", "autre"), false);
    assert.equal(transactionUtilisable(tx, "openai", tx.state), false);
    assert.equal(
      transactionUtilisable(transaction({ echeance: Date.now() - 1 }), "github", "etat-fixe"),
      false,
    );
    assert.equal(transactionUtilisable(null, "github", "etat-fixe"), false);
  });

  it("rouvre le sceau et rejette un secret ou un délai faux", async () => {
    const tx = transaction();
    const sceau = await scellerTransaction(tx, SECRET);
    const rouvert = await ouvrirTransaction(sceau, SECRET);
    assert.deepEqual(rouvert, tx);
    assert.equal(await ouvrirTransaction(sceau, "autre-secret"), null);
    const perime = await scellerTransaction(transaction({ echeance: Date.now() - 5 }), SECRET);
    assert.equal(await ouvrirTransaction(perime, SECRET), null);
  });
});
