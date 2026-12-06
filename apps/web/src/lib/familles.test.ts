import assert from "node:assert/strict";
import { describe, it } from "node:test";

import fc from "fast-check";

import { FAMILLES, familleBanque, libelleFamille, lireFamille } from "./banques.ts";
import {
  banqueSeule,
  etatBanque,
  effacerFiltres,
  etatFamille,
  hrefFiltres,
  lireFiltres,
  validerPanneau,
  type EtatFiltres,
} from "./filtres.ts";
import { filtrer, type FicheInstantane } from "./recherche.ts";

function etatVide(): EtatFiltres {
  return {
    concours: [],
    filiere: [],
    matiere: [],
    annees: [],
    q: "",
    corrige: false,
  };
}

const INGENIEURS = [
  "X-ENS",
  "x",
  "ENS",
  "Mines-Ponts",
  "centrale-supelec",
  "Centrale-Supélec",
  "CCINP",
  "e3a-Polytech",
  "Banque PT",
  "banque-pt",
  "ATS",
  "G2E",
  "Agro-Véto",
  "agro-veto",
];
const COMMERCE = ["HEC", "hec", "BCE", "bce", "ECRICOME", "ecricome"];

describe("familles de concours", () => {
  it("range chaque banque actuelle dans sa famille, quelle que soit la graphie", () => {
    for (const banque of INGENIEURS)
      assert.equal(familleBanque(banque), "ingenieurs", banque);
    for (const banque of COMMERCE)
      assert.equal(familleBanque(banque), "commerce", banque);
    assert.equal(familleBanque("Attaché principal territorial"), "fonction-publique");
    assert.equal(familleBanque("Banque inconnue"), undefined);
  });

  it("donne les familles du catalogue, dans l'ordre", () => {
    assert.deepEqual(
      FAMILLES.map((famille) => famille.libelle),
      [
        "Ingénieurs",
        "Commerce",
        "Enseignement",
        "Fonction publique",
        "Lettres et sciences sociales",
        "Post-bac et lycée",
        "Bac et examens scolaires",
        "Certifications",
        "Diplômes professionnels",
        "Arts et culture",
        "Compétitions scolaires",
      ],
    );
    assert.equal(libelleFamille("fonction-publique"), "Fonction publique");
    assert.equal(lireFamille("Commerce"), "commerce");
    assert.equal(lireFamille("inconnue"), undefined);
    assert.equal(lireFamille(undefined), undefined);
  });
});

function fiche(concours: string, annee = 2025): FicheInstantane {
  return {
    slug: `${concours}_${annee}`.toLowerCase(),
    concours,
    filiere: "MP",
    filiere_libelle: "MP",
    matiere: "maths",
    matiere_libelle: "Maths",
    annee,
    sujet: true,
    rapport: false,
    corrige_brut: false,
    corrige_guide: false,
    copie_ia: false,
  };
}

describe("filtre catégorie et session", () => {
  it("lit la famille d'adresse et la réécrit en tête", () => {
    const etat = lireFiltres({ famille: "commerce", filiere: "ECG" });
    assert.equal(etat.famille, "commerce");
    assert.equal(hrefFiltres(etat), "/epreuves?famille=commerce&filiere=ECG");
    assert.equal(lireFiltres({ famille: "nimporte" }).famille, undefined);
    assert.equal(hrefFiltres(lireFiltres({ famille: "nimporte" })), "/epreuves");
  });

  it("une famille garde ses banques, toutes sessions : BCE 2025 reste visible", () => {
    const fiches = [fiche("BCE"), fiche("HEC", 2026), fiche("x", 2026)];
    const commerce: EtatFiltres = { ...etatVide(), famille: "commerce" };
    assert.deepEqual(filtrer(fiches, commerce).map((f) => f.concours), ["BCE", "HEC"]);
    const hec2025 = etatBanque(etatFamille({ ...etatVide(), annees: ["2025"] }, "commerce"), "HEC");
    assert.deepEqual(filtrer(fiches, hec2025), []);
    assert.deepEqual(hec2025.annees, ["2025"]);
  });

  it("famille et banque se croisent ; une banque hors famille ne donne rien", () => {
    const fiches = [fiche("HEC"), fiche("X-ENS")];
    assert.deepEqual(filtrer(fiches, { ...etatVide(), famille: "commerce", concours: ["HEC", "X-ENS"] }).length, 1);
    assert.deepEqual(filtrer(fiches, { ...etatVide(), famille: "commerce", concours: ["X-ENS"] }), []);
  });

  it("le lien de famille retire la filière précédente et garde recherche et corrigé", () => {
    const etat: EtatFiltres = {
      concours: ["X-ENS"],
      filiere: ["MP"],
      matiere: ["Maths A"],
      annees: ["2024"],
      q: "suites",
      corrige: true,
    };
    const suivant = etatFamille(etat, "ingenieurs");
    assert.deepEqual(suivant, { ...etatVide(), famille: "ingenieurs", annees: ["2024"], q: "suites", corrige: true });
    assert.equal(etatFamille(suivant, undefined).famille, undefined);
    assert.equal(hrefFiltres(etatFamille(etatVide(), undefined)), "/epreuves");
    // « Effacer » retire aussi la catégorie et conserve la recherche.
    assert.deepEqual(effacerFiltres({ ...suivant, concours: ["X-ENS"] }), { ...etatVide(), q: "suites" });
  });

  it("propriété : avec une famille, toute fiche retenue en fait partie", () => {
    const fiches = [...INGENIEURS, ...COMMERCE, "Inconnue"].map((c) => fiche(c));
    fc.assert(
      fc.property(fc.constantFrom(...FAMILLES.map((famille) => famille.id)), fc.subarray(fiches), (famille, lot) =>
        filtrer(lot, { ...etatVide(), famille }).every((f) => familleBanque(f.concours) === famille),
      ),
    );
  });
});

describe("badges de banque (deuxième niveau)", () => {
  it("passer de BEL à INSP par badge retire AL et sa matière", () => {
    const avant = { ...etatVide(), concours: ["BEL"], filiere: ["AL"], matiere: ["Philosophie"], annees: ["2025"] };
    const apres = etatBanque(avant, "INSP");
    assert.deepEqual(apres.concours, ["INSP"]);
    assert.deepEqual(apres.filiere, []);
    assert.deepEqual(apres.matiere, []);
    assert.deepEqual(apres.annees, ["2025"]);
    // Par le panneau, le menu ne propose que les banques compatibles avec AL : on garde AL.
    assert.deepEqual(validerPanneau(avant, "concours", ["bel"]).filiere, ["AL"]);
  });

  it("un badge garde la seule banque, le badge actif la retire", () => {
    const base = { ...etatVide(), famille: "ingenieurs" as const, filiere: ["MP"], matiere: ["maths-a"] };
    const choisi = etatBanque(base, "X-ENS");
    assert.deepEqual(choisi.concours, ["X-ENS"]);
    assert.deepEqual(choisi.matiere, []);
    assert.deepEqual(choisi.filiere, []);
    assert.equal(choisi.famille, "ingenieurs");
    assert.equal(banqueSeule(choisi), "X-ENS");
    // Autre graphie de la même banque : le badge actif se retire.
    assert.deepEqual(etatBanque(choisi, "x").concours, []);
    assert.equal(banqueSeule({ concours: ["X-ENS", "CCINP"] }), null);
  });
});
