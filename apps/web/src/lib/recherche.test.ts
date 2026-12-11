import assert from "node:assert/strict";
import { describe, it } from "node:test";

import fc from "fast-check";

import { toutSupprimer, type EtatFiltres } from "./filtres.ts";
import {
  ajoutees,
  disciplinesFiche,
  colonnesPied,
  documentsFiche,
  effectifsFamilles,
  facettes,
  menusPage,
  filieresFiche,
  filtrer,
  lignesCarte,
  motsRecherche,
  normaliser,
  numerosPages,
  ongletsFiche,
  paginer,
  recentes,
  regrouperSessions,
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

describe("menu et pied de page gardés par instantané", () => {
  it("un même instantané rend le même résultat sans recalcul ; un nouveau le recalcule", () => {
    assert.equal(colonnesPied(CATALOGUE), colonnesPied(CATALOGUE));
    assert.equal(effectifsFamilles(CATALOGUE), effectifsFamilles(CATALOGUE));
    const copie = [...CATALOGUE];
    assert.notEqual(effectifsFamilles(copie), effectifsFamilles(CATALOGUE));
    assert.deepEqual(effectifsFamilles(copie), effectifsFamilles(CATALOGUE));
  });
});

describe("normaliser gardé en mémoire", () => {
  it("rend la même valeur au second appel", () => {
    for (const v of ["Centrale-Supélec", "  Maths A ", "Œuvre — Été", "MP-MPI"]) {
      const premier = normaliser(v);
      assert.equal(normaliser(v), premier);
    }
    assert.equal(normaliser("Centrale-Supélec"), "centrale supelec");
  });
});

describe("menus envoyés avec la page", () => {
  it("ne garde des épreuves que celles choisies, par slug ou libellé", () => {
    const complets = facettes(CATALOGUE, etat());
    assert.ok(complets.matiere.length > 1);
    assert.deepEqual(menusPage(complets, etat()).matiere, []);
    const choisie = complets.matiere[0]!;
    for (const valeur of [choisie.valeur, choisie.libelle]) {
      const menus = menusPage(complets, etat({ matiere: [valeur] }));
      assert.deepEqual(menus.matiere, [choisie]);
      assert.deepEqual(menus.concours, complets.concours);
    }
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
    assert.deepEqual(lignesCarte(CATALOGUE[0]!), {
      badge: "Corrigé guidé", titre: "Maths A", filiere: "MP", session: 2024, note: null, banque: "X-ENS",
    });
    // Sujet seul : pas de badge ; l'année, déjà en gras, suffit à dater la fiche.
    assert.deepEqual(lignesCarte(CATALOGUE[3]!), {
      badge: null, titre: "Physique-chimie 1", filiere: "MP", session: 2026, note: "Sujet seul", banque: "Centrale-Supélec",
    });
    assert.equal(lignesCarte(CATALOGUE[4]!).note, null, "sujet et rapport sans corrigé : rien à signaler");
    assert.equal(lignesCarte(CATALOGUE[5]!).badge, "Copie IA");
    assert.equal(lignesCarte({ ...CATALOGUE[5]!, rapport: false }).note, "Sans rapport du jury");
    assert.equal(lignesCarte({ ...CATALOGUE[5]!, rapport: false, annee: 2026 }).note, "Rapport à paraître");
    assert.equal(lignesCarte({ ...CATALOGUE[0]!, corrige_guide: false }).badge, null, "un corrigé brut seul ne fait pas de badge");
    assert.equal(lignesCarte(CATALOGUE[0]!, { sansBanque: true }).banque, null);
  });

  it("aucune carte ne répète « Sujet et rapport », « Corrigé disponible » ni « Nouveau »", () => {
    fc.assert(
      fc.property(
        fc.record({ sujet: fc.boolean(), rapport: fc.boolean(), corrige_brut: fc.boolean(), corrige_guide: fc.boolean(), copie_ia: fc.boolean(), annee: fc.integer({ min: 2010, max: 2026 }) }),
        (drapeaux) => {
          const textes = Object.values(lignesCarte(fiche({ slug: "s", ...drapeaux }))).map(String);
          return textes.every((t) => !/Sujet et rapport|Corrigé disponible|Corrigé guidé et brut|Nouveau/.test(t));
        },
      ),
    );
  });

  it("vue Sessions : une tuile par concours · filière · session, dans l'ordre du tri", () => {
    const fiches = [
      fiche({ slug: "ccinp_mp_maths-1_2025", concours: "CCINP", matiere_libelle: "Maths 1", annee: 2025, corrige_guide: true }),
      fiche({ slug: "x-ens_mp_maths-a_2024", annee: 2024 }),
      fiche({ slug: "ccinp_mp_physique_2025", concours: "CCINP", matiere_libelle: "Physique", annee: 2025 }),
      fiche({ slug: "ccinp_pc_chimie_2025", concours: "CCINP", filiere: "PC", filiere_libelle: "PC", matiere_libelle: "Chimie", annee: 2025 }),
      fiche({ slug: "ccinp_mp_info_2026", concours: "CCINP", matiere_libelle: "Info", annee: 2026, rapport: false }),
    ];
    const groupes = regrouperSessions(fiches);
    assert.deepEqual(groupes.map((g) => [g.concours, g.filiere, g.session, g.fiches.map((f) => f.slug)]), [
      ["CCINP", "MP", 2025, ["ccinp_mp_maths-1_2025", "ccinp_mp_physique_2025"]],
      ["X-ENS", "MP", 2024, ["x-ens_mp_maths-a_2024"]],
      ["CCINP", "PC", 2025, ["ccinp_pc_chimie_2025"]],
      ["CCINP", "MP", 2026, ["ccinp_mp_info_2026"]],
    ]);
    assert.equal(groupes[0]!.synthese, "1 corrigé guidé sur 2");
    assert.equal(groupes[1]!.synthese, null, "rien d'utile à dire : pas de ligne grise");
    assert.equal(groupes[3]!.synthese, "Rapport du jury à paraître");
    assert.equal(new Set(groupes.map((g) => g.cle)).size, groupes.length);
  });

  it("propriété : chaque fiche dans exactement une tuile, une tuile par en-tête", () => {
    fc.assert(
      fc.property(fc.subarray(CATALOGUE), (fiches) => {
        const groupes = regrouperSessions(fiches);
        const vus = groupes.flatMap((g) => g.fiches.map((f) => f.slug));
        const entetes = groupes.map((g) => `${g.concours}·${g.filiere}·${g.session}`);
        return vus.length === fiches.length && new Set(vus).size === vus.length && new Set(entetes).size === entetes.length;
      }),
    );
  });

  it("vue Sessions : la synthèse signale le format guidé même pour une seule épreuve", () => {
    const fiches = [fiche({ slug: "guide", corrige_guide: true })];
    assert.equal(regrouperSessions(fiches)[0]!.synthese, "1 corrigé guidé sur 1");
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

  it("ajoutées : date d'ajout décroissante, repli sur la session sans date", () => {
    const avecDates = [
      fiche({ slug: "ancienne", annee: 2026, ajoute_le: "2026-01-05" }),
      fiche({ slug: "recente", annee: 2020, ajoute_le: "2026-11-20" }),
      fiche({ slug: "sans-date", annee: 2025 }),
    ];
    assert.deepEqual(slugs(ajoutees(avecDates, 2)), ["recente", "ancienne"]);
    // Sans aucune date d'ajout, on retombe sur la session décroissante.
    assert.deepEqual(slugs(ajoutees(CATALOGUE, 2)), [
      "centrale-supelec_mp_physique-chimie-1_2026",
      "centrale-supelec_pc_maths-1_2026",
    ]);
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

describe("disciplines (filtre Matière)", () => {
  const de = (matiere_libelle: string, filiere_libelle = "MP") =>
    disciplinesFiche(fiche({ slug: matiere_libelle, matiere_libelle, filiere_libelle }));

  it("range les intitulés d'épreuve en grandes matières", () => {
    assert.deepEqual(de("Maths 2"), ["maths"]);
    assert.deepEqual(de("Physique-chimie (spécialité) — jour 1"), ["physique", "chimie"]);
    assert.deepEqual(de("LLCER anglais (spécialité)"), ["langues"]);
    assert.deepEqual(de("Sciences industrielles B"), ["ingenieur"]);
    assert.deepEqual(de("Épreuves écrites de spécialité hors mathématiques"), ["autres"]);
  });

  it("ITRF : « ingénieur-e » est un grade ; sans mot-clé, la lettre de BAP décide", () => {
    assert.deepEqual(de("A3A43 — admissibilité — Assistant-e ingénieur-e en biologie, sciences de la vie et de la terre", ""), ["biologie"]);
    assert.deepEqual(de("E3B42 — admissibilité — Gestionnaire d'infrastructures", ""), ["informatique"]);
    assert.deepEqual(de("G3B47 — admissibilité — Gestionnaire logistique", ""), ["autres"]);
  });

  it("enseignement : la filière (discipline) décide quand l'intitulé est muet", () => {
    assert.deepEqual(de("Épreuve disciplinaire (bac+5)", "Maths"), ["maths"]);
  });

  it("bac technologique, brevet, concours : la série, le concours ou la famille ITRF décident", () => {
    const hors = "Épreuves écrites de spécialité hors mathématiques";
    assert.deepEqual(de(hors, "STMG"), ["economie"]);
    assert.deepEqual(de(`${hors} — st2s sciences et techniques sanitaires et soc`, "ST2S"), ["sante"]);
    assert.deepEqual(de(`${hors} — s2tmd culture et sciences musicales`, "S2TMD"), ["arts"]);
    // La série nommée dans l'intitulé ne fait pas d'une épreuve de maths une épreuve de STL.
    assert.deepEqual(de("Mathématiques — Métropole (candidats libres) STI2D & STL", "STL"), ["maths"]);
    const sciences = (concours: string) =>
      disciplinesFiche(fiche({ slug: `sciences-${concours}`, concours, matiere_libelle: "Sciences", filiere_libelle: "Générale" }));
    assert.deepEqual(sciences("DNB"), ["physique", "chimie", "biologie", "ingenieur"]);
    assert.deepEqual(sciences("ENS Louis-Lumière"), ["physique"]);
    const evc = fiche({ slug: "evc", concours: "EVC praticiens diplômés hors UE", filiere_libelle: "Multispécialités", matiere_libelle: "Pratiques" });
    assert.deepEqual(disciplinesFiche(evc), ["sante"]);
    assert.deepEqual(de("G4A46 — admissibilité — annexe 1 univ Savoie Mont Blanc", ""), ["ingenieur"]);
    assert.deepEqual(de("G4B49 — admissibilité — Chef-fe de cuisine / cuisinier-ère", ""), ["autres"]);
  });

  it("la table de l'API l'emporte sur les mots-clés ; un identifiant inconnu est écarté", () => {
    const tableau = fiche({ slug: "t", matiere_libelle: "Langue vivante", disciplines: ["langues", "inconnue"] });
    assert.deepEqual(disciplinesFiche(tableau), ["langues"]);
    const capes = fiche({ slug: "c", concours: "CAPES", filiere_libelle: "Physique", matiere_libelle: "Épreuve disciplinaire (bac+5)", disciplines: ["physique", "chimie"] });
    assert.deepEqual(disciplinesFiche(capes), ["physique", "chimie"]);
    // Table vide (épreuve inconnue de l'API) : on devine.
    assert.deepEqual(disciplinesFiche(fiche({ slug: "v", matiere_libelle: "Maths 2", disciplines: [] })), ["maths"]);
  });

  it("un mot-clé ne déborde pas sur un autre sens", () => {
    assert.deepEqual(de("Langue vivante"), ["langues"]);
    assert.deepEqual(de("Maths technologiques", "ECT"), ["maths"]);
    assert.deepEqual(de("Mathématiques — Polynésie Biotechnologies", "STL"), ["maths"]);
    assert.deepEqual(de("B3B42 — admissibilité — Assistant-e ingénieur-e en synthèse chimique", ""), ["chimie"]);
    assert.deepEqual(de("F4A41 — admissibilité — Technicien-ne d'information documentaire et de collections patrimoniales", ""), ["autres"]);
    // ITRF : le nom de l'établissement, au milieu, ne compte pas.
    assert.deepEqual(de("J4C42 — admissibilité — univ Polynésie française — Technicien-ne en gestion administrative", ""), ["economie"]);
    assert.deepEqual(de("A4B44 — admission — Muséum National d'Histoire naturelle — Technicien-ne en expérimentation animale", ""), ["biologie"]);
    const castor = fiche({ slug: "castor", concours: "Castor informatique", filiere_libelle: "Défi individuel", matiere_libelle: "Ranger ses photos" });
    assert.deepEqual(disciplinesFiche(castor), ["informatique"]);
    assert.deepEqual(de("SES (spécialité) — jour 1", "Générale"), ["economie"]);
  });

  it("le filtre et ses effectifs vont ensemble", () => {
    const lot = [
      fiche({ slug: "a", matiere_libelle: "Maths 1" }),
      fiche({ slug: "b", matiere_libelle: "Physique-chimie" }),
      fiche({ slug: "c", matiere_libelle: "Anglais" }),
    ];
    const etat = { ...toutSupprimer(), discipline: ["chimie"] };
    assert.deepEqual(filtrer(lot, etat).map((f) => f.slug), ["b"]);
    const menu = facettes(lot, etat).discipline;
    assert.equal(menu.find((o) => o.valeur === "physique")?.nombre, 1);
    assert.equal(menu.find((o) => o.valeur === "maths")?.nombre, 1);
  });
});
