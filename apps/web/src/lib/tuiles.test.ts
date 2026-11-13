import assert from "node:assert/strict";
import { describe, it } from "node:test";

import fc from "fast-check";

import { lireFiltres } from "./filtres.ts";
import {
  comparerTuiles,
  groupesTuiles,
  lireAccueilVues,
  plusVus,
  tuilesConcours,
  type LigneConcours,
} from "./tuiles.ts";
import type { EpreuveList } from "./types.ts";

function ligne(concours: string, nb_epreuves: number, nb_corrigees: number, nb_vues: number): LigneConcours {
  return { concours, nb_epreuves, nb_corrigees, nb_vues };
}

const BANQUES = [
  "X-ENS",
  "x",
  "ENS",
  "Mines-Ponts",
  "Centrale-Supélec",
  "CCINP",
  "e3a-Polytech",
  "Banque PT",
  "ATS",
  "G2E",
  "Agro-Véto",
  "BCE",
  "ECRICOME",
  "Inconnue",
];

describe("tuiles de concours", () => {
  it("classées par vues, puis corrigées, puis épreuves", () => {
    const tuiles = tuilesConcours([
      ligne("CCINP", 30, 0, 0),
      ligne("X-ENS", 10, 4, 12),
      ligne("Mines-Ponts", 20, 2, 50),
      ligne("BCE", 5, 5, 0),
    ]);
    assert.deepEqual(
      tuiles.map((t) => t.libelle),
      ["Mines-Ponts", "X-ENS", "BCE", "CCINP"],
    );
  });

  it("repli déterministe sans aucune vue : épreuves corrigées d'abord", () => {
    const tuiles = tuilesConcours([ligne("CCINP", 30, 1, 0), ligne("X-ENS", 10, 4, 0), ligne("G2E", 3, 0, 0)]);
    assert.deepEqual(
      tuiles.map((t) => t.libelle),
      ["X-ENS", "CCINP", "G2E"],
    );
  });

  it("graphies fusionnées, lien vers le catalogue filtré par famille et banque", () => {
    const [tuile] = tuilesConcours([ligne("x", 2, 1, 3), ligne("X-ENS", 4, 0, 4)]);
    assert.equal(tuile?.libelle, "X-ENS");
    assert.equal(tuile?.nbEpreuves, 6);
    assert.equal(tuile?.nbVues, 7);
    const url = new URL(tuile?.href ?? "", "http://site.fr");
    assert.equal(url.pathname, "/epreuves");
    const lu = lireFiltres(Object.fromEntries(url.searchParams));
    assert.equal(lu.famille, "ingenieurs");
    assert.deepEqual(lu.concours, ["x"]);
  });

  it("commerce dans sa famille, banque inconnue dans « Autres concours »", () => {
    const groupes = groupesTuiles(
      tuilesConcours([ligne("BCE", 2, 0, 1), ligne("X-ENS", 2, 0, 0), ligne("Inconnue", 1, 0, 9)]),
    );
    assert.deepEqual(
      groupes.map((g) => g.id),
      ["ingenieurs", "commerce", "autres"],
    );
  });

  it("Démo écartée dès qu'une vraie banque existe", () => {
    assert.deepEqual(
      tuilesConcours([ligne("Démo", 1, 1, 100), ligne("CCINP", 1, 0, 0)]).map((t) => t.libelle),
      ["CCINP"],
    );
    assert.deepEqual(
      tuilesConcours([ligne("Démo", 1, 1, 0)]).map((t) => t.libelle),
      ["Démo"],
    );
  });

  it("propriété : ordre total, stable et indépendant de l'ordre d'arrivée", () => {
    const arbitraire = fc.array(
      fc.record({
        concours: fc.constantFrom(...BANQUES),
        nb_epreuves: fc.integer({ min: 1, max: 200 }),
        nb_corrigees: fc.integer({ min: 0, max: 50 }),
        nb_vues: fc.integer({ min: 0, max: 100_000 }),
      }),
      { maxLength: 30 },
    );
    fc.assert(
      fc.property(arbitraire, (lignes) => {
        const a = tuilesConcours(lignes);
        const b = tuilesConcours([...lignes].reverse());
        assert.deepEqual(
          a.map((t) => [t.libelle, t.nbVues]),
          b.map((t) => [t.libelle, t.nbVues]),
        );
        for (let i = 1; i < a.length; i++) {
          const precedente = a[i - 1];
          const courante = a[i];
          if (precedente && courante) assert.ok(comparerTuiles(precedente, courante) <= 0);
        }
        // Les groupes gardent chaque tuile une fois, classée par vues dans sa famille.
        const groupes = groupesTuiles(a);
        assert.equal(groupes.reduce((n, g) => n + g.tuiles.length, 0), a.length);
        for (const groupe of groupes) {
          for (let i = 1; i < groupe.tuiles.length; i++) {
            assert.ok((groupe.tuiles[i - 1]?.nbVues ?? 0) >= (groupe.tuiles[i]?.nbVues ?? 0));
          }
        }
      }),
    );
  });
});

function ep(slug: string, concours: string, nb_vues: number, annee = 2024): EpreuveList {
  return { slug, concours, filiere: "MP", matiere: "Maths", annee, nb_vues } as EpreuveList;
}

describe("les plus vus", () => {
  it("vues décroissantes, sans les fiches jamais vues, Démo écartée", () => {
    const liste = plusVus([ep("a", "X-ENS", 3), ep("b", "CCINP", 0), ep("c", "BCE", 9), ep("d", "Démo", 50)]);
    assert.deepEqual(
      liste.map((e) => e.slug),
      ["c", "a"],
    );
  });

  it("lecture défensive de la réponse", () => {
    assert.equal(lireAccueilVues(null), null);
    assert.equal(lireAccueilVues({ concours: [] }), null);
    const lu = lireAccueilVues({
      concours: [{ concours: "X-ENS", nb_epreuves: 2, nb_corrigees: "1", nb_vues: -4 }, { concours: "" }],
      plus_vues: [],
    });
    assert.deepEqual(lu?.concours, [ligne("X-ENS", 2, 0, 0)]);
  });
});
