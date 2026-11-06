import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { ANCRE_MARKDOWN, corpsAffichable, hoteDocument, liensAffichage } from "./affichageFiche.ts";

const PDF = {
  href: "/api/catalog/documents/annales/x-ens_mp_maths-a_2025/sujet.pdf",
  label: "Ouvrir le PDF du sujet",
};

describe("option Markdown à côté du PDF", () => {
  it("chemin lu : le corps et l'option Markdown, le PDF reste à côté", () => {
    const corps = "Énoncé en Markdown.\n";
    assert.equal(corpsAffichable(corps), corps);
    const liens = liensAffichage(corps, PDF);
    assert.deepEqual(
      liens.map((lien) => lien.kind),
      ["markdown", "pdf"],
    );
    assert.equal(liens[0]?.href, `#${ANCRE_MARKDOWN}`);
    assert.equal(liens[0]?.label, "Markdown");
    assert.equal(liens[0]?.externe, false);
    assert.equal(liens[1]?.href, PDF.href);
    assert.equal(liens[1]?.label, PDF.label);
    assert.equal(
      liens.some((lien) => lien.href.includes("X-Amz-") || lien.href.includes("sujet.md")),
      false,
    );
  });

  it("fichier absent ou illisible : pas d'option Markdown, le PDF reste", () => {
    const liens = liensAffichage(null, PDF);
    assert.deepEqual(
      liens.map((lien) => lien.kind),
      ["pdf"],
    );
    assert.equal(liens[0]?.href, PDF.href);
    assert.equal(corpsAffichable("   "), null);
    assert.deepEqual(
      liensAffichage("  \n", PDF).map((lien) => lien.kind),
      ["pdf"],
    );
  });

  it("ligne sans chemin : pas de bloc Markdown, pas d'erreur", () => {
    assert.deepEqual(liensAffichage(null, null), []);
    assert.equal(corpsAffichable(null), null);
    assert.equal(corpsAffichable(undefined), null);
  });
});

describe("hôte d'un lien externe", () => {
  it("nomme le site réel, sans www, et retombe sur « site externe »", () => {
    assert.equal(hoteDocument("https://www.vmaths.fr/sujets/x2019.pdf"), "vmaths.fr");
    assert.equal(hoteDocument("https://www.ens.psl.eu/rapport.pdf"), "ens.psl.eu");
    assert.equal(hoteDocument("https://bibmath.net/r.pdf"), "bibmath.net");
    assert.equal(hoteDocument("pas une url"), "site externe");
    assert.equal(hoteDocument(""), "site externe");
  });
});

describe("source LaTeX d'un corrigé", () => {
  it("vient après le PDF, en lien externe", () => {
    const latex = { href: "/api/catalog/documents/corriges/s/brut.tex", label: "Source" };
    const liens = liensAffichage("Corps.", PDF, latex);
    assert.deepEqual(
      liens.map((lien) => lien.kind),
      ["markdown", "pdf", "latex"],
    );
    assert.equal(liens[2]?.href, latex.href);
    assert.equal(liens[2]?.externe, true);
  });

  it("absente par défaut", () => {
    assert.deepEqual(
      liensAffichage("Corps.", PDF).map((lien) => lien.kind),
      ["markdown", "pdf"],
    );
  });
});
