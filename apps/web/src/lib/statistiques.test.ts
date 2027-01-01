import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { FILTRES_DEFAUT, graduations, hrefStatistiques, joursHebergement, lireFiltres, margeForfait, pics, repartitionRequetes, requetesIa, syntheseAudience, type JourAudience, type JourHebergement, type TableauAudience } from "./statistiques.ts";

const jour = (j: string, visiteurs: number): JourAudience => ({
  jour: j, requetes: 100, visiteurs, pages_chargees: 3, visiteurs_plafond: 9, telechargements: 0,
  mcp: 0, mcp_outils_appeles: 0, http_5xx: 0, temps_p95_ms: 500, ia_recherche: 4, ia_entrainement: 6, moteurs: 50,
});

describe("statistiques d'audience", () => {
  it("additionne les seules familles d'IA", () => {
    assert.equal(requetesIa(jour("2026-12-19", 1)), 10);
  });

  it("garde les jours de la période et classe sur ces jours", () => {
    const t: TableauAudience = {
      jours: [jour("2026-12-19", 2), jour("2026-12-17", 1), jour("2026-12-18", 3)],
      pages: [
        { jour: "2026-12-17", page: "/vieille", vues: 50 },
        { jour: "2026-12-18", page: "/a", vues: 2 },
        { jour: "2026-12-19", page: "/a", vues: 1 },
        { jour: "2026-12-19", page: "/b", vues: 4 },
      ],
      agents: [
        { jour: "2026-12-19", famille: "ia_recherche", libelle: "IA : recherche", agent: "OAI-SearchBot", requetes: 4 },
        { jour: "2026-12-19", famille: "moteurs", libelle: "Moteurs", agent: "Googlebot", requetes: 50 },
        { jour: "2026-12-19", famille: "mcp_outil", libelle: "MCP : outil appelé", agent: "lire_corrige", requetes: 2 },
      ],
      pages_ia: [],
    };
    const tout = syntheseAudience(t);
    assert.deepEqual(tout.jours.map((j) => j.jour), ["2026-12-17", "2026-12-18", "2026-12-19"]);
    assert.deepEqual(tout.bornes, { min: "2026-12-17", max: "2026-12-19" });
    assert.equal(tout.pages[0].nom, "/vieille");
    const s = syntheseAudience(t, { ...FILTRES_DEFAUT, periode: null, du: "2026-12-18" });
    assert.equal(s.dernier?.visiteurs, 2);
    assert.equal(s.veille?.visiteurs, 3);
    assert.deepEqual(s.pages.map((p) => [p.nom, p.total]), [["/b", 4], ["/a", 3]]);
    assert.deepEqual(s.agentsIa.map((a) => a.nom), ["OAI-SearchBot"]);
    assert.deepEqual(s.mcp.map((a) => [a.nom, a.libelle]), [["mcp_outil|lire_corrige", "MCP : outil appelé"]]);
  });

  it("borne les dates du et au, et les périodes depuis le dernier jour", () => {
    const t: TableauAudience = {
      jours: ["2026-12-15", "2026-12-16", "2026-12-17", "2026-12-18"].map((j) => jour(j, 1)),
      pages: [{ jour: "2026-12-18", page: "/apres", vues: 9 }, { jour: "2026-12-16", page: "/dans", vues: 1 }],
      agents: [], pages_ia: [],
    };
    const s = syntheseAudience(t, lireFiltres({ du: "2026-12-17", au: "2026-12-16" }));
    assert.deepEqual(s.jours.map((j) => j.jour), ["2026-12-16", "2026-12-17"]);
    assert.deepEqual(s.pages.map((p) => p.nom), ["/dans"]);
    assert.deepEqual(syntheseAudience(t, lireFiltres({ periode: "7" })).jours.length, 4);
  });

  it("lit et réécrit les filtres de l'adresse", () => {
    assert.deepEqual(lireFiltres({}), FILTRES_DEFAUT);
    assert.deepEqual(lireFiltres({ periode: "constructor", affichage: "camembert", du: "2026-13-45" }), FILTRES_DEFAUT);
    assert.deepEqual(lireFiltres({ periode: "7", du: "2026-12-01" }),
      { periode: null, du: "2026-12-01", au: null, affichage: "barres" });
    assert.equal(hrefStatistiques(FILTRES_DEFAUT), "/statistiques");
    assert.equal(hrefStatistiques({ ...FILTRES_DEFAUT, periode: "tout", affichage: "courbes" }),
      "/statistiques?periode=tout&affichage=courbes");
    assert.equal(lireFiltres({ affichage: "courbes" }).affichage, "courbes");
    assert.equal(hrefStatistiques(lireFiltres({ du: "2026-12-01", au: "2026-12-05" })),
      "/statistiques?du=2026-12-01&au=2026-12-05");
  });

  it("repère un pic et l'explique par ses réseaux", () => {
    const jours = [10, 12, 9, 11, 10, 300, 12].map((v, i) => jour(`2026-12-1${i}`, v));
    jours[5] = { ...jours[5], visiteurs_une_page: 240 };
    const reseaux = [
      { jour: "2026-12-15", reseau: "Hébergeur A", pays: "CN", visiteurs: 150 },
      { jour: "2026-12-15", reseau: "Hébergeur B", pays: "US", visiteurs: 60 },
      { jour: "2026-12-15", reseau: "Fournisseur C", pays: "FR", visiteurs: 12 },
      { jour: "2026-12-14", reseau: "Autre", pays: "FR", visiteurs: 9 },
    ];
    assert.deepEqual(pics(jours, reseaux), [{
      jour: "2026-12-15", visiteurs: 300, mediane: 10,
      reseaux: [{ reseau: "Hébergeur A", pays: "CN", part: 0.5 }, { reseau: "Hébergeur B", pays: "US", part: 0.2 }],
      unePage: 0.8,
    }]);
    // Trop peu d'historique, ou trop peu de visiteurs : pas de pic.
    assert.deepEqual(pics([jour("2026-12-01", 1), jour("2026-12-02", 400)], []), []);
    assert.deepEqual(pics([1, 1, 1, 1, 40].map((v, i) => jour(`2026-12-0${i + 1}`, v)), []), []);
  });

  it("tableau vide", () => {
    const s = syntheseAudience({ jours: [], pages: [], agents: [], pages_ia: [] });
    assert.equal(s.dernier, null);
    assert.deepEqual(s.pages, []);
  });

  it("répartit les requêtes sans compter deux fois", () => {
    const j = { ...jour("2026-12-19", 1), navigateurs: 30 };
    assert.deepEqual(repartitionRequetes(j).map((r) => r.valeur), [30, 10, 50, 10]);
  });

  it("gradue l'axe sur des valeurs rondes", () => {
    assert.deepEqual(graduations(34), [0, 10, 20, 30, 40]);
    assert.deepEqual(graduations(168058), [0, 50000, 100000, 150000, 200000]);
    assert.deepEqual(graduations(0), [0, 1, 2, 3, 4]);
  });

  it("gradue l'axe d'hébergement sans écraser 0,08 vCPU", () => {
    const ticks = graduations(0.08, true);
    assert.ok(ticks[4] >= 0.08);
    assert.ok(ticks[1] < 1);
    assert.deepEqual(graduations(0.5, true)[4] >= 0.5, true);
  });
});

const heb = (jour: string, service: "front" | "api", cpu_pic: number): JourHebergement => ({
  jour, service, cpu_moy: cpu_pic / 2, cpu_pic, cpu_limite: 0.5,
  ram_moy_mo: 300, ram_pic_mo: 400, ram_limite_mo: 512, bande_passante_mo: 10,
  http_2xx: 90, http_3xx: 5, http_4xx: 4, http_5xx: 1, http_5xx_taux: 0.01,
  latence_p50_ms: 100, latence_p95_ms: 200, latence_p99_ms: 300,
  instances: 1, redemarrages: 0, echecs: 0, oom: 0,
});

describe("hébergement Render", () => {
  it("filtre l'hébergement sur la même période que l'audience", () => {
    const t: TableauAudience = {
      jours: [jour("2026-12-17", 1), jour("2026-12-18", 2), jour("2026-12-19", 3)],
      pages: [], agents: [], pages_ia: [],
      hebergement: [
        heb("2026-12-17", "front", 0.04), heb("2026-12-17", "api", 0.03),
        heb("2026-12-18", "front", 0.05), heb("2026-12-19", "front", 0.08),
        heb("2026-12-19", "api", 0.06),
      ],
    };
    const s = syntheseAudience(t, { ...FILTRES_DEFAUT, periode: null, du: "2026-12-18" });
    assert.deepEqual(s.hebergement.map((l) => `${l.jour}:${l.service}`),
      ["2026-12-18:front", "2026-12-19:front", "2026-12-19:api"]);
    assert.deepEqual(joursHebergement(s.hebergement, "api").map((l) => l.jour), ["2026-12-19"]);
    assert.equal(margeForfait(0.08, 0.5), 0.16);
    assert.equal(margeForfait(null, 0.5), null);
  });

  it("tableau sans hébergement : liste vide, audience inchangée", () => {
    const t: TableauAudience = {
      jours: [jour("2026-12-19", 2)], pages: [], agents: [], pages_ia: [],
    };
    const s = syntheseAudience(t);
    assert.deepEqual(s.hebergement, []);
    assert.equal(s.dernier?.visiteurs, 2);
    assert.deepEqual(joursHebergement(undefined, "front"), []);
  });

  it("sélectionne fin (5 min) pour ≤ 48 h, horaire (1 h) pour ≥ 7 j, et résume les séries", async () => {
    const { extraireFenetreMetriques, hrefStatistiques: hrefS, lireFenetreMetriques, resumeSerie } = await import(
      "./statistiques.ts"
    );
    assert.equal(lireFenetreMetriques({}), "24h");
    assert.equal(lireFenetreMetriques({ fenetre: "6h" }), "6h");
    assert.equal(lireFenetreMetriques({ fenetre: "invalide" }), "24h");
    assert.equal(hrefS(FILTRES_DEFAUT, "24h"), "/statistiques");
    assert.equal(hrefS(FILTRES_DEFAUT, "6h"), "/statistiques?fenetre=6h");
    assert.equal(hrefS({ ...FILTRES_DEFAUT, periode: "7" }, "7j"), "/statistiques?periode=7&fenetre=7j");

    const srv = {
      nom: "bellecopie-front",
      limites: { cpu: 0.5, ram_mo: 512 },
      fin: [
        { t: "2027-01-01T10:00:00Z", ram_mo: 200 },
        { t: "2027-01-01T18:00:00Z", ram_mo: 220 },
        { t: "2027-01-01T19:00:00Z", ram_mo: 260 },
      ],
      horaire: [
        { t: "2026-12-20T00:00:00Z", ram_mo: 190 },
        { t: "2026-12-30T00:00:00Z", ram_mo: 240 },
        { t: "2027-01-01T19:00:00Z", ram_mo: 250 },
      ],
      evenements: [
        { t: "2026-12-21T00:00:00Z", type: "deploy" as const },
        { t: "2027-01-01T18:30:00Z", type: "oom" as const },
      ],
    };

    const ex6h = extraireFenetreMetriques(srv, "6h");
    assert.ok(ex6h);
    assert.equal(ex6h.pasLibelle, "5 min");
    assert.deepEqual(
      ex6h.points.map((p) => p.ram_mo),
      [220, 260],
    );
    assert.deepEqual(
      ex6h.evenements.map((e) => e.type),
      ["oom"],
    );
    const r = resumeSerie(ex6h.points, (p) => p.ram_mo);
    assert.deepEqual(r, { actuel: 260, moyenne: 240, pic: 260, min: 220 });

    const ex7j = extraireFenetreMetriques(srv, "7j");
    assert.ok(ex7j);
    assert.equal(ex7j.pasLibelle, "1 h");
    assert.deepEqual(
      ex7j.points.map((p) => p.ram_mo),
      [240, 250],
    );
  });
});

