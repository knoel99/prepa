import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  correspondFiltreListe,
  effacerFiltres,
  hrefFiltres,
  hrefPage,
  lireFiltres,
  nombreFiltres,
  parametresEnObjet,
  retirerTag,
  serialiserFiltres,
  tagsActifs,
  titreRecherche,
  toutSupprimer,
  validerPanneau,
  type EtatFiltres,
} from "./filtres.ts";
import type { OptionFacette } from "./recherche.ts";

const option = (valeur: string, libelle = valeur): OptionFacette => ({ valeur, libelle, nombre: 1 });
const MENUS = {
  filiere: [option("MP"), option("PC")],
  matiere: [option("maths-a", "Maths A"), option("composition-francaise", "Composition française")],
};

describe("adresse du catalogue", () => {
  it("lit toutes les valeurs répétées et les réécrit dans le même ordre", () => {
    const etat = lireFiltres({
      concours: ["X-ENS", "CCINP", "X-ENS"],
      filiere: "MP",
      annee: ["2024", "2023"],
      q: "suites",
      corrige: "1",
      format_corrige: ["guide", "inconnu"],
      sujet: "1",
      sort: "anciennes",
      affichage: "galerie",
    });
    assert.equal(etat.affichage, "sessions", "l'ancienne galerie devient la vue Sessions");
    assert.deepEqual(etat.concours, ["X-ENS", "CCINP"]);
    assert.deepEqual(etat.formatsCorrige, ["guide"]);
    assert.equal(etat.tri, "anciennes");
    assert.equal(
      hrefFiltres(etat),
      "/epreuves?concours=X-ENS&concours=CCINP&filiere=MP&annee=2024&annee=2023&q=suites&sujet=1&corrige=1&format_corrige=guide&sort=anciennes&affichage=sessions",
    );
  });

  it("ignore un tri inconnu et le tri par défaut", () => {
    assert.equal(lireFiltres({ sort: "recentes" }).tri, undefined);
    assert.equal(lireFiltres({ sort: "prix" }).tri, undefined);
    assert.equal(hrefFiltres(lireFiltres({ sort: "concours" })), "/epreuves?sort=concours");
  });

  it("ajoute la page à l'adresse des filtres, sauf la première", () => {
    const etat = lireFiltres({ q: "maths" });
    assert.equal(hrefPage(etat, 1), "/epreuves?q=maths");
    assert.equal(hrefPage(etat, 3), "/epreuves?q=maths&page=3");
    assert.equal(hrefPage(toutSupprimer(), 2), "/epreuves?page=2");
  });

  it("relit une query string de route comme les searchParams d'une page", () => {
    const etat = lireFiltres(parametresEnObjet(new URLSearchParams("concours=X-ENS&concours=CCINP&annee=2024")));
    assert.deepEqual(etat.concours, ["X-ENS", "CCINP"]);
    assert.equal(serialiserFiltres(etat), "concours=X-ENS&concours=CCINP&annee=2024");
  });
});

describe("filtres actifs", () => {
  it("donne les libellés des menus et ne répète pas X-ENS", () => {
    const etat: EtatFiltres = { ...toutSupprimer(), concours: ["x", "X-ENS"], filiere: ["mp"], matiere: ["maths-a"] };
    assert.deepEqual(
      tagsActifs(etat, MENUS).map((t) => t.libelle),
      ["X-ENS", "MP", "Maths A"],
    );
  });

  it("une croix retire son seul filtre", () => {
    const etat: EtatFiltres = { ...toutSupprimer(), concours: ["X-ENS"], filiere: ["MP"], matiere: ["maths-a"], annees: ["2024"] };
    assert.deepEqual(retirerTag(etat, { cle: "concours", valeur: "x" }), { ...etat, concours: [] });
    assert.deepEqual(retirerTag(etat, { cle: "filiere", valeur: "mp" }).matiere, ["maths-a"]);
    assert.deepEqual(retirerTag(etat, { cle: "annee", valeur: "2024" }).annees, []);
  });

  it("compte les filtres posés, recherche exclue", () => {
    assert.equal(nombreFiltres(toutSupprimer()), 0);
    assert.equal(nombreFiltres({ ...toutSupprimer(), q: "x", famille: "commerce", annees: ["2024", "2025"], corrige: true }), 4);
  });

  it("Effacer garde la recherche, le tri et l'affichage", () => {
    const etat: EtatFiltres = { ...toutSupprimer(), concours: ["X-ENS"], q: "suites", tri: "concours", affichage: "sessions", corrige: true };
    assert.deepEqual(effacerFiltres(etat), { ...toutSupprimer(), q: "suites", tri: "concours", affichage: "sessions" });
  });

  it("changer de concours ou de filière garde la matière choisie", () => {
    const etat: EtatFiltres = { ...toutSupprimer(), filiere: ["MP"], matiere: ["physique"], annees: ["2024"] };
    assert.deepEqual(validerPanneau(etat, "concours", ["CCINP"]), { ...etat, concours: ["CCINP"] });
    assert.deepEqual(validerPanneau(etat, "filiere", ["PC"]).matiere, ["physique"]);
  });

  it("discipline : lue, écrite et décrite ; un identifiant inconnu est ignoré", () => {
    const etat = lireFiltres({ discipline: ["maths", "inconnue"] });
    assert.deepEqual(etat.discipline, ["maths"]);
    assert.equal(hrefFiltres(etat), "/epreuves?discipline=maths");
    assert.equal(titreRecherche(etat), "Annales Mathématiques : toutes les sessions");
    assert.deepEqual(retirerTag(etat, { cle: "discipline", valeur: "maths" }).discipline, []);
  });

  it("une valeur sans lettre ni chiffre n'est pas un filtre", () => {
    assert.deepEqual(lireFiltres({ matiere: "---", concours: ["CCINP", " "] }).matiere, []);
    assert.deepEqual(lireFiltres({ concours: ["CCINP", " "] }).concours, ["CCINP"]);
  });
});

describe("menu de filtre : recherche dans la liste", () => {
  it("« français », « francais » et « FRANÇAIS » trouvent Composition française", () => {
    for (const requete of ["français", "francais", "FRANÇAIS", "compo"]) {
      assert.equal(correspondFiltreListe("Composition française", "composition-francaise", requete), true, requete);
    }
    assert.equal(correspondFiltreListe("Maths A", "maths-a", "physique"), false);
  });
});

describe("titre descriptif de la recherche", () => {
  const base = toutSupprimer();
  it("par défaut : tous les concours", () => {
    assert.equal(titreRecherche(base), "Annales : tous les concours");
  });
  it("catégorie seule : toutes les sessions", () => {
    assert.equal(titreRecherche({ ...base, famille: "ingenieurs" }), "Annales Ingénieurs : toutes les sessions");
  });
  it("un concours remplace la catégorie, puis filière et session", () => {
    assert.equal(
      titreRecherche({ ...base, famille: "ingenieurs", concours: ["CCINP"], filiere: ["mp"], annees: ["2025"] }, MENUS),
      "Annales CCINP MP : session 2025",
    );
  });
  it("plusieurs valeurs, matière, recherche et corrigé", () => {
    assert.equal(
      titreRecherche({ ...base, concours: ["X-ENS", "CCINP"], matiere: ["maths-a"], annees: ["2023", "2024"], corrige: true, q: "suites" }, MENUS),
      "Annales corrigées X-ENS et CCINP Maths A « suites » : sessions 2024 et 2023",
    );
  });
  it("session seule", () => {
    assert.equal(titreRecherche({ ...base, annees: ["2026"] }), "Annales : session 2026");
  });
});
