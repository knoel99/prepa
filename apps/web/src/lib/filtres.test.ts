import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  anneePourListe,
  anneeRetenue,
  etatDesFiltres,
  filtrerCatalogue,
  hrefFiltres,
  lireFiltres,
  optionsFiltres,
  plusieursValeurs,
  retirerTag,
  serialiserFiltres,
  tagsActifs,
  toutSupprimer,
  validerPanneau,
  type EtatFiltres,
} from "./filtres.ts";
import type { EpreuveList } from "./types.ts";

function epreuve(annee: number): EpreuveList {
  return {
    slug: `x-ens_mp_maths-a_${annee}`,
    concours: "X-ENS",
    filiere: "MP",
    matiere: "Maths A",
    annee,
    has_sujet: true,
    has_rapport: false,
    has_sujet_markdown: false,
    has_rapport_markdown: false,
    has_sujet_pdf: false,
    has_rapport_pdf: false,
    has_copie_markdown: false,
    has_copie_pdf: false,
    copies_commentees: [],
    nb_copies: 0,
    has_corrige: false,
    sujet_url: null,
    rapport_url: null,
  };
}

/** Maths A, 2010 à 2026 : le catalogue décrit par l'accueil sans query. */
function catalogueMathsA(): EpreuveList[] {
  const epreuves: EpreuveList[] = [];
  for (let annee = 2010; annee <= 2026; annee += 1) epreuves.push(epreuve(annee));
  return epreuves;
}

describe("année par défaut de l'accueil", () => {
  it("sans filtre d'année, ne retient que 2026", () => {
    const options = optionsFiltres(catalogueMathsA());
    assert.deepEqual(options.annees[0], 2026);
    assert.equal(options.annees.length, 17);
    const lecture = lireFiltres({});
    assert.equal(lecture.annee, "");
    assert.equal(lecture.anneeInvalide, false);
    assert.equal(anneePourListe(lecture.annee, lecture.anneeInvalide, options.annees), "2026");
    assert.equal(anneeRetenue(lecture.annee, options.annees), "2026");
  });

  it("respecte une autre année choisie, même hors ordre d'affichage", () => {
    const lecture = lireFiltres({ annee: "2014" });
    assert.equal(anneePourListe(lecture.annee, lecture.anneeInvalide, [2010, 2026, 2014]), "2014");
    assert.equal(anneeRetenue(lecture.annee, [2010, 2026, 2014]), "2014");
  });

  it("réinitialiser revient à l'année la plus récente", () => {
    const apres = lireFiltres({});
    assert.equal(anneePourListe(apres.annee, apres.anneeInvalide, [2010, 2026, 2018]), "2026");
  });

  it("catalogue vide : aucun filtre d'année", () => {
    const lecture = lireFiltres({});
    const options = optionsFiltres([]);
    assert.deepEqual(options.annees, []);
    assert.equal(anneePourListe(lecture.annee, lecture.anneeInvalide, options.annees), undefined);
    assert.equal(anneeRetenue(lecture.annee, options.annees), "");
  });

  it("une année illisible ne retombe pas sur la plus récente", () => {
    const lecture = lireFiltres({ annee: "20" });
    assert.equal(lecture.anneeInvalide, true);
    assert.equal(anneePourListe(lecture.annee, lecture.anneeInvalide, [2026, 2010]), undefined);
    assert.equal(anneeRetenue(lecture.annee, [2026, 2010]), "20");
  });
});

const CLES_URL = ["concours", "filiere", "matiere", "annee", "q", "corrige"];

function etatVide(): EtatFiltres {
  return { concours: [], filiere: [], matiere: [], annees: [], q: "", corrige: false };
}

function fiche(
  concours: string,
  filiere: string,
  matiere: string,
  annee: number,
  corrige = false,
): EpreuveList {
  return {
    ...epreuve(annee),
    slug: `${concours}-${filiere}-${matiere}-${annee}`,
    concours,
    filiere,
    matiere,
    has_corrige: corrige,
  };
}

describe("filtres à plusieurs valeurs", () => {
  it("lit toutes les valeurs répétées d'une même clé", () => {
    const etat: EtatFiltres = {
      concours: ["X-ENS", "Centrale"],
      filiere: [],
      matiere: [],
      annees: ["2024", "2023"],
      q: "",
      corrige: false,
    };
    const serie = serialiserFiltres(etat);
    const params = new URLSearchParams(serie);
    assert.deepEqual(params.getAll("annee"), ["2024", "2023"]);
    assert.deepEqual(params.getAll("concours"), ["X-ENS", "Centrale"]);
    assert.equal(serie.includes(","), false);
    for (const cle of new Set(params.keys())) assert.ok(CLES_URL.includes(cle));

    const lecture = lireFiltres({
      annee: params.getAll("annee"),
      concours: params.getAll("concours"),
    });
    assert.deepEqual(lecture.annees, ["2024", "2023"]);
    assert.deepEqual(lecture.concours, ["X-ENS", "Centrale"]);
    assert.equal(lecture.annee, "2024");
    assert.equal(lecture.api.annee, undefined);
    assert.equal(lecture.api.concours, undefined);
    assert.equal(plusieursValeurs(lecture), true);

    const une = lireFiltres({ annee: "2022", concours: "X-ENS", q: "maths", corrige: "1" });
    assert.deepEqual(une.annees, ["2022"]);
    assert.equal(une.api.annee, "2022");
    assert.equal(une.api.concours, "X-ENS");
    assert.equal(une.api.q, "maths");
    assert.equal(une.api.corrige, "1");
    assert.equal(plusieursValeurs(une), false);
  });

  it("une croix retire un tag, sans valider le panneau", () => {
    const annees = [2026, 2024, 2023, 2010];
    const etat: EtatFiltres = {
      concours: ["X-ENS", "Centrale"],
      filiere: ["MP"],
      matiere: [],
      annees: ["2024", "2023"],
      q: "Fourier",
      corrige: true,
    };
    const tags = tagsActifs(etat, annees);
    const annee2023 = tags.find((tag) => tag.cle === "annee" && tag.valeur === "2023");
    const centrale = tags.find((tag) => tag.cle === "concours" && tag.valeur === "Centrale");
    const recherche = tags.find((tag) => tag.cle === "q");
    const corrige = tags.find((tag) => tag.cle === "corrige");
    assert.ok(annee2023);
    assert.ok(centrale);
    assert.ok(recherche);
    assert.ok(corrige);
    assert.equal(corrige.libelle.toLocaleLowerCase("fr").includes("corrig"), false);

    const sansAnnee = retirerTag(etat, annee2023);
    assert.deepEqual(sansAnnee.annees, ["2024"]);
    assert.equal(
      tagsActifs(sansAnnee, annees).some((tag) => tag.cle === "annee" && tag.valeur === "2023"),
      false,
    );
    assert.deepEqual(retirerTag(etat, centrale).concours, ["X-ENS"]);
    assert.equal(retirerTag(etat, recherche).q, "");
    assert.equal(
      tagsActifs(retirerTag(etat, recherche), annees).some((tag) => tag.cle === "q"),
      false,
    );
    assert.equal(retirerTag(etat, corrige).corrige, false);
    assert.equal(
      tagsActifs(retirerTag(etat, corrige), annees).some((tag) => tag.cle === "corrige"),
      false,
    );

    const derniere = retirerTag({ ...etatVide(), annees: ["2014"] }, { cle: "annee", valeur: "2014" });
    assert.deepEqual(derniere.annees, []);
    assert.equal(anneePourListe("", derniere.annees.length > 0, annees), "2026");
    assert.deepEqual(tagsActifs(derniere, annees), []);
  });

  it("valider un panneau vide retire ses tags, l'année revient au défaut", () => {
    const annees = [2026, 2014, 2010];
    const etat: EtatFiltres = { ...etatVide(), concours: ["X-ENS"], annees: ["2014", "2010"] };
    assert.deepEqual(validerPanneau(etat, "concours", [], annees).concours, []);
    const sansAnnee = validerPanneau(etat, "annee", [], annees);
    assert.deepEqual(sansAnnee.annees, []);
    assert.equal(anneePourListe("", false, annees), "2026");
    assert.deepEqual(
      tagsActifs(validerPanneau(etat, "annee", ["2026"], annees), annees).filter(
        (tag) => tag.cle === "annee",
      ),
      [],
    );
  });

  it("tout supprimer ne se confond pas avec l'accueil sans année", () => {
    const catalogue = catalogueMathsA();
    const options = optionsFiltres(catalogue);
    const accueil = lireFiltres({});
    const etatAccueil = etatDesFiltres(accueil);
    assert.equal(anneePourListe(accueil.annee, accueil.anneeInvalide, options.annees), "2026");
    assert.equal(plusieursValeurs(accueil), false);
    assert.equal(hrefFiltres(etatAccueil), "/");
    assert.deepEqual(tagsActifs(etatAccueil, options.annees), []);
    assert.deepEqual(
      filtrerCatalogue(catalogue, etatAccueil, options.annees).map((ep) => ep.annee),
      [2026],
    );

    const tout = toutSupprimer(options.annees);
    const relu = lireFiltres({ annee: tout.annees });
    assert.equal(plusieursValeurs(relu), true);
    assert.deepEqual(relu.annees, options.annees.map(String));
    assert.equal(tout.q, "");
    assert.equal(tout.corrige, false);
    assert.deepEqual(tout.concours, []);
    assert.deepEqual(tagsActifs(tout, options.annees), []);
    assert.notEqual(hrefFiltres(tout), "/");
    assert.deepEqual(
      filtrerCatalogue(catalogue, tout, options.annees).map((ep) => ep.annee),
      catalogue.map((ep) => ep.annee),
    );

    const avant: EtatFiltres = {
      ...etatVide(),
      concours: ["X-ENS"],
      annees: ["2024"],
      q: "Fourier",
      corrige: true,
    };
    assert.ok(tagsActifs(avant, options.annees).length >= 3);
    assert.deepEqual(tagsActifs(toutSupprimer(options.annees), options.annees), []);
  });

  it("intersecte les filtres et unit les valeurs d'un même filtre", () => {
    const epreuves = [
      fiche("X-ENS", "MP", "Maths A", 2026),
      fiche("X-ENS", "MP", "Maths A", 2024, true),
      fiche("X-ENS", "MP", "Maths B", 2024),
      fiche("Centrale", "MP", "Maths A", 2024),
      fiche("X-ENS", "PC", "Maths A", 2024),
      fiche("X-ENS", "MP", "Maths A", 2023),
    ];
    const etat: EtatFiltres = {
      concours: ["X-ENS", "Centrale"],
      filiere: ["MP"],
      matiere: ["Maths A"],
      annees: ["2024", "2023"],
      q: "",
      corrige: false,
    };
    assert.deepEqual(
      filtrerCatalogue(epreuves, etat, [2026, 2024, 2023]).map((ep) => ep.slug).sort(),
      ["Centrale-MP-Maths A-2024", "X-ENS-MP-Maths A-2023", "X-ENS-MP-Maths A-2024"].sort(),
    );
    assert.deepEqual(
      filtrerCatalogue(epreuves, { ...etat, corrige: true }, [2026, 2024, 2023]).map((ep) => ep.slug),
      ["X-ENS-MP-Maths A-2024"],
    );
    assert.deepEqual(
      filtrerCatalogue(epreuves, { ...etat, q: "Centrale" }, [2026, 2024, 2023]).map((ep) => ep.slug),
      ["Centrale-MP-Maths A-2024"],
    );
  });
});
