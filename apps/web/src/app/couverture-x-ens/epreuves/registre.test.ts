import assert from "node:assert/strict";
import test from "node:test";

import { lireEpreuves } from "./registre.ts";

const entete = [
  "identifiant", "session", "modalité", "concours ou banque", "matière", "couverture GitHub", "site",
  "contrôle positif UTC", "intervention", "modèle", "effort", "vitesse", "sujet", "dossier GitHub", "fiche du site",
];

test("relit les signatures et les intitulés protégés d’un bilan TSV", () => {
  const valeurs = ["s", "2025", "écrit", "ENS", "Arts", "Complet", "Édition vérifiée", "", "Révision",
    "GPT-6.2 Astra", "Ultra", "Non renseignée", "https://exemple.fr/s", "", ""];
  const ligne = valeurs.join("\t");
  const [ancien] = lireEpreuves(entete.join("\t") + "\r\n" + ligne + "\r\n");
  assert.equal(ancien.intervention, "Révision");
  assert.equal(ancien.épreuve, undefined);
  const [nouveau] = lireEpreuves(entete.join("\t") + "\tépreuve\n" + ligne + '\t"Peindre ""Paris""\t(oral)\nA/L"');
  assert.equal(nouveau.épreuve, 'Peindre "Paris"\t(oral)\nA/L');
  assert.equal(nouveau.vitesse, "Non renseignée");
  assert.throws(() => lireEpreuves(entete.join("\t") + "\nchamp unique"));
  assert.throws(() => lireEpreuves(entete.join("\t") + '\n"champ inachevé'));
});
