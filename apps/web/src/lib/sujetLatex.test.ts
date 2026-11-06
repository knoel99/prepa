import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { sourceLatexSujet } from "./onglets.ts";

describe("source LaTeX du sujet", () => {
  it("absente : aucun lien", () => {
    assert.equal(sourceLatexSujet("ccinp_pc_physique_2026", {}), null);
    assert.equal(
      sourceLatexSujet("ccinp_pc_physique_2026", { sujetTex: false }),
      null,
    );
  });

  it("présente : lien vers annales/<slug>/sujet.tex", () => {
    const lien = sourceLatexSujet("ccinp_pc_physique_2026", {
      sujetTex: true,
      sujetPdf: true,
    });
    assert.equal(
      lien?.href,
      "/api/catalog/documents/annales/ccinp_pc_physique_2026/sujet.tex",
    );
    assert.match(lien?.label ?? "", /source LaTeX du sujet/);
  });
});
