import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { BADGE_IA_NON_VERIFIE, badgeVariante, texteBadgeIa, type ProvenanceCorrige } from "./badgeCorrige.ts";

const IA: ProvenanceCorrige = {
  avec_rapport_jury: true,
  provider: "opus",
  model: "claude-opus-4-8",
  nature: "copie",
};

describe("badge rédigé par IA", () => {
  it("ne nomme ni la source ni l'auteur", () => {
    const texte = texteBadgeIa(IA);
    assert.equal(texte, "Rédigé par IA, non vérifié");
    assert.equal(texte?.includes(IA.provider), false);
    assert.equal(texte?.includes(IA.model), false);
  });

  it("badge toujours un corrigé publié, même sans modèle connu", () => {
    for (const nature of ["corrige_brut", "corrige_guide"] as const) {
      assert.equal(
        texteBadgeIa({ avec_rapport_jury: false, provider: "claude-code", model: "", nature }),
        BADGE_IA_NON_VERIFIE,
      );
    }
  });

  it("ne badge pas une copie qui n'est pas un corrigé", () => {
    assert.equal(texteBadgeIa({ ...IA, avec_rapport_jury: false }), null);
    assert.equal(texteBadgeIa({ ...IA, avec_rapport_jury: false, nature: "copie" }), null);
  });

  it("ne badge pas une ancienne copie humaine", () => {
    assert.equal(texteBadgeIa({ ...IA, provider: "", model: "" }), null);
    assert.equal(texteBadgeIa({ ...IA, provider: "   ", model: IA.model }), null);
    assert.equal(texteBadgeIa({ ...IA, provider: IA.provider, model: "" }), null);
  });

  it("ne déduit pas le badge d'un fichier sans source correspondante", () => {
    assert.equal(badgeVariante("opus", [IA]), BADGE_IA_NON_VERIFIE);
    assert.equal(badgeVariante("cours", [IA]), null);
    assert.equal(badgeVariante("opus", [{ ...IA, avec_rapport_jury: false }]), null);
    assert.equal(badgeVariante(undefined, [IA]), null);
  });
});
