import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { filieresAffichees, libelleFiliere } from "./filieres.ts";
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

  it("garde les listes comme des filières distinctes", () => {
    assert.equal(libelleFiliere("mp-mpi"), "MP-MPI");
    assert.equal(libelleFiliere("MP-PC-PSI"), "MP-PC-PSI");
    assert.equal(libelleFiliere("mp-mpi-pc-psi"), "MP-MPI-PC-PSI");
    assert.equal(libelleFiliere("mp-mpi-pc-psi-tpc-tsi"), "MP-MPI-PC-PSI-TPC-TSI");
    const liste = filieresAffichees([
      "mp",
      "MP",
      "mpi",
      "mp-mpi",
      "mp-pc-psi",
      "mp-mpi-pc-psi",
      "mp-mpi-pc-psi-tpc-tsi",
    ]);
    assert.deepEqual(liste, [
      "MP",
      "MP-MPI",
      "MP-MPI-PC-PSI",
      "MP-MPI-PC-PSI-TPC-TSI",
      "MP-PC-PSI",
      "MPI",
    ]);
    assert.equal(liste.includes("X-ENS"), false);
  });

  it("ne traite pas X-ENS comme une filière dans le titre affiché", () => {
    assert.equal(
      titreEpreuve({ concours: "x-ens", filiere: "mp", matiere: "Maths A", annee: 2026 }),
      "X-ENS MP Maths A 2026",
    );
    assert.equal(
      titreEpreuve({ concours: "X-ENS", filiere: "mp-pc-psi", matiere: "anglais", annee: 2026 }),
      "X-ENS MP-PC-PSI anglais 2026",
    );
  });
});
