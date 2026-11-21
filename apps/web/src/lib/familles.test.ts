import assert from "node:assert/strict";
import { describe, it } from "node:test";

import fc from "fast-check";

import {
  FAMILLES,
  banquesDeFamille,
  familleBanque,
  famillesPresentes,
  libelleFamille,
  lireFamille,
} from "./banques.ts";
import {
  banqueSeule,
  concoursEffectifs,
  etatBanque,
  effacerFiltres,
  etatDesFiltres,
  etatFamille,
  hrefFiltres,
  lireFiltres,
  optionsPourFamille,
  parametresCatalogue,
  tagsActifs,
  validerPanneau,
  type EtatFiltres,
  type OptionsFiltres,
} from "./filtres.ts";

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
        "Examens scolaires",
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

  it("une banque n'appartient qu'à une famille, et sa famille la liste", () => {
    for (const { id } of FAMILLES) {
      for (const banque of banquesDeFamille(id))
        assert.equal(familleBanque(banque), id);
    }
    assert.deepEqual(banquesDeFamille("enseignement"), ["Agrégation", "CAPEPS", "CAPES", "CAPET", "CAPLP", "CPE", "CRPE", "PsyEN"]);
    assert.deepEqual(banquesDeFamille("commerce"), ["BCE", "ECRICOME", "HEC"]);
  });

  it("ne propose que les familles qui ont une épreuve publiée", () => {
    assert.deepEqual(famillesPresentes(["X-ENS", "Mines-Ponts"]), [
      "ingenieurs",
    ]);
    assert.deepEqual(famillesPresentes(["HEC", "x"]), [
      "ingenieurs",
      "commerce",
    ]);
    assert.deepEqual(famillesPresentes([]), []);
    assert.deepEqual(famillesPresentes(["Banque inconnue"]), []);
  });
});

describe("filtre catégorie et session", () => {
  it("lit la famille d'adresse et la réécrit en tête", () => {
    const etat = etatDesFiltres(
      lireFiltres({ famille: "commerce", filiere: "ECG" }),
    );
    assert.equal(etat.famille, "commerce");
    assert.equal(hrefFiltres(etat), "/epreuves?famille=commerce&filiere=ECG");
    assert.equal(
      etatDesFiltres(lireFiltres({ famille: "nimporte" })).famille,
      undefined,
    );
    assert.equal(
      hrefFiltres(etatDesFiltres(lireFiltres({ famille: "nimporte" }))),
      "/epreuves",
    );
  });

  it("une famille envoie ses banques et aucune année : BCE 2025 reste visible", () => {
    const commerce: EtatFiltres = { ...etatVide(), famille: "commerce" };
    const params = parametresCatalogue(commerce, 1);
    assert.deepEqual(params?.getAll("concours"), ["BCE", "ECRICOME", "HEC"]);
    assert.equal(params?.has("annee"), false);
    assert.deepEqual(tagsActifs(commerce, [2026, 2025]), []);
  });

  it("une année choisie reste active avec chaque catégorie", () => {
    const accueil = { ...etatVide(), annees: ["2025"] };
    const hec = etatBanque(etatFamille(accueil, "commerce"), "HEC");
    assert.deepEqual(parametresCatalogue(hec, 1)?.getAll("annee"), ["2025"]);
  });

  it("famille et banque se croisent ; une banque hors famille ne donne rien", () => {
    const etat: EtatFiltres = {
      ...etatVide(),
      famille: "commerce",
      concours: ["HEC", "X-ENS"],
    };
    assert.deepEqual(concoursEffectifs(etat), ["HEC"]);
    assert.equal(
      parametresCatalogue({ ...etat, concours: ["X-ENS"] }, 1),
      null,
    );
    assert.deepEqual(
      concoursEffectifs({ ...etatVide(), concours: ["X-ENS"] }),
      ["X-ENS"],
    );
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
    assert.deepEqual(suivant, {
      ...etatVide(),
      famille: "ingenieurs",
      annees: ["2024"],
      q: "suites",
      corrige: true,
    });
    assert.equal(etatFamille(suivant, undefined).famille, undefined);
    assert.equal(hrefFiltres(etatFamille(etatVide(), undefined)), "/epreuves");
    // « Effacer » retire aussi la catégorie et conserve la recherche.
    assert.deepEqual(effacerFiltres({ ...suivant, concours: ["X-ENS"] }), {
      ...etatVide(),
      q: "suites",
    });
  });

  it("le menu Concours ne garde que la famille choisie", () => {
    const options: OptionsFiltres = {
      concours: ["X-ENS", "Mines-Ponts", "HEC"],
      filieres: [],
      matieres: [],
      annees: [2026, 2025],
      avecCorrige: false,
    };
    assert.deepEqual(optionsPourFamille(options, "commerce").concours, ["HEC"]);
    assert.deepEqual(
      optionsPourFamille(options, undefined).concours,
      options.concours,
    );
  });

  it("propriété : avec une famille, toute banque envoyée en fait partie", () => {
    const banques = [...INGENIEURS, ...COMMERCE, "Inconnue"];
    fc.assert(
      fc.property(
        fc.constantFrom(...FAMILLES.map((famille) => famille.id)),
        fc.subarray(banques),
        (famille, concours) => {
          const etat: EtatFiltres = { ...etatVide(), famille, concours };
          const params = parametresCatalogue(etat, 1);
          if (params === null) return concoursEffectifs(etat).length === 0;
          return (
            !params.has("annee") &&
            params.getAll("concours").length > 0 &&
            params
              .getAll("concours")
              .every((valeur) => familleBanque(valeur) === famille)
          );
        },
      ),
    );
  });
});

describe("badges de banque (deuxième niveau)", () => {
  it("passer de BEL à INSP retire AL et sa matière par badge ou par panneau", () => {
    const avant = {
      ...etatVide(), concours: ["BEL"], filiere: ["AL"],
      matiere: ["Philosophie"], annees: ["2025"],
    };
    for (const apres of [etatBanque(avant, "INSP"), validerPanneau(avant, "concours", ["INSP"])]) {
      const params = parametresCatalogue(apres, 1);
      assert.deepEqual(params?.getAll("concours"), ["INSP"]);
      assert.equal(params?.has("filiere"), false);
      assert.equal(params?.has("matiere"), false);
      assert.equal(params?.get("annee"), "2025");
    }
    // Valider les mêmes banques conserve le filtre de filière choisi.
    assert.deepEqual(validerPanneau(avant, "concours", ["bel"]).filiere, ["AL"]);
  });

  it("un badge garde la seule banque, le badge actif la retire", () => {
    const base = {
      ...etatVide(),
      famille: "ingenieurs" as const,
      filiere: ["MP"],
      matiere: ["maths-a"],
    };
    const choisi = etatBanque(base, "X-ENS");
    assert.deepEqual(choisi.concours, ["X-ENS"]);
    assert.deepEqual(choisi.matiere, []);
    assert.deepEqual(choisi.filiere, []);
    assert.equal(choisi.famille, "ingenieurs");
    assert.equal(banqueSeule(choisi), "X-ENS");
    // Autre graphie de la même banque : le badge actif se retire.
    assert.deepEqual(etatBanque(choisi, "x").concours, []);
    assert.equal(banqueSeule({ concours: ["X-ENS", "CCINP"] }), null);
    // Lien GET : l'année 2026 ne s'applique plus d'office avec une banque.
    const lu = lireFiltres(
      Object.fromEntries(
        new URL(hrefFiltres(choisi), "http://s.fr").searchParams,
      ),
    );
    assert.equal(
      parametresCatalogue(etatDesFiltres(lu), 1)?.getAll("annee").length,
      0,
    );
  });
});
