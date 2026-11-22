import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { hrefAliasEpreuve } from "./adresseEpreuve.ts";

const ANCIEN = "ccinp_mp-mpi-pc-psi-tpc-tsi_francais-philosophie_2026";
const SIMPLE = "ccinp_mp_francais-philosophie_2026";

describe("ancienne adresse d'une épreuve commune", () => {
  it("envoie le navigateur vers le slug simple", () => {
    assert.equal(hrefAliasEpreuve(ANCIEN, SIMPLE, {}), `/epreuves/${SIMPLE}`);
  });

  it("garde l'onglet, la vue source et le corrigé", () => {
    assert.equal(
      hrefAliasEpreuve(ANCIEN, SIMPLE, { doc: "copie", vue: "source", corrige: "claude-code" }),
      `/epreuves/${SIMPLE}?doc=copie&vue=source&corrige=claude-code`,
    );
    // `?variante=` (ancien nom de `corrige`) n'est plus lu : il tombe.
    assert.equal(
      hrefAliasEpreuve(ANCIEN, SIMPLE, { doc: "copie", vue: "source", variante: "claude-code" }),
      `/epreuves/${SIMPLE}?doc=copie&vue=source`,
    );
  });

  it("conserve le mode guidé demandé à une adresse commune ENS", () => {
    const ancien = "ens_mp-mpi_maths-c_2026";
    const canon = "ens_mp_maths-c_2026";
    for (const mode of ["brut", "guide"]) {
      assert.equal(
        hrefAliasEpreuve(ancien, canon, { doc: "corrige", mode, vue: "source" }),
        `/epreuves/${canon}?doc=corrige&mode=${mode}&vue=source`,
      );
    }
  });

  it("laisse tomber les paramètres des discussions retirées", () => {
    assert.equal(
      hrefAliasEpreuve(ANCIEN, SIMPLE, { doc: "corrige", thread: "42", ancre_question: "q1" }),
      `/epreuves/${SIMPLE}?doc=corrige`,
    );
  });

  it("ne réécrit pas une adresse déjà simple", () => {
    assert.equal(hrefAliasEpreuve(SIMPLE, SIMPLE, { doc: "sujet" }), null);
    assert.equal(hrefAliasEpreuve("x-ens_mp_maths-a_2024", "x-ens_mp_maths-a_2024", {}), null);
  });
});

describe("alias d'identité X / X-ENS", () => {
  const cas: [string, string][] = [
    ["x-ens_mp_maths-b_2025", "x_mp_maths-b_2025"],
    ["x-ens_pc_maths_2025", "x-ens_pc_maths-pc_2025"],
    ["x-ens_pc_physique-a_2025", "x_pc_physique-a_2025"],
  ];

  for (const [ancien, canon] of cas) {
    it(`redirige ${ancien} vers ${canon} en gardant ?doc=`, () => {
      assert.equal(
        hrefAliasEpreuve(ancien, canon, { doc: "copie" }),
        `/epreuves/${canon}?doc=copie`,
      );
    });
  }
});
