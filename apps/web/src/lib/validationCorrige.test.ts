import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import {
  TEXTE_BADGE_VALIDATION,
  appliquerValidations,
  lignesValidation,
  texteBadgeValidation,
} from "./validationCorrige.ts";

const corrige = {
  id: 7,
  avec_rapport_jury: true as const,
  validation: null,
};
const copieIa = {
  id: 8,
  avec_rapport_jury: false as const,
  validation: { validee_le: "2026-10-05T12:00:00Z" },
};

describe("badge de validation", () => {
  it("n'affiche rien sans validation", () => {
    assert.equal(texteBadgeValidation(null), null);
    assert.equal(texteBadgeValidation(undefined), null);
    assert.equal(texteBadgeValidation({ validee_le: "  " }), null);
    assert.deepEqual(lignesValidation([corrige], null), []);
    assert.deepEqual(lignesValidation([corrige], "etudiant"), []);
    assert.deepEqual(lignesValidation([copieIa], "verifie"), []);
  });

  it("affiche Validé, et seulement l'action au rôle vérifié", () => {
    const valide = { ...corrige, validation: { validee_le: "2026-10-05T12:00:00Z" } };
    assert.equal(texteBadgeValidation(valide.validation), "Validé");
    assert.equal(TEXTE_BADGE_VALIDATION.includes("IA"), false);
    assert.deepEqual(lignesValidation([valide], null), [
      { id: 7, badge: "Validé", action: null },
    ]);
    assert.deepEqual(lignesValidation([valide, copieIa], "verifie"), [
      { id: 7, badge: "Validé", action: "annuler" },
    ]);
    assert.deepEqual(lignesValidation([corrige], "verifie"), [
      { id: 7, badge: null, action: "valider" },
    ]);
  });

  it("la liste fraîche retire un badge annulé", () => {
    const [ligne] = appliquerValidations(
      [{ id: 7, validation: { validee_le: "ancienne" } }],
      [],
    );
    assert.equal(ligne?.validation, null);
    const [actif] = appliquerValidations([{ id: 7 }], [{ copie_id: 7, validee_le: "2026-10-05T12:00:00Z" }]);
    assert.equal(actif?.validation?.validee_le, "2026-10-05T12:00:00Z");
  });

  it("le composant ne nomme pas de relecteur et n'écrit pas IA", () => {
    const source = readFileSync(new URL("../components/ValidationCorrige.tsx", import.meta.url), "utf8");
    // Mot entier : « avec_rapport_jury » est un champ, pas une phrase de relecture.
    assert.equal(/\bIA\b/.test(source), false);
    assert.equal(/\benseignant\b/.test(source), false);
    assert.equal(/\brelecteur\b/.test(source), false);
    assert.equal(/\bjury\b/.test(source), false);
  });
});
