import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { sourceLatexSujet } from "./onglets.ts";

describe("source LaTeX du sujet", () => {
  it("absente : aucun lien", () => {
    assert.equal(sourceLatexSujet({ slug: "ccinp_pc_physique_2026", has_sujet_tex: false }), null);
  });

  it("présente : lien vers annales/<slug>/sujet.tex", () => {
    const lien = sourceLatexSujet({ slug: "ccinp_pc_physique_2026", has_sujet_tex: true });
    assert.equal(lien?.href, "/api/catalog/documents/annales/ccinp_pc_physique_2026/sujet.tex");
    assert.match(lien?.label ?? "", /source LaTeX du sujet/);
  });
});
