import assert from "node:assert/strict";
import { describe, it } from "node:test";

import fc from "fast-check";

import { lireFiltres } from "./filtres.ts";
import { comparerTuiles, groupesTuiles, lireConcoursAccueil, tuilesConcours, type LigneConcours } from "./tuiles.ts";

function ligne(concours: string, nb_epreuves: number, nb_corrigees: number): LigneConcours {
  return { concours, nb_epreuves, nb_corrigees };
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
  it("classées par épreuves, puis par épreuves corrigées", () => {
    const tuiles = tuilesConcours([
      ligne("CCINP", 30, 0),
      ligne("X-ENS", 10, 4),
      ligne("Mines-Ponts", 20, 2),
      ligne("BCE", 10, 5),
    ]);
    assert.deepEqual(
      tuiles.map((t) => t.libelle),
      ["CCINP", "Mines-Ponts", "BCE", "X-ENS"],
    );
  });

  it("graphies fusionnées, lien vers le catalogue filtré par famille et banque", () => {
    const [tuile] = tuilesConcours([ligne("x", 2, 1), ligne("X-ENS", 4, 0)]);
    assert.equal(tuile?.libelle, "X-ENS");
    assert.equal(tuile?.nbEpreuves, 6);
    assert.equal(tuile?.nbCorrigees, 1);
    const url = new URL(tuile?.href ?? "", "http://site.fr");
    assert.equal(url.pathname, "/epreuves");
    const lu = lireFiltres(Object.fromEntries(url.searchParams));
    assert.equal(lu.famille, "ingenieurs");
    assert.deepEqual(lu.concours, ["x"]);
  });

  it("commerce dans sa famille, banque inconnue dans « Autres concours »", () => {
    const groupes = groupesTuiles(
      tuilesConcours([ligne("BCE", 2, 0), ligne("X-ENS", 2, 0), ligne("Inconnue", 1, 0)]),
    );
    assert.deepEqual(
      groupes.map((g) => g.id),
      ["ingenieurs", "commerce", "autres"],
    );
  });

  it("Démo écartée dès qu'une vraie banque existe", () => {
    assert.deepEqual(
      tuilesConcours([ligne("Démo", 9, 1), ligne("CCINP", 1, 0)]).map((t) => t.libelle),
      ["CCINP"],
    );
    assert.deepEqual(
      tuilesConcours([ligne("Démo", 1, 1)]).map((t) => t.libelle),
      ["Démo"],
    );
  });

  it("propriété : ordre total, stable et indépendant de l'ordre d'arrivée", () => {
    const arbitraire = fc.array(
      fc.record({
        concours: fc.constantFrom(...BANQUES),
        nb_epreuves: fc.integer({ min: 1, max: 200 }),
        nb_corrigees: fc.integer({ min: 0, max: 50 }),
      }),
      { maxLength: 30 },
    );
    fc.assert(
      fc.property(arbitraire, (lignes) => {
        const a = tuilesConcours(lignes);
        const b = tuilesConcours([...lignes].reverse());
        assert.deepEqual(
          a.map((t) => [t.libelle, t.nbEpreuves]),
          b.map((t) => [t.libelle, t.nbEpreuves]),
        );
        for (let i = 1; i < a.length; i++) {
          const precedente = a[i - 1];
          const courante = a[i];
          if (precedente && courante) assert.ok(comparerTuiles(precedente, courante) <= 0);
        }
        // Les groupes gardent chaque tuile une fois, classée par épreuves dans sa famille.
        const groupes = groupesTuiles(a);
        assert.equal(groupes.reduce((n, g) => n + g.tuiles.length, 0), a.length);
        for (const groupe of groupes) {
          for (let i = 1; i < groupe.tuiles.length; i++) {
            assert.ok((groupe.tuiles[i - 1]?.nbEpreuves ?? 0) >= (groupe.tuiles[i]?.nbEpreuves ?? 0));
          }
        }
      }),
    );
  });
});

describe("réponse de l'accueil", () => {
  it("lecture défensive, sans dépendre des champs de vues", () => {
    assert.equal(lireConcoursAccueil(null), null);
    assert.equal(lireConcoursAccueil({ plus_vues: [] }), null);
    assert.deepEqual(
      lireConcoursAccueil({
        concours: [{ concours: "X-ENS", nb_epreuves: 2, nb_corrigees: "1", nb_vues: 4 }, { concours: "" }],
      }),
      [ligne("X-ENS", 2, 0)],
    );
  });
});
