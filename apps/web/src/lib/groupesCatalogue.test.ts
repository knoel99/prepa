import assert from "node:assert/strict";
import { describe, it } from "node:test";

import fc from "fast-check";

import {
  familleOuverte,
  grouperParFamille,
  organiserAnnuaireEntier,
  voisinesDansLaFamille,
} from "./groupesCatalogue.ts";
import type { EpreuveList } from "./types.ts";

function epreuve(
  concours: string,
  matiere: string,
  annee: number,
  filiere = "MP",
): EpreuveList {
  return {
    slug: `${concours}-${filiere}-${matiere}-${annee}`,
    concours,
    filiere,
    matiere,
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

describe("groupes du catalogue", () => {
  const epreuves = [
    epreuve("X-ENS", "Physique", 2024),
    epreuve("Centrale", "Maths A", 2026),
    epreuve("Démo", "Maths A", 2024),
    epreuve("X-ENS", "Maths A", 2026),
    epreuve("X-ENS", "Maths A", 2024),
    epreuve("Centrale", "Maths B", 2026, "PC"),
  ];

  it("groupe par concours, avec le compte de la famille, Démo en dernier", () => {
    const groupes = grouperParFamille(epreuves);
    assert.deepEqual(
      groupes.map((groupe) => [groupe.famille, groupe.epreuves.length]),
      [
        ["X-ENS", 3],
        ["Centrale", 2],
        ["Démo", 1],
      ],
    );
    assert.deepEqual(
      groupes[0]?.epreuves.map((ep) => `${ep.annee} ${ep.matiere}`),
      ["2026 Maths A", "2024 Maths A", "2024 Physique"],
    );
  });

  it("regroupe x, x-ens et X-ENS, puis Mines-Ponts, Centrale-Supélec, le reste", () => {
    const groupes = grouperParFamille([
      epreuve("ccinp", "Maths", 2026),
      epreuve("centrale-supelec", "Maths", 2026),
      epreuve("x", "Physique", 2026),
      epreuve("Démo", "Maths A", 2024),
      epreuve("mines-ponts", "Chimie", 2026),
      epreuve("x-ens", "Informatique", 2026),
      epreuve("X-ENS", "Maths A", 2026),
      epreuve("agro-veto", "Biologie", 2026),
    ]);
    assert.deepEqual(
      groupes.map((groupe) => [groupe.famille, groupe.epreuves.length]),
      [
        ["X-ENS", 3],
        ["Mines-Ponts", 1],
        ["Centrale-Supélec", 1],
        ["Agro-Véto", 1],
        ["CCINP", 1],
        ["Démo", 1],
      ],
    );
    const milieu = voisinesDansLaFamille(groupes[0]?.epreuves ?? [], "X-ENS-MP-Maths A-2026");
    assert.equal(milieu.precedente?.concours, "x-ens");
    assert.equal(milieu.suivante?.concours, "x");
  });

  it("passe à l'épreuve précédente ou suivante de la même famille", () => {
    const xens = epreuves.filter((ep) => ep.concours === "X-ENS");
    const milieu = voisinesDansLaFamille(xens, "X-ENS-MP-Maths A-2024");
    assert.equal(milieu.precedente?.slug, "X-ENS-MP-Maths A-2026");
    assert.equal(milieu.suivante?.slug, "X-ENS-MP-Physique-2024");
    const debut = voisinesDansLaFamille(xens, "X-ENS-MP-Maths A-2026");
    assert.equal(debut.precedente, null);
    assert.equal(debut.suivante?.matiere, "Maths A");
    assert.equal(voisinesDansLaFamille(xens, "absente").precedente, null);
  });

  it("ouvre une famille qui a une copie commentée, et replie les autres", () => {
    const nue = epreuve("X-ENS", "Maths A", 2024);
    const avecMarkdown = { ...epreuve("X-ENS", "Physique", 2023), has_copie_markdown: true };
    const avecPdf = { ...epreuve("Centrale", "Maths A", 2024), has_copie_pdf: true };
    const avecNombre = { ...epreuve("Mines", "Informatique", 2022), nb_copies: 2 };
    const avecListe = {
      ...epreuve("CCINP", "Maths A", 2021),
      copies_commentees: [{ variante: "opus", cle_md: "opus.md", cle_pdf: null }],
    };
    const avecCorrige = { ...epreuve("X", "Physique", 2020), has_corrige: true };
    assert.equal(familleOuverte([]), false);
    assert.equal(familleOuverte([nue]), false);
    assert.equal(familleOuverte([nue, avecMarkdown]), true);
    assert.equal(familleOuverte([avecPdf]), true);
    assert.equal(familleOuverte([avecNombre]), true);
    assert.equal(familleOuverte([avecListe]), true);
    assert.equal(familleOuverte([avecCorrige]), true);
  });
});

describe("annuaire entier", () => {
  function avecCopie(
    concours: string,
    matiere: string,
    annee: number,
    filiere = "MP",
  ): EpreuveList {
    return { ...epreuve(concours, matiere, annee, filiere), has_copie_markdown: true };
  }

  const epreuves = [
    epreuve("X-ENS", "Physique", 2024),
    avecCopie("X-ENS", "Maths A", 2026),
    epreuve("Centrale", "Maths B", 2026, "PC"),
    epreuve("Centrale", "Maths A", 2025),
    avecCopie("Démo", "Maths A", 2024),
    epreuve("X-ENS", "Maths A", 2024),
  ];

  it("ouvre les copies commentées, puis le reste de l'année la plus récente", () => {
    const annuaire = organiserAnnuaireEntier(epreuves);
    assert.deepEqual(
      annuaire.avecCopie.map((ep) => ep.slug),
      ["X-ENS-MP-Maths A-2026", "Démo-MP-Maths A-2024"],
    );
    assert.deepEqual(
      annuaire.recentes.map((ep) => ep.slug),
      ["Centrale-PC-Maths B-2026"],
    );
    assert.deepEqual(
      annuaire.familles.map((groupe) => [groupe.famille, groupe.epreuves.map((ep) => ep.slug)]),
      [
        [
          "X-ENS",
          ["X-ENS-MP-Maths A-2026", "X-ENS-MP-Maths A-2024", "X-ENS-MP-Physique-2024"],
        ],
        ["Centrale", ["Centrale-PC-Maths B-2026", "Centrale-MP-Maths A-2025"]],
        ["Démo", ["Démo-MP-Maths A-2024"]],
      ],
    );
  });

  it("laisse le second bloc vide quand l'année la plus récente est déjà en copie", () => {
    const annuaire = organiserAnnuaireEntier([
      avecCopie("X-ENS", "Maths A", 2026),
      epreuve("Centrale", "Maths A", 2024),
    ]);
    assert.deepEqual(
      annuaire.avecCopie.map((ep) => ep.slug),
      ["X-ENS-MP-Maths A-2026"],
    );
    assert.deepEqual(annuaire.recentes, []);
    assert.equal(
      annuaire.familles.some((groupe) =>
        groupe.epreuves.some((ep) => ep.slug === "X-ENS-MP-Maths A-2026"),
      ),
      true,
    );
  });

  it("compte une copie commentée quelle que soit la trace publiée", () => {
    const annuaire = organiserAnnuaireEntier([
      { ...epreuve("X", "Physique", 2020), has_corrige: true },
      { ...epreuve("Mines", "Informatique", 2026), nb_copies: 1 },
      {
        ...epreuve("CCINP", "Maths A", 2026),
        copies_commentees: [{ variante: "opus", cle_md: "opus.md", cle_pdf: null }],
      },
      { ...epreuve("Centrale", "Maths B", 2026), has_copie_pdf: true },
      epreuve("X-ENS", "Maths A", 2026),
    ]);
    assert.deepEqual(
      annuaire.avecCopie.map((ep) => ep.concours),
      ["Mines", "CCINP", "Centrale", "X"],
    );
    assert.deepEqual(
      annuaire.recentes.map((ep) => ep.slug),
      ["X-ENS-MP-Maths A-2026"],
    );
  });

  it("ne pose aucune surbrillance sur un catalogue vide", () => {
    const annuaire = organiserAnnuaireEntier([]);
    assert.deepEqual(annuaire.avecCopie, []);
    assert.deepEqual(annuaire.recentes, []);
    assert.deepEqual(annuaire.familles, []);
  });
});

describe("propriétés (fast-check) : regroupement du catalogue", () => {
  const CONCOURS = ["X", "X-ENS", "Mines-Ponts", "ccinp", "Centrale-Supélec", "demo", "hec"];
  const catalogue = fc
    .uniqueArray(
      fc.record({
        concours: fc.constantFrom(...CONCOURS),
        matiere: fc.constantFrom("Maths A", "Physique", "Anglais"),
        annee: fc.integer({ min: 2010, max: 2026 }),
        filiere: fc.constantFrom("MP", "PC", "PSI"),
        copie: fc.boolean(),
      }),
      { selector: (e) => `${e.concours}|${e.matiere}|${e.annee}|${e.filiere}`, maxLength: 40 },
    )
    .map((lignes) =>
      lignes.map((l) => ({ ...epreuve(l.concours, l.matiere, l.annee, l.filiere), nb_copies: l.copie ? 1 : 0 })),
    );

  it("chaque épreuve tombe dans un seul groupe, rien n'est perdu ni inventé", () => {
    fc.assert(
      fc.property(catalogue, (epreuves) => {
        const groupes = grouperParFamille(epreuves);
        const places = groupes.flatMap((g) => g.epreuves.map((ep) => ep.slug));
        assert.deepEqual([...places].sort(), epreuves.map((ep) => ep.slug).sort());
        assert.equal(new Set(groupes.map((g) => g.famille)).size, groupes.length);
        for (const g of groupes) {
          for (let i = 1; i < g.epreuves.length; i++) {
            assert.ok(g.epreuves[i - 1]!.annee >= g.epreuves[i]!.annee, "année décroissante");
          }
        }
      }),
    );
  });

  it("l'annuaire entier : surbrillances disjointes, concours complets", () => {
    fc.assert(
      fc.property(catalogue, (epreuves) => {
        const { avecCopie, recentes, familles } = organiserAnnuaireEntier(epreuves);
        const copie = new Set(avecCopie.map((ep) => ep.slug));
        assert.ok(recentes.every((ep) => !copie.has(ep.slug)));
        assert.deepEqual(
          [...copie].sort(),
          epreuves.filter((ep) => ep.nb_copies > 0).map((ep) => ep.slug).sort(),
        );
        const max = Math.max(...epreuves.map((ep) => ep.annee));
        assert.ok(recentes.every((ep) => ep.annee === max));
        assert.equal(familles.reduce((n, g) => n + g.epreuves.length, 0), epreuves.length);
      }),
    );
  });
});


it("regroupe les disciplines des nouveaux concours avant les matières, sans effet de casse", () => {
  const groupes = grouperParFamille([
    epreuve("CAPES", "A", 2026, "physique"),
    epreuve("CAPES", "Z", 2026, "maths"),
    epreuve("CAPES", "B", 2026, "Chimie"),
    epreuve("CAPES", "A", 2025, "Chimie"),
  ]);
  assert.deepEqual(groupes[0]?.epreuves.map((ep) => ep.filiere), ["Chimie", "maths", "physique", "Chimie"]);
});
