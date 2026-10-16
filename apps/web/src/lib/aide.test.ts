import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { erreurAide, lireReponse } from "./aide.ts";

describe("demande d'aide", () => {
  it("accepte un corrigé et une question numérotée", () => {
    assert.equal(erreurAide("corrige", "Pourquoi ?", ""), null);
    assert.equal(erreurAide("question", "Je bloque.", "2a"), null);
    assert.equal(erreurAide("copie", "Pourquoi ?", ""), "Choisissez le corrigé ou une question du sujet.");
    assert.equal(erreurAide("question", "   ", "1"), "La question est vide.");
    assert.match(erreurAide("question", "x".repeat(2001), "") ?? "", /trop longue/);
    assert.match(erreurAide("corrige", "Pourquoi ?", "I.2") ?? "", /numéro/);
  });

  it("affiche un identifiant OpenRouter, gratuit ou payant", () => {
    assert.deepEqual(lireReponse({ reponse: "Le rang.", modele: "google/gemma-4-31b-it:free" }), {
      reponse: "Le rang.",
      modele: "google/gemma-4-31b-it:free",
    });
    assert.deepEqual(lireReponse({ reponse: "payant", modele: "openai/gpt-4o" }), {
      reponse: "payant",
      modele: "openai/gpt-4o",
    });
    assert.equal(lireReponse({ reponse: "x", modele: "pas-de-slash" }), null);
    assert.equal(lireReponse({ reponse: "x", modele: "openai/gpt 4" }), null);
    assert.equal(lireReponse({ reponse: " ", modele: "a:free" }), null);
    assert.equal(lireReponse(null), null);
  });
});
