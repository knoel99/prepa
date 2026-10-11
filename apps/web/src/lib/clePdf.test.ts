import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { clePdfAnnale, hrefPdfAnnale, reecrireClePlate } from "./clePdf.ts";

const CCINP = { concours: "CCINP", filiere: "MP", matiere: "Physique", annee: 2026 };
const CANON_CCINP = "annales/ccinp/mp/physique/2026/sujet.pdf";
const PLATE = /^\/api\/catalog\/documents\/annales\/[^/]+\/(sujet|rapport)\.pdf$/;

describe("adresse du PDF d'annale", () => {
  it("construit le chemin à barres pour CCINP MP Physique 2026", () => {
    assert.equal(clePdfAnnale(null, CCINP, "sujet"), CANON_CCINP);
    assert.equal(clePdfAnnale(undefined, CCINP, "sujet"), CANON_CCINP);
    assert.equal(clePdfAnnale("", CCINP, "sujet"), CANON_CCINP);
    const href = hrefPdfAnnale(null, CCINP, "sujet");
    assert.equal(href, `/api/catalog/documents/${CANON_CCINP}`);
    assert.equal(PLATE.test(href), false);
    assert.equal(href.includes("ccinp_mp_physique_2026"), false);
  });

  it("réécrit l'ancienne clé à tirets bas, y compris une liste de filières", () => {
    assert.equal(reecrireClePlate(`annales/ccinp_mp_physique_2026/sujet.pdf`), CANON_CCINP);
    assert.equal(
      clePdfAnnale("annales/ccinp_mp_physique_2026/sujet.pdf", CCINP, "sujet"),
      CANON_CCINP,
    );
    const partagee = {
      concours: "X-ENS",
      filiere: "PC",
      matiere: "Informatique B",
      annee: 2024,
    };
    assert.equal(
      clePdfAnnale("annales/x-ens_mp-pc-psi_informatique-b_2024/sujet.pdf", partagee, "sujet"),
      "annales/x-ens/mp/informatique-b/2024/sujet.pdf",
    );
  });

  it("garde la clé hiérarchique déjà stockée, même sous une autre filière", () => {
    const cle = "annales/ccinp/mp/francais-philosophie/2026/sujet.pdf";
    const tsi = {
      concours: "CCINP",
      filiere: "TSI",
      matiere: "français-philosophie",
      annee: 2026,
    };
    assert.equal(clePdfAnnale(cle, tsi, "sujet"), cle);
    assert.equal(
      hrefPdfAnnale(null, { concours: "X-ENS", filiere: "MP", matiere: "Maths A", annee: 2024 }, "rapport"),
      "/api/catalog/documents/annales/x-ens/mp/maths-a/2024/rapport.pdf",
    );
  });

  it("aucune identité du jeu ne produit le chemin à tirets bas", () => {
    const jeu = [
      CCINP,
      { concours: "X-ENS", filiere: "MP", matiere: "Maths A", annee: 2024 },
      { concours: "Centrale-Supélec", filiere: "MP", matiere: "Chimie générale", annee: 2025 },
      { concours: "X-ENS", filiere: "PSI", matiere: "Informatique B", annee: 2024 },
    ];
    for (const identite of jeu) {
      for (const role of ["sujet", "rapport"] as const) {
        const href = hrefPdfAnnale(null, identite, role);
        assert.equal(PLATE.test(href), false, href);
        assert.match(href, /\/annales\/[^/]+\/[^/]+\/[^/]+\/\d{4}\/(sujet|rapport)\.pdf$/);
      }
    }
  });
});
