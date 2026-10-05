import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { hrefAliasEpreuve } from "./adresseEpreuve.ts";

const ANCIEN = "ccinp_mp-mpi-pc-psi-tpc-tsi_francais-philosophie_2026";
const SIMPLE = "ccinp_mp_francais-philosophie_2026";

describe("ancienne adresse d'une épreuve commune", () => {
  it("envoie le navigateur vers le slug simple", () => {
    assert.equal(hrefAliasEpreuve(ANCIEN, SIMPLE, {}), `/epreuves/${SIMPLE}`);
  });

  it("garde l'onglet, la vue source et la variante", () => {
    assert.equal(
      hrefAliasEpreuve(ANCIEN, SIMPLE, { doc: "copie", vue: "source", variante: "claude-code" }),
      `/epreuves/${SIMPLE}?doc=copie&vue=source&variante=claude-code`,
    );
  });

  it("garde le fil de discussion ouvert", () => {
    assert.equal(
      hrefAliasEpreuve(ANCIEN, SIMPLE, { doc: "discussions", thread: "42" }),
      `/epreuves/${SIMPLE}?doc=discussions&thread=42`,
    );
    assert.equal(
      hrefAliasEpreuve(ANCIEN, SIMPLE, { doc: "discussions", thread: "abc" }),
      `/epreuves/${SIMPLE}?doc=discussions`,
    );
  });

  it("ne réécrit pas une adresse déjà simple", () => {
    assert.equal(hrefAliasEpreuve(SIMPLE, SIMPLE, { doc: "sujet" }), null);
    assert.equal(hrefAliasEpreuve("x-ens_mp_maths-a_2024", "x-ens_mp_maths-a_2024", {}), null);
  });
});
