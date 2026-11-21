import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  alignerMatieres,
  correspondFiltreListe,
  effacerFiltres,
  estCatalogueEntier,
  etatDesFiltres,
  cibleAncienCatalogue,
  hrefFiltres,
  hrefPage,
  idsPlans,
  libelleOptionFiltre,
  lireFiltres,
  optionsDepuisFacettes,
  optionsFiltres,
  parametresCatalogue,
  retirerTag,
  serialiserFiltres,
  tagsActifs,
  toutSupprimer,
  validerPanneau,
  type EtatFiltres,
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
    copies_commentees: [],
    nb_copies: 0,
    has_corrige: false,
    sujet_url: null,
    rapport_url: null,
  };
}

describe("sessions du catalogue", () => {
  it("affiche toutes les sessions sans paramètre et reconnaît l’annuaire entier", () => {
    const etat = etatDesFiltres(lireFiltres({}));
    assert.deepEqual(tagsActifs(etat, [2026, 2024]), []);
    assert.equal(parametresCatalogue(etat, 1)?.has("annee"), false);
    assert.equal(estCatalogueEntier(etat, [2026, 2024]), true);
  });

  it("une année explicite, y compris la plus récente, réduit les résultats", () => {
    const etat = etatDesFiltres(lireFiltres({ annee: "2026" }));
    assert.equal(parametresCatalogue(etat, 1)?.get("annee"), "2026");
    assert.deepEqual(tagsActifs(etat, [2026, 2024]), [{ cle: "annee", valeur: "2026", libelle: "2026" }]);
    assert.equal(estCatalogueEntier(etat, [2026, 2024]), false);
  });

  it("les années toutes illisibles ne désactivent pas la sélection", () => {
    assert.equal(parametresCatalogue(etatDesFiltres(lireFiltres({ annee: "20" })), 1), null);
  });
});

const CLES_URL = ["concours", "filiere", "matiere", "annee", "q", "corrige"];

function etatVide(): EtatFiltres {
  return { concours: [], filiere: [], matiere: [], annees: [], q: "", corrige: false };
}

function fiche(
  concours: string,
  filiere: string,
  matiere: string,
  annee: number,
  corrige = false,
): EpreuveList {
  return {
    ...epreuve(annee),
    slug: `${concours}-${filiere}-${matiere}-${annee}`,
    concours,
    filiere,
    matiere,
    has_corrige: corrige,
  };
}

describe("filtres à plusieurs valeurs", () => {
  it("conserve la galerie dans les liens sans la transmettre à l’API", () => {
    const etat = etatDesFiltres(lireFiltres({ affichage: "galerie", q: "maths", filiere: "MP" }));
    assert.equal(hrefPage(etat, 2), "/epreuves?filiere=MP&q=maths&affichage=galerie&page=2");
    assert.equal(hrefFiltres(effacerFiltres(etat)), "/epreuves?q=maths&affichage=galerie");
    assert.equal(parametresCatalogue(etat, 2)?.has("affichage"), false);
    assert.equal(hrefFiltres(etatDesFiltres(lireFiltres({ affichage: "inconnu" }))), "/epreuves");
  });

  it("lit toutes les valeurs répétées d'une même clé", () => {
    const etat: EtatFiltres = {
      concours: ["X-ENS", "Centrale"],
      filiere: [],
      matiere: [],
      annees: ["2024", "2023"],
      q: "",
      corrige: false,
    };
    const serie = serialiserFiltres(etat);
    const params = new URLSearchParams(serie);
    assert.deepEqual(params.getAll("annee"), ["2024", "2023"]);
    assert.deepEqual(params.getAll("concours"), ["X-ENS", "Centrale"]);
    assert.equal(serie.includes(","), false);
    for (const cle of new Set(params.keys())) assert.ok(CLES_URL.includes(cle));

    const lecture = lireFiltres({
      annee: params.getAll("annee"),
      concours: params.getAll("concours"),
    });
    assert.deepEqual(lecture.annees, ["2024", "2023"]);
    assert.deepEqual(lecture.concours, ["X-ENS", "Centrale"]);
    assert.equal(lecture.annee, "2024");
    const demandes = parametresCatalogue(etatDesFiltres(lecture), 1);
    assert.deepEqual(demandes?.getAll("annee"), ["2024", "2023"]);
    assert.deepEqual(demandes?.getAll("concours"), ["X-ENS", "Centrale"]);

    const une = lireFiltres({ annee: "2022", concours: "X-ENS", q: "maths", corrige: "1" });
    assert.deepEqual(une.annees, ["2022"]);
    const unePage = parametresCatalogue(etatDesFiltres(une), 2);
    assert.equal(unePage?.get("annee"), "2022");
    assert.equal(unePage?.get("concours"), "X-ENS");
    assert.equal(unePage?.get("q"), "maths");
    assert.equal(unePage?.get("corrige"), "1");
    assert.equal(unePage?.get("page"), "2");
  });

  it("une croix retire un tag, sans valider le panneau", () => {
    const annees = [2026, 2024, 2023, 2010];
    const etat: EtatFiltres = {
      concours: ["X-ENS", "Centrale"],
      filiere: ["MP"],
      matiere: [],
      annees: ["2024", "2023"],
      q: "Fourier",
      corrige: true,
    };
    const tags = tagsActifs(etat, annees);
    const annee2023 = tags.find((tag) => tag.cle === "annee" && tag.valeur === "2023");
    const centrale = tags.find((tag) => tag.cle === "concours" && tag.valeur === "Centrale");
    const recherche = tags.find((tag) => tag.cle === "q");
    const corrige = tags.find((tag) => tag.cle === "corrige");
    assert.ok(annee2023);
    assert.ok(centrale);
    assert.ok(recherche);
    assert.ok(corrige);
    assert.equal(corrige.libelle, "Avec corrigé");

    const sansAnnee = retirerTag(etat, annee2023);
    assert.deepEqual(sansAnnee.annees, ["2024"]);
    assert.equal(
      tagsActifs(sansAnnee, annees).some((tag) => tag.cle === "annee" && tag.valeur === "2023"),
      false,
    );
    assert.deepEqual(retirerTag(etat, centrale).concours, ["X-ENS"]);
    assert.equal(retirerTag(etat, recherche).q, "");
    assert.equal(
      tagsActifs(retirerTag(etat, recherche), annees).some((tag) => tag.cle === "q"),
      false,
    );
    assert.equal(retirerTag(etat, corrige).corrige, false);
    assert.equal(
      tagsActifs(retirerTag(etat, corrige), annees).some((tag) => tag.cle === "corrige"),
      false,
    );

    const derniere = retirerTag({ ...etatVide(), annees: ["2014"] }, { cle: "annee", valeur: "2014" });
    assert.deepEqual(derniere.annees, []);
    assert.deepEqual(tagsActifs(derniere, annees), []);
    assert.equal(parametresCatalogue(derniere, 1)?.has("annee"), false);
  });

  it("changer un concours retire la filière et la matière, en gardant les sessions", () => {
    const etat: EtatFiltres = { ...etatVide(), concours: ["X-ENS"], filiere: ["MP"], matiere: ["Maths A"], annees: ["2024"] };
    const suivant = validerPanneau(etat, "concours", ["BCE"]);
    assert.deepEqual(suivant.concours, ["BCE"]);
    assert.deepEqual(suivant.filiere, []);
    assert.deepEqual(suivant.matiere, []);
    assert.deepEqual(suivant.annees, ["2024"]);
    assert.deepEqual(validerPanneau(etat, "filiere", ["PC"]).matiere, []);
  });

  it("combine les documents et garde les formats dans une même sélection", () => {
    const etat = etatDesFiltres(lireFiltres({
      sujet: "1", rapport: "1", format_corrige: ["guide", "brut", "inconnu"],
    }));
    const params = parametresCatalogue(etat, 1);
    assert.equal(params?.get("sujet"), "1");
    assert.equal(params?.get("rapport"), "1");
    assert.equal(params?.get("corrige"), "1");
    assert.deepEqual(params?.getAll("format_corrige"), ["guide", "brut"]);
    assert.equal(hrefFiltres(retirerTag(etat, { cle: "format_corrige", valeur: "guide" })),
      "/epreuves?sujet=1&rapport=1&corrige=1&format_corrige=brut");
  });

  it("envoie chaque valeur répétée, et le corrigé à part", () => {
    const etat: EtatFiltres = {
      concours: ["X-ENS", "Centrale"],
      filiere: ["MP"],
      matiere: ["Maths A"],
      annees: ["2024", "2023"],
      q: "",
      corrige: false,
    };
    const params = parametresCatalogue(etat, 1);
    assert.deepEqual(params?.getAll("concours"), ["X-ENS", "Centrale"]);
    assert.deepEqual(params?.getAll("filiere"), ["MP"]);
    assert.deepEqual(params?.getAll("matiere"), ["Maths A"]);
    assert.deepEqual(params?.getAll("annee"), ["2024", "2023"]);
    assert.equal(params?.get("corrige"), null);
    assert.equal(parametresCatalogue({ ...etat, corrige: true }, 1)?.get("corrige"), "1");
    assert.equal(parametresCatalogue({ ...etat, q: "Centrale" }, 1)?.get("q"), "Centrale");
  });

  it("affiche X-ENS une seule fois et retrouve x comme X-ENS", () => {
    const epreuves = [
      fiche("x", "MP", "Physique", 2026),
      fiche("x-ens", "MP", "Informatique", 2026),
      fiche("X-ENS", "MP", "Maths A", 2026),
      fiche("mines-ponts", "MP", "Chimie", 2026),
      fiche("centrale-supelec", "MP", "Maths", 2026),
      fiche("ccinp", "MP", "Maths", 2026),
    ];
    assert.deepEqual(optionsFiltres(epreuves).concours, [
      "X-ENS",
      "Mines-Ponts",
      "Centrale-Supélec",
      "CCINP",
    ]);
    const etat: EtatFiltres = { ...etatVide(), concours: ["x-ens"] };
    assert.equal(tagsActifs(etat, [2026])[0]?.libelle, "X-ENS");
    assert.equal(parametresCatalogue(etat, 1)?.get("concours"), "x-ens");
    assert.deepEqual(
      retirerTag({ ...etat, concours: ["x", "x-ens", "mines-ponts"] }, { cle: "concours", valeur: "x" })
        .concours,
      ["mines-ponts"],
    );
  });

  it("affiche MP une seule fois et croise concours et filière", () => {
    const epreuves = [
      fiche("X-ENS", "mp", "Maths A", 2026),
      fiche("X-ENS", "MP", "Physique", 2026),
      fiche("X-ENS", "mp-mpi", "Info", 2026),
      fiche("X-ENS", "pc", "Chimie", 2026),
      fiche("Centrale", "MP", "Maths", 2026),
      fiche("HEC", "ecg", "Maths", 2026),
    ];
    const annees = [2026];
    const avecCommune = [
      ...epreuves,
      fiche("ccinp", "mp", "français-philosophie", 2026),
      fiche("ccinp", "mp-mpi-pc-psi-tpc-tsi", "français-philosophie", 2026),
    ];
    assert.deepEqual(optionsFiltres(avecCommune).filieres, [
      "ECG",
      "MP",
      "MPI",
      "PC",
      "PSI",
      "TPC",
      "TSI",
    ]);
    assert.equal(optionsFiltres(avecCommune).filieres.includes("MP-MPI"), false);
    const etatMp: EtatFiltres = { ...etatVide(), filiere: ["mp"] };
    assert.equal(tagsActifs(etatMp, annees)[0]?.libelle, "MP");
    assert.equal(parametresCatalogue({ ...etatVide(), filiere: ["MP"] }, 1)?.get("filiere"), "MP");
    const croise: EtatFiltres = { ...etatVide(), concours: ["X-ENS"], filiere: ["MP"] };
    const croisement = parametresCatalogue(croise, 1);
    assert.equal(croisement?.get("concours"), "X-ENS");
    assert.equal(croisement?.get("filiere"), "MP");
    assert.deepEqual(
      optionsDepuisFacettes({
        concours: ["X-ENS"],
        filieres: ["mp", "mp-mpi", "pc"],
        matieres: [],
        annees: [2024, 2026],
        avec_corrige: false,
      }).filieres,
      ["MP", "MPI", "PC"],
    );
    assert.deepEqual(
      optionsDepuisFacettes({
        concours: ["x", "Centrale"],
        filieres: ["MP"],
        matieres: [],
        annees: [2026],
        avec_corrige: false,
      }).concours,
      ["X-ENS", "Centrale"],
    );
    assert.deepEqual(
      retirerTag({ ...etatVide(), filiere: ["mp", "MP", "pc"] }, { cle: "filiere", valeur: "MP" }).filiere,
      ["pc"],
    );
  });
});

describe("barre d'outils : Effacer et compteurs", () => {
  it("Effacer vide les pastilles et le corrigé mais garde la recherche", () => {
    const etat: EtatFiltres = {
      concours: ["X-ENS"],
      filiere: ["MP"],
      matiere: ["Maths A"],
      annees: ["2024"],
      q: "maths",
      corrige: true,
    };
    assert.deepEqual(effacerFiltres(etat), { ...toutSupprimer(), q: "maths" });
    assert.equal(hrefFiltres(effacerFiltres(etat)), "/epreuves?q=maths");
  });

});

describe("menu de filtre : libellé et recherche", () => {
  it("affiche le libellé de la matière et garde l'identifiant", () => {
    assert.equal(libelleOptionFiltre("matiere", "composition-francaise"), "Composition française");
    assert.equal(libelleOptionFiltre("matiere", "chimie-a"), "Chimie A");
    assert.equal(libelleOptionFiltre("matiere", "Maths A"), "Maths A");
    assert.equal(libelleOptionFiltre("annee", "2024"), "2024");
  });

  it("« français », « francais » et « FRANÇAIS » trouvent Composition française", () => {
    const menu = [
      { identifiant: "chimie-a", libelle: "Chimie A" },
      { identifiant: "composition-francaise", libelle: "Composition française" },
      { identifiant: "maths-a", libelle: "Maths A" },
    ];
    const affiche = libelleOptionFiltre("matiere", "composition-francaise");
    assert.equal(affiche, "Composition française");
    for (const requete of ["français", "francais", "FRANÇAIS"]) {
      const trouves = menu.filter((option) =>
        correspondFiltreListe(option.libelle, option.identifiant, requete),
      );
      assert.deepEqual(
        trouves.map((option) => option.libelle),
        ["Composition française"],
      );
      assert.equal(correspondFiltreListe(affiche, "composition-francaise", requete), true);
      assert.equal(correspondFiltreListe("Chimie A", "chimie-a", requete), false);
    }
  });
});

describe("valeurs de filtre publiées", () => {
  const stock = [
    fiche("X-ENS", "MP", "Maths A", 2026),
    fiche("X-ENS", "PC", "maths-a", 2026),
    fiche("X-ENS", "MP", "maths-b", 2026),
    fiche("banque-pt", "MP", "physique-b---chimie", 2026),
    fiche("banque-pt", "MP", "physique-b---thermodynamique", 2026),
    fiche("hec", "ECG", "esh", 2026),
    fiche("hec", "ECG", "hggmc", 2026),
    fiche("agro-veto", "BCPST", "svt", 2026),
    fiche("banque-pt", "MP", "physique-et-si", 2026),
    fiche("ccinp", "MP", "composition-francaise", 2026),
    fiche("agro-veto", "TB", "Chimie", 2026),
  ];

  it("ne garde qu'un Maths A, sous le slug stable", () => {
    assert.equal(optionsFiltres(stock).matieres.includes("maths-a"), true);
    assert.equal(optionsFiltres(stock).matieres.includes("Maths A"), false);
    assert.deepEqual(alignerMatieres(["Maths A", "maths-a"], optionsFiltres(stock).matieres), [
      "maths-a",
    ]);
    for (const demande of ["maths-a", "Maths A"]) {
      assert.equal(parametresCatalogue({ ...etatVide(), matiere: [demande] }, 1)?.get("matiere"), demande);
    }
    const doubles = { ...etatVide(), matiere: ["Maths A", "maths-a"] };
    const tags = tagsActifs(doubles, [2026]).filter((tag) => tag.cle === "matiere");
    assert.equal(tags.length, 1);
    assert.equal(tags[0]?.libelle, "Maths A");
    assert.deepEqual(retirerTag(doubles, { cle: "matiere", valeur: "Maths A" }).matiere, []);
  });

  it("affiche les libellés de Physique B et les sigles", () => {
    const libelles = new Map(
      optionsFiltres(stock).matieres.map((valeur) => [valeur, libelleOptionFiltre("matiere", valeur)]),
    );
    assert.equal(libelles.get("physique-b---chimie"), "Physique B – Chimie");
    assert.equal(libelles.get("physique-b---thermodynamique"), "Physique B – Thermodynamique");
    assert.equal(libelles.get("esh"), "ESH");
    assert.equal(libelles.get("hggmc"), "HGGMC");
    assert.equal(libelles.get("svt"), "SVT");
    assert.equal(libelles.get("physique-et-si"), "Physique et SI");
    assert.equal(libelles.get("composition-francaise"), "Composition française");
  });

  it("« francais », « française » et « FRANÇAIS » partent tels quels", () => {
    for (const q of ["francais", "française", "FRANÇAIS"]) {
      assert.equal(parametresCatalogue({ ...etatVide(), q }, 1)?.get("q"), q);
    }
  });
});

describe("ancienne adresse du catalogue", () => {
  it("ne redirige l'accueil que si un filtre de catalogue est présent", () => {
    assert.equal(cibleAncienCatalogue({}), null);
    assert.equal(cibleAncienCatalogue({ utm: "campagne" }), null);
    assert.equal(cibleAncienCatalogue({ q: "" }), null);
    assert.equal(cibleAncienCatalogue({ q: "maths" }), "/epreuves?q=maths");
    assert.equal(
      cibleAncienCatalogue({ annee: ["2024", "2023"], page: "2" }),
      "/epreuves?annee=2024&annee=2023&page=2",
    );
    assert.equal(hrefPage({ ...etatVide(), annees: ["2024"] }, 2), "/epreuves?annee=2024&page=2");
    assert.equal(hrefPage(etatVide(), 1), "/epreuves");
  });
});

describe("plan du site", () => {
  it("compte une page par tranche, sans plafond", () => {
    assert.deepEqual(idsPlans(0, 100), []);
    assert.equal(idsPlans(100, 100).length, 1);
    assert.equal(idsPlans(101, 100).length, 2);
    assert.equal(idsPlans(5001, 100).length, 51);
  });
});
