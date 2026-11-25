import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { hrefModeCorrige } from "./corriges.ts";
import { cheminsCatalogue, hrefFiltres, toutSupprimer } from "./filtres.ts";
import { hrefPrompt } from "./promptPublic.ts";
import { cheminBloque, regleBloque } from "./robots.ts";
import { cheminsSitemap, referencementEpreuve } from "./seo.ts";

describe("robots.txt : variantes non indexées", () => {
  it("lit les règles comme Google (préfixe, `*`)", () => {
    assert.equal(regleBloque("/epreuves?*sort=", "/epreuves?concours=CCINP&sort=anciennes"), true);
    assert.equal(regleBloque("/epreuves?*sort=", "/epreuves/ccinp_mp_maths-1_2025?sort=x"), false);
    assert.equal(regleBloque("/epreuves/*?*vue=source", "/epreuves/a_b_c_2025?doc=sujet&vue=source"), true);
  });

  it("ne bloque aucune adresse du plan du site", () => {
    const fiches = [
      { concours: "ccinp", filiere_libelle: "MP", annee: 2025 },
      { concours: "x-ens", filiere_libelle: "PSI", annee: 2024 },
    ];
    const fiche = { slug: "ccinp_mp_maths-1_2025", sujet: true, rapport: true, corrige_brut: true, corrige_guide: true, copie_ia: true };
    const chemins = [
      ...cheminsCatalogue(fiches),
      ...cheminsSitemap(fiche),
      hrefModeCorrige(fiche.slug, "brut"),
      hrefFiltres({ ...toutSupprimer(), famille: "ingenieurs" }),
    ];
    const dispo = { sujet: true, rapport: true, corrige: true, copie: false };
    for (const doc of ["sujet", "rapport", "corrige"]) {
      for (const demande of ["brut", "guide"]) {
        const modes = { demande, publies: { brut: true, guide: true } };
        chemins.push(referencementEpreuve(fiche.slug, doc, dispo, modes).canonical);
      }
    }
    for (const chemin of chemins) assert.equal(cheminBloque(chemin), false, chemin);
  });

  it("bloque les filtres, tris et vues que le site n'indexe pas", () => {
    for (const chemin of [
      "/epreuves?q=maths",
      "/epreuves?concours=CCINP&matiere=Maths+1",
      "/epreuves?discipline=mathematiques",
      "/epreuves?concours=CCINP&sort=anciennes",
      "/epreuves?affichage=liste",
      "/epreuves?corrige=1",
      "/epreuves?format_corrige=guide",
      hrefPrompt("ccinp_mp_maths-1_2025"),
      "/epreuves/ccinp_mp_maths-1_2025?doc=corrige&vue=source",
      "/epreuves/ccinp_mp_maths-1_2025?doc=corrige&corrige=claude-code",
    ]) {
      assert.equal(cheminBloque(chemin), true, chemin);
    }
  });
});
