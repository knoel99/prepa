import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { CLE_VIDE, cleCatalogue, cleFiche, parametresDepuisCle } from "./cleVue.ts";

const sp = (s: string) => new URLSearchParams(s);

describe("clé ISR d'une fiche", () => {
  it("ne garde que doc, mode, vue et corrige, dans un ordre fixe", () => {
    const a = cleFiche(sp("mode=guide&utm_source=x&doc=corrige&r=3"));
    const b = cleFiche(sp("doc=corrige&mode=guide"));
    assert.equal(a, b);
    assert.deepEqual(parametresDepuisCle(a), { doc: "corrige", mode: "guide" });
  });

  it("vaut la clé vide sans paramètre utile, et une clé illisible vaut la vue nue", () => {
    assert.equal(cleFiche(sp("_rsc=abc&utm=1")), CLE_VIDE);
    assert.deepEqual(parametresDepuisCle(CLE_VIDE), {});
    assert.deepEqual(parametresDepuisCle("../etc"), {});
  });

  it("garde une variante non ASCII à l'aller-retour", () => {
    const cle = cleFiche(sp("doc=copie&corrige=opus-é"));
    assert.match(cle, /^[A-Za-z0-9_-]+$/);
    assert.equal(parametresDepuisCle(cle).corrige, "opus-é");
  });
});

describe("clé ISR du catalogue", () => {
  it("laisse la recherche libre et l'ancienne galerie au rendu à la requête", () => {
    assert.equal(cleCatalogue(sp("q=suites")), null);
    assert.equal(cleCatalogue(sp("affichage=galerie")), null);
    assert.notEqual(cleCatalogue(sp("q=")), null);
  });

  it("relit les filtres : même clé quel que soit l'ordre, paramètres inconnus ignorés", () => {
    const a = cleCatalogue(sp("filiere=MP&concours=CCINP&x=1"));
    const b = cleCatalogue(sp("concours=CCINP&filiere=MP"));
    assert.equal(a, b);
    assert.deepEqual(parametresDepuisCle(a!), { concours: "CCINP", filiere: "MP" });
  });

  it("garde les valeurs répétées et la page au-delà de la première", () => {
    const cle = cleCatalogue(sp("annee=2024&annee=2025&page=3&sort=anciennes"))!;
    const p = parametresDepuisCle(cle);
    assert.deepEqual(p.annee, ["2024", "2025"]);
    assert.equal(p.page, "3");
    assert.equal(p.sort, "anciennes");
    assert.equal(cleCatalogue(sp("page=1")), CLE_VIDE);
  });
});

describe("durée du cache des données", () => {
  it("vaut 5 min, et la variable ne peut que la raccourcir", async () => {
    const { dureeCacheDonnees } = await import("./cacheDonnees.ts");
    assert.equal(dureeCacheDonnees(undefined), 300);
    assert.equal(dureeCacheDonnees("60"), 60);
    assert.equal(dureeCacheDonnees("3600"), 300);
    assert.equal(dureeCacheDonnees("abc"), 300);
  });
});
