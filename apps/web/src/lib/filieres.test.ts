import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { filieresAffichees, libelleFiliere, partiesSimples } from "./filieres.ts";
import { titreEpreuve } from "./seo.ts";

describe("graphie des filières", () => {
  it("affiche chaque sigle en majuscules, quelle que soit la casse stockée", () => {
    const attendus: Record<string, string> = {
      mp: "MP",
      MP: "MP",
      mpi: "MPI",
      pc: "PC",
      psi: "PSI",
      pt: "PT",
      tsi: "TSI",
      tpc: "TPC",
      tb: "TB",
      ats: "ATS",
      bcpst: "BCPST",
      ecg: "ECG",
    };
    for (const [stocke, affiche] of Object.entries(attendus)) {
      assert.equal(libelleFiliere(stocke), affiche);
      assert.equal(libelleFiliere(` ${stocke.toLocaleLowerCase("fr")} `), affiche);
    }
  });

  it("affiche les listes comme des filières simples, une par sigle", () => {
    assert.equal(libelleFiliere("mp-mpi"), "MP-MPI");
    assert.equal(libelleFiliere("MP-PC-PSI"), "MP-PC-PSI");
    assert.deepEqual(partiesSimples("mp-mpi"), ["MP", "MPI"]);
    assert.deepEqual(partiesSimples("MP-PC-PSI"), ["MP", "PC", "PSI"]);
    assert.deepEqual(partiesSimples("mp-mpi-pc-psi-tpc-tsi"), [
      "MP",
      "MPI",
      "PC",
      "PSI",
      "TPC",
      "TSI",
    ]);
    assert.equal(partiesSimples("mp"), null);
    assert.equal(partiesSimples("mp-info"), null);
    const liste = filieresAffichees([
      "mp",
      "MP",
      "mpi",
      "mp-mpi",
      "mp-pc-psi",
      "mp-mpi-pc-psi",
      "mp-mpi-pc-psi-tpc-tsi",
      "pc",
      "psi",
      "pt",
      "tsi",
      "tpc",
      "tb",
      "ats",
      "bcpst",
      "ecg",
    ]);
    assert.deepEqual(liste, [
      "ATS",
      "BCPST",
      "ECG",
      "MP",
      "MPI",
      "PC",
      "PSI",
      "PT",
      "TB",
      "TPC",
      "TSI",
    ]);
    assert.equal(liste.includes("MP-MPI"), false);
    assert.equal(liste.includes("X-ENS"), false);
  });

  it("ne met en capitales qu'un sigle, pas une filière écrite en toutes lettres", () => {
    assert.equal(libelleFiliere("Inspecteur externe"), "Inspecteur externe");
    assert.equal(libelleFiliere("Contrôleur externe surveillance"), "Contrôleur externe surveillance");
    assert.equal(libelleFiliere("Terminale"), "Terminale");
    assert.equal(libelleFiliere("lv1"), "LV1");
    assert.equal(libelleFiliere("mp-info"), "MP-INFO");
  });

  it("ne traite pas X-ENS comme une filière dans le titre affiché", () => {
    assert.equal(
      titreEpreuve({ concours: "x-ens", filiere: "mp", matiere: "Maths A", annee: 2026 }),
      "X-ENS MP Maths A 2026",
    );
    assert.equal(
      titreEpreuve({ concours: "X-ENS", filiere: "mp-pc-psi", matiere: "anglais", annee: 2026 }),
      "X-ENS MP-PC-PSI Anglais 2026",
    );
  });
});

describe("filières des écoles de commerce", () => {
  it("lit ECT comme un sigle, seul ou dans la liste ECG-ECT", () => {
    assert.equal(libelleFiliere("ect"), "ECT");
    assert.deepEqual(partiesSimples("ecg-ect"), ["ECG", "ECT"]);
  });
});


describe("voies et disciplines des nouveaux concours", () => {
  it("ne découpe pas les disciplines comme des listes CPGE", () => {
    for (const valeur of ["maths-physique", "al-bl", "externe-1a", "auditeurs-maths"]) {
      assert.equal(partiesSimples(valeur), null);
    }
    assert.deepEqual(filieresAffichees(["al", "AL", "bl", "maths", "Physique", "chimie", "1a", "externe", "auditeurs", "lycee"]),
      ["1A", "AL", "Auditeurs", "BL", "Chimie", "Externe", "Lycée", "Maths", "Physique"]);
  });
});
