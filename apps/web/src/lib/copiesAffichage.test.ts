import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  corrigeOuvert,
  corrigeParDefaut,
  hrefCorrige,
  libelleCorrige,
} from "./copiesAffichage.ts";


describe("affichage des copies commentées", () => {
  it("?corrige=<stem> ouvre ce corrigé ; sinon le premier, jamais aucun", () => {
    const trois = [{ variante: "haiku" }, { variante: "opus" }, { variante: "sonnet" }];
    assert.equal(corrigeOuvert([{ variante: "opus" }], undefined), "opus");
    assert.equal(corrigeOuvert(trois, undefined), "haiku");
    assert.equal(corrigeOuvert(trois, "sonnet"), "sonnet");
    assert.equal(corrigeOuvert(trois, "absente"), "haiku");
    assert.equal(corrigeOuvert([], "opus"), null);
  });

  it("par défaut, le plus récent quand les noms portent une date", () => {
    assert.equal(
      corrigeParDefaut([{ variante: "claude-2026-03-01" }, { variante: "claude-20261005" }, { variante: "opus" }]),
      "claude-20261005",
    );
    assert.equal(corrigeParDefaut([{ variante: "opus" }, { variante: "sonnet-2025-12-31" }]), "sonnet-2025-12-31");
    // Pas de date : ordre de l'API.
    assert.equal(corrigeParDefaut([{ variante: "claude-code" }, { variante: "opus" }]), "claude-code");
    // `maths-1`, `v2` : pas des dates.
    assert.equal(corrigeParDefaut([{ variante: "a" }, { variante: "maths-1" }, { variante: "v2" }]), "a");
  });

  it("l'adresse d'un corrigé garde doc=copie", () => {
    assert.equal(hrefCorrige("x_mp_maths-b_2026", "opus"), "/epreuves/x_mp_maths-b_2026?doc=copie&corrige=opus");
    assert.equal(hrefCorrige("s", "a b/c"), "/epreuves/s?doc=copie&corrige=a%20b%2Fc");
  });

  it("ne montre ni la source ni l'auteur dans le sélecteur", () => {
    assert.equal(libelleCorrige("", 0, 2), "Corrigé 1");
    assert.equal(libelleCorrige("opus", 1, 3, ["opus", "claude-opus-4-8"]), "Corrigé 2");
    assert.equal(libelleCorrige("opus-latex", 0, 2, ["opus"]), "Corrigé 1");
    assert.equal(libelleCorrige("copie IA", 0, 1), "Corrigé");
    assert.equal(libelleCorrige("cours", 0, 2, ["opus"]), "cours");
  });
});
