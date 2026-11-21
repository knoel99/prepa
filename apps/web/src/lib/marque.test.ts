import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { DOMAINES_HISTORIQUES, MARQUE, redirectionsDomaine, SITE_URL } from "./marque.ts";
import { donneesOrganisation } from "./seo.ts";

/** Reproduit le filtrage de chemin des redirections (`path-to-regexp`, ancré). */
function redirige(chemin: string): boolean {
  return redirectionsDomaine().some((r) => {
    if (r.source === "/") return chemin === "/";
    const motif = /^\/:chemin\((.*)\)$/.exec(r.source)?.[1];
    return motif !== undefined && new RegExp(`^/(?:${motif})$`).test(chemin);
  });
}

describe("marque et domaine", () => {
  it("expose la marque et le domaine canonique", () => {
    assert.equal(donneesOrganisation().name, MARQUE);
    assert.equal(donneesOrganisation().url, SITE_URL);
  });

  it("redirige les anciens domaines en 301 vers le nouveau, chemin conservé", () => {
    const regles = redirectionsDomaine();
    assert.equal(regles.length, DOMAINES_HISTORIQUES.length * 2);
    for (const r of regles) {
      assert.equal(r.statusCode, 301);
      assert.ok(r.destination.startsWith(`${SITE_URL}/`));
      assert.ok(DOMAINES_HISTORIQUES.includes(r.has[0].value as (typeof DOMAINES_HISTORIQUES)[number]));
    }
    assert.ok(redirige("/"));
    assert.ok(redirige("/epreuves"));
    assert.ok(redirige("/epreuves/x-ens_mp_maths-a_2026"));
    assert.ok(redirige("/apropos"));
    assert.ok(redirige("/healthzz"));
  });

  it("ne redirige ni l'API, ni la sonde, ni les ressources de build", () => {
    for (const chemin of ["/api", "/api/auth/moi/", "/api/catalog/epreuves/", "/healthz", "/_next/static/a.js"]) {
      assert.equal(redirige(chemin), false, chemin);
    }
  });
});
