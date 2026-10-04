import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { familleOuverte, grouperParFamille, voisinesDansLaFamille } from "./groupesCatalogue.ts";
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
        ["Centrale", 2],
        ["X-ENS", 3],
        ["Démo", 1],
      ],
    );
    assert.deepEqual(
      groupes[1]?.epreuves.map((ep) => `${ep.annee} ${ep.matiere}`),
      ["2026 Maths A", "2024 Maths A", "2024 Physique"],
    );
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
