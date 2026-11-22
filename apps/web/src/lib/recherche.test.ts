import assert from "node:assert/strict";
import { describe, it } from "node:test";

import fc from "fast-check";

import { toutSupprimer, type EtatFiltres } from "./filtres.ts";
import {
  colonnesPied,
  derniereSession,
  documentsFiche,
  effectifsFamilles,
  facettes,
  filieresFiche,
  filtrer,
  lignesCarte,
  motsRecherche,
  normaliser,
  numerosPages,
  ongletsFiche,
  paginer,
  recentes,
  similaires,
  trier,
  tuilesConcours,
  type FicheInstantane,
} from "./recherche.ts";

function fiche(partiel: Partial<FicheInstantane> & Pick<FicheInstantane, "slug">): FicheInstantane {
  return {
    concours: "X-ENS",
    filiere: "MP",
    filiere_libelle: "MP",
    matiere: "maths-a",
    matiere_libelle: "Maths A",
    annee: 2024,
    sujet: true,
    rapport: true,
    corrige_brut: false,
    corrige_guide: false,
    copie_ia: false,
    ...partiel,
  };
}

const CATALOGUE: FicheInstantane[] = [
  fiche({ slug: "x-ens_mp_maths-a_2024", corrige_brut: true, corrige_guide: true }),
  fiche({ slug: "x-ens_mp_maths-a_2023", annee: 2023 }),
  fiche({ slug: "x_mp_physique_2022", concours: "X", matiere: "physique", matiere_libelle: "Physique", annee: 2022 }),
  fiche({
    slug: "centrale-supelec_mp_physique-chimie-1_2026",
    concours: "Centrale-Supélec",
    matiere: "physique-chimie-1",
    matiere_libelle: "Physique-chimie 1",
    annee: 2026,
    rapport: false,
  }),
  fiche({
    slug: "centrale-supelec_pc_maths-1_2026",
    concours: "Centrale-Supélec",
    filiere: "PC",
    filiere_libelle: "PC",
    matiere: "maths-1",
    matiere_libelle: "Maths 1",
    annee: 2026,
  }),
  fiche({
    slug: "ccinp_mp-mpi_informatique_2025",
    concours: "CCINP",
    filiere: "mp-mpi",
    filiere_libelle: "MP-MPI",
    matiere: "informatique",
    matiere_libelle: "Informatique",
    annee: 2025,
    copie_ia: true,
  }),
  fiche({
    slug: "bce_ecg_culture-generale_2025",
    concours: "BCE",
    filiere: "ECG",
    filiere_libelle: "ECG",
    matiere: "culture-generale",
    matiere_libelle: "Culture générale",
    annee: 2025,
  }),
];

const etat = (partiel: Partial<EtatFiltres> = {}): EtatFiltres => ({ ...toutSupprimer(), ...partiel });
const slugs = (fiches: readonly FicheInstantane[]) => fiches.map((f) => f.slug);

describe("recherche multi-mots", () => {
  it("« centrale physique » trouve la physique de Centrale, et elle seule", () => {
    assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ q: "centrale physique" }))), [
      "centrale-supelec_mp_physique-chimie-1_2026",
    ]);
  });

  it("tous les mots doivent se retrouver : concours, filière, matière ou année", () => {
    assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ q: "maths 2023" }))), ["x-ens_mp_maths-a_2023"]);
    assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ q: "x-ens physique" }))), ["x_mp_physique_2022"]);
    assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ q: "centrale chimie pc" }))), []);
    assert.equal(filtrer(CATALOGUE, etat({ q: "  " })).length, CATALOGUE.length);
  });

  it("ignore accents, casse et tirets", () => {
    for (const q of ["CENTRALE-SUPÉLEC maths", "centrale supelec MATHS", "Supélec maths"]) {
      assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ q }))), ["centrale-supelec_pc_maths-1_2026"], q);
    }
    assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ q: "culture generale" }))), ["bce_ecg_culture-generale_2025"]);
    assert.deepEqual(motsRecherche("  Physique–Chimie  l'été "), ["physique", "chimie", "l", "ete"]);
  });

  it("propriété : retirer les accents d'une recherche ne change pas le résultat", () => {
    const accents: Record<string, string> = { e: "é", a: "à", c: "ç", u: "ù", i: "î", o: "ô" };
    fc.assert(
      fc.property(fc.stringMatching(/^[a-z0-9 -]{0,20}$/), fc.array(fc.boolean(), { maxLength: 20 }), (base, choix) => {
        const accentuee = [...base].map((c, i) => (choix[i] && accents[c] ? accents[c] : c)).join("").toUpperCase();
        assert.equal(normaliser(accentuee), normaliser(base));
        assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ q: accentuee }))), slugs(filtrer(CATALOGUE, etat({ q: base }))));
      }),
    );
  });
});

describe("filtres de l'instantané", () => {
  it("croise concours, filière, sessions et documents", () => {
    assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ concours: ["x"] }))).length, 3);
    assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ concours: ["Centrale-Supélec"], filiere: ["pc"] }))), [
      "centrale-supelec_pc_maths-1_2026",
    ]);
    assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ annees: ["2025", "2023"], rapport: true }))).length, 3);
    assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ corrige: true }))), [
      "x-ens_mp_maths-a_2024",
      "ccinp_mp-mpi_informatique_2025",
    ]);
    assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ corrige: true, formatsCorrige: ["guide"] }))), ["x-ens_mp_maths-a_2024"]);
    assert.deepEqual(filtrer(CATALOGUE, etat({ annees: ["deux-mille"] })), []);
  });

  it("une liste de sigles vaut chacun d'eux ; une filière en toutes lettres reste entière", () => {
    assert.deepEqual(filieresFiche({ filiere_libelle: "MP-MPI" }), ["MP", "MPI"]);
    assert.deepEqual(filieresFiche({ filiere_libelle: "Économie et gestion - Commerce" }), ["Économie et gestion - Commerce"]);
    assert.deepEqual(slugs(filtrer(CATALOGUE, etat({ filiere: ["MPI"] }))), ["ccinp_mp-mpi_informatique_2025"]);
    assert.equal(filtrer(CATALOGUE, etat({ filiere: ["mp-mpi"] })).length, 1);
  });

  it("une matière se choisit par son slug ou son libellé", () => {
    assert.equal(filtrer(CATALOGUE, etat({ matiere: ["maths-a"] })).length, 2);
    assert.equal(filtrer(CATALOGUE, etat({ matiere: ["Maths A"] })).length, 2);
  });
});

describe("facettes du brouillon", () => {
  it("compte chaque choix avec les autres filtres, sauf le sien", () => {
    const menus = facettes(CATALOGUE, etat({ concours: ["X-ENS"], annees: ["2024"] }));
    assert.deepEqual(menus.concours.map((o) => [o.valeur, o.nombre]), [["X-ENS", 1]]);
    assert.deepEqual(
      facettes(CATALOGUE, etat({ concours: ["X-ENS"] })).annee.map((o) => [o.valeur, o.nombre]),
      [["2022", 1], ["2023", 1], ["2024", 1]],
    );
    assert.deepEqual(menus.annee.map((o) => o.valeur), ["2022", "2023", "2024"]);
    assert.deepEqual(menus.matiere.map((o) => [o.valeur, o.libelle]), [["maths-a", "Maths A"]]);
  });

  it("la catégorie se compte sans concours, filière ni matière", () => {
    const menus = facettes(CATALOGUE, etat({ famille: "commerce", concours: ["BCE"] }));
    assert.deepEqual(menus.famille.map((o) => [o.valeur, o.nombre]), [["commerce", 1], ["ingenieurs", 6]]);
  });

  it("MP-MPI alimente MP et MPI", () => {
    const filieres = facettes(CATALOGUE, etat()).filiere.map((o) => [o.valeur, o.nombre]);
    assert.deepEqual(filieres, [["ECG", 1], ["MP", 5], ["MPI", 1], ["PC", 1]]);
  });
});

describe("tri et pages", () => {
  it("plus récentes par défaut, plus anciennes, ou par concours", () => {
    assert.equal(trier(CATALOGUE)[0]!.annee, 2026);
    assert.equal(trier(CATALOGUE, "anciennes")[0]!.annee, 2022);
    assert.deepEqual(
      [...new Set(trier(CATALOGUE, "concours").map((f) => f.concours))],
      ["BCE", "CCINP", "Centrale-Supélec", "X-ENS", "X"],
    );
  });

  it("propriété : la pagination couvre chaque fiche une fois", () => {
    fc.assert(
      fc.property(fc.integer({ min: 0, max: 130 }), fc.integer({ min: 1, max: 50 }), (n, taille) => {
        const liste = Array.from({ length: n }, (_, i) => i);
        const premiere = paginer(liste, 1, taille);
        const vus: number[] = [];
        for (let p = 1; p <= premiere.pages; p += 1) vus.push(...paginer(liste, p, taille).elements);
        assert.deepEqual(vus, liste);
      }),
    );
    assert.equal(paginer([1, 2, 3], 99, 2).page, 2);
  });

  it("numérote la première, la dernière et les voisines de la page", () => {
    assert.deepEqual(numerosPages(1, 1), [1]);
    assert.deepEqual(numerosPages(5, 10), [1, null, 3, 4, 5, 6, 7, null, 10]);
    assert.deepEqual(numerosPages(2, 4), [1, 2, 3, 4]);
  });
});

describe("cartes, similaires et accueil", () => {
  it("pastilles des documents publiés seulement", () => {
    assert.deepEqual(documentsFiche(CATALOGUE[0]!).map((p) => p.libelle), ["Sujet", "Corrigé guidé", "Corrigé brut", "Rapport du jury"]);
    assert.deepEqual(documentsFiche(CATALOGUE[3]!).map((p) => p.libelle), ["Sujet", "Rapport à paraître"]);
    assert.deepEqual(documentsFiche(CATALOGUE[5]!).map((p) => p.libelle), ["Sujet", "Corrigé IA", "Rapport du jury"]);
    assert.deepEqual(ongletsFiche(CATALOGUE[5]!), { sujet: true, rapport: true, corrige: false, copie: true });
  });

  it("carte : badge parlant, filière · session, note grise seulement s'il manque un document", () => {
    const recente = derniereSession(CATALOGUE);
    assert.equal(recente, 2026);
    assert.deepEqual(lignesCarte(CATALOGUE[0]!, { recente }), {
      badge: "Corrigé guidé", titre: "Maths A", filiere: "MP", session: 2024, note: null, nouveau: false, banque: "X-ENS",
    });
    // Sujet seul, session courante : pas de badge, « Nouveau ! ».
    assert.deepEqual(lignesCarte(CATALOGUE[3]!, { recente }), {
      badge: null, titre: "Physique-chimie 1", filiere: "MP", session: 2026, note: "Sujet seul", nouveau: true, banque: "Centrale-Supélec",
    });
    assert.equal(lignesCarte(CATALOGUE[4]!, { recente }).note, null, "sujet et rapport sans corrigé : rien à signaler");
    assert.equal(lignesCarte(CATALOGUE[5]!).badge, "Copie IA");
    assert.equal(lignesCarte(CATALOGUE[5]!).nouveau, false);
    assert.equal(lignesCarte({ ...CATALOGUE[5]!, rapport: false }).note, "Sans rapport du jury");
    assert.equal(lignesCarte({ ...CATALOGUE[5]!, rapport: false, annee: 2026 }).note, "Rapport à paraître");
    assert.equal(lignesCarte({ ...CATALOGUE[0]!, corrige_guide: false }).badge, null, "un corrigé brut seul ne fait pas de badge");
    assert.equal(lignesCarte(CATALOGUE[0]!, { sansBanque: true }).banque, null);
    assert.equal(derniereSession([]), null);
  });

  it("aucune carte ne répète « Sujet et rapport » ni « Corrigé disponible »", () => {
    fc.assert(
      fc.property(
        fc.record({ sujet: fc.boolean(), rapport: fc.boolean(), corrige_brut: fc.boolean(), corrige_guide: fc.boolean(), copie_ia: fc.boolean(), annee: fc.integer({ min: 2010, max: 2026 }) }),
        (drapeaux) => {
          const textes = Object.values(lignesCarte(fiche({ slug: "s", ...drapeaux }), { recente: 2026 })).map(String);
          return textes.every((t) => !/Sujet et rapport|Corrigé disponible|Corrigé guidé et brut/.test(t));
        },
      ),
    );
  });

  it("épreuves similaires : même banque et filière, même matière d'abord", () => {
    assert.deepEqual(slugs(similaires(CATALOGUE, "x-ens_mp_maths-a_2024")), ["x-ens_mp_maths-a_2023", "x_mp_physique_2022"]);
    assert.deepEqual(similaires(CATALOGUE, "inconnue"), []);
  });

  it("effectifs des catégories et tuiles par concours", () => {
    assert.deepEqual(effectifsFamilles(CATALOGUE).map((e) => [e.id, e.nombre, e.corrigees]), [
      ["ingenieurs", 6, 2],
      ["commerce", 1, 0],
    ]);
    assert.deepEqual(tuilesConcours(CATALOGUE).map((t) => [t.libelle, t.nombre]), [
      ["X-ENS", 3],
      ["Centrale-Supélec", 2],
      ["CCINP", 1],
      ["BCE", 1],
    ]);
  });

  it("récentes : la plus récente de chaque banque d'abord", () => {
    assert.deepEqual(slugs(recentes(CATALOGUE, 3)), [
      "centrale-supelec_mp_physique-chimie-1_2026",
      "bce_ecg_culture-generale_2025",
      "ccinp_mp-mpi_informatique_2025",
    ]);
    // Une banque déjà montrée ne revient qu'après les autres.
    assert.deepEqual(slugs(recentes(CATALOGUE)).slice(-1), ["x_mp_physique_2022"]);
  });
});

describe("pied de page", () => {
  it("une colonne par famille présente, banques sans doublon", () => {
    const colonnes = colonnesPied(CATALOGUE);
    assert.deepEqual(colonnes.map((c) => c.id), ["ingenieurs", "commerce"]);
    assert.deepEqual(colonnes[1]!.concours, ["BCE"]);
    for (const colonne of colonnes) {
      assert.equal(new Set(colonne.concours).size, colonne.concours.length);
      assert.ok(colonne.concours.length > 0);
    }
    assert.deepEqual(colonnesPied([]), []);
  });
});
