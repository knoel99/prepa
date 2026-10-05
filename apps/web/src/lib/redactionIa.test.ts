import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { DEMANDE_MAX, brouillonDepuis, erreurDemande, messagesRedaction } from "./redactionIa.ts";

describe("demande du chat", () => {
  it("accepte une consigne sur des blocs valides", () => {
    assert.equal(erreurDemande({ blocs: "l12 l15", demande: "  Rédige.  " }), null);
  });

  it("refuse une sélection vide, un id faux ou une demande vide", () => {
    assert.equal(erreurDemande({ blocs: "", demande: "x" }), "Sélectionnez au moins un bloc.");
    assert.equal(erreurDemande({ blocs: "l0", demande: "x" }), "Identifiant de bloc invalide.");
    assert.equal(erreurDemande({ blocs: "l12", demande: "   " }), "La demande est vide.");
    const trop = erreurDemande({ blocs: "l12", demande: "x".repeat(DEMANDE_MAX + 1) });
    assert.equal(trop, `Demande trop longue (${DEMANDE_MAX} caractères au plus).`);
  });
});

describe("messages du chat", () => {
  it("garde le dernier texte écrit par l'IA", () => {
    assert.equal(brouillonDepuis([]), "");
    assert.equal(
      brouillonDepuis([
        { role: "personne", corps: "Rédige." },
        { role: "ia", corps: "Soit f." },
        { role: "personne", corps: "Plus court." },
        { role: "ia", corps: "f continue." },
      ]),
      "f continue.",
    );
    assert.equal(brouillonDepuis([{ role: "personne", corps: "Rédige." }]), "");
  });

  it("lit la réponse de l'API et refuse une forme inattendue", () => {
    assert.deepEqual(messagesRedaction([{ id: 2, role: "ia", corps: "Soit f." }]), [
      { id: 2, role: "ia", corps: "Soit f." },
    ]);
    assert.equal(messagesRedaction(null), null);
    assert.equal(messagesRedaction([{ id: 1, role: "badge", corps: "x" }]), null);
    assert.equal(messagesRedaction([{ id: 1, role: "ia" }]), null);
  });
});
