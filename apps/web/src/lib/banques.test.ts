import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { banquesAffichees, comparerBanques, familleBanque, libelleBanque } from "./banques.ts";

describe("libellé de banque", () => {
  it("affiche toujours X-ENS, sans tenir compte de la casse stockée", () => {
    for (const stocke of ["x", "X", "x-ens", "X-ENS", " x-ens "]) {
      assert.equal(libelleBanque(stocke), "X-ENS");
    }
  });

  it("affiche Mines-Ponts et Centrale-Supélec, et laisse Démo tel quel", () => {
    assert.equal(libelleBanque("mines-ponts"), "Mines-Ponts");
    assert.equal(libelleBanque("centrale-supelec"), "Centrale-Supélec");
    assert.equal(libelleBanque("Centrale-Supélec"), "Centrale-Supélec");
    assert.equal(libelleBanque("Démo"), "Démo");
    assert.equal(libelleBanque("demo"), "Démo");
  });

  it("donne leur graphie officielle aux onze concours du filtre", () => {
    const officiels: Readonly<Record<string, string>> = {
      "X-ENS": "X-ENS",
      "Mines-Ponts": "Mines-Ponts",
      "Centrale-Supélec": "Centrale-Supélec",
      "agro-veto": "Agro-Véto",
      ats: "ATS",
      "banque-pt": "Banque PT",
      ccinp: "CCINP",
      "e3a-polytech": "e3a-Polytech",
      ens: "ENS",
      g2e: "G2E",
      hec: "HEC",
    };
    for (const [stocke, libelle] of Object.entries(officiels)) {
      assert.equal(libelleBanque(stocke), libelle);
    }
    assert.deepEqual(
      banquesAffichees([...Object.keys(officiels), "Démo", "x", "x-ens", "centrale-supelec"]),
      [
        "X-ENS",
        "Mines-Ponts",
        "Centrale-Supélec",
        "Agro-Véto",
        "ATS",
        "Banque PT",
        "CCINP",
        "e3a-Polytech",
        "ENS",
        "G2E",
        "HEC",
        "Démo",
      ],
    );
  });

  it("ordonne X-ENS, Mines-Ponts, Centrale-Supélec, puis le reste, Démo en dernier", () => {
    assert.deepEqual(
      banquesAffichees([
        "ccinp",
        "Démo",
        "centrale-supelec",
        "x",
        "agro-veto",
        "X-ENS",
        "mines-ponts",
        "x-ens",
      ]),
      ["X-ENS", "Mines-Ponts", "Centrale-Supélec", "Agro-Véto", "CCINP", "Démo"],
    );
  });
});

describe("banques des écoles de commerce", () => {
  it("affiche BCE et ECRICOME en capitales, et garde HEC pour les anciennes fiches", () => {
    assert.equal(libelleBanque("bce"), "BCE");
    assert.equal(libelleBanque("BCE"), "BCE");
    assert.equal(libelleBanque("ecricome"), "ECRICOME");
    assert.equal(libelleBanque("hec"), "HEC");
  });
});

describe("résultats gardés en mémoire", () => {
  it("un second appel rend la même chose, quelle que soit la graphie", () => {
    for (const concours of ["X", "x-ens", " CCINP ", "Démo", "__proto__", "inconnu"]) {
      assert.equal(libelleBanque(concours), libelleBanque(concours));
      assert.equal(familleBanque(concours), familleBanque(concours));
    }
    assert.equal(familleBanque("ccinp"), "ingenieurs");
    assert.equal(familleBanque("__proto__"), undefined);
  });

  it("le collateur partagé trie comme localeCompare en français", () => {
    const noms = ["Écoles", "ecole", "Agro-Véto", "agrégation", "ZZZ", "Œuvre", "oeuvre", "École"];
    const attendu = [...noms].sort((a, b) => a.localeCompare(b, "fr"));
    assert.deepEqual([...noms].sort(comparerBanques), attendu);
  });
});
