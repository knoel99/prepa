import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { graduations, repartitionRequetes, requetesIa, syntheseAudience, type JourAudience, type TableauAudience } from "./statistiques.ts";

const jour = (j: string, visiteurs: number): JourAudience => ({
  jour: j, requetes: 100, visiteurs, pages_chargees: 3, visiteurs_plafond: 9, telechargements: 0,
  mcp: 0, mcp_outils_appeles: 0, http_5xx: 0, temps_p95_ms: 500, ia_recherche: 4, ia_entrainement: 6, moteurs: 50,
});

describe("statistiques d'audience", () => {
  it("additionne les seules familles d'IA", () => {
    assert.equal(requetesIa(jour("2026-12-19", 1)), 10);
  });

  it("garde les derniers jours et classe sur la fenêtre", () => {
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
    const s = syntheseAudience(t, 30, 2);
    assert.deepEqual(s.jours.map((j) => j.jour), ["2026-12-17", "2026-12-18", "2026-12-19"]);
    assert.equal(s.dernier?.visiteurs, 2);
    assert.equal(s.veille?.visiteurs, 3);
    assert.deepEqual(s.pages.map((p) => [p.nom, p.total]), [["/b", 4], ["/a", 3]]);
    assert.deepEqual(s.agentsIa.map((a) => a.nom), ["OAI-SearchBot"]);
    assert.deepEqual(s.mcp.map((a) => [a.nom, a.libelle]), [["mcp_outil|lire_corrige", "MCP : outil appelé"]]);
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
});
