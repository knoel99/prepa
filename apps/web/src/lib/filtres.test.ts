import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  anneePourListe,
  anneeRetenue,
  lireFiltres,
  optionsFiltres,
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
