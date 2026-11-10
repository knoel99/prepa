import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import { REDIRECTIONS_RETRAITS, redirectionsRetraits } from "./redirections.ts";

describe("redirections des pages retirées", () => {
  it("envoie chaque ancienne page vers sa remplaçante, en permanent", () => {
    const table = Object.fromEntries(REDIRECTIONS_RETRAITS.map((r) => [r.source, r.destination]));
    assert.equal(table["/tarifs"], "/soutenir");
    assert.equal(table["/abonnement/:chemin*"], "/soutenir");
    assert.equal(table["/entrainement"], "/epreuves");
    assert.equal(table["/entrainement/:chemin*"], "/epreuves");
    assert.equal(table["/cgv"], "/mentions-legales");
    assert.equal(table["/compte/depots/:chemin*"], "/compte");
    assert.ok(redirectionsRetraits().every((r) => r.permanent === true));
  });

  it("est branchée dans la config Next, et les pages n'existent plus", () => {
    const config = readFileSync(new URL("../../next.config.ts", import.meta.url), "utf8");
    assert.match(config, /redirectionsRetraits\(\)/);
    for (const page of ["tarifs", "abonnement", "entrainement", "cgv", "compte/depots"]) {
      assert.throws(() => readFileSync(new URL(`../app/${page}/page.tsx`, import.meta.url)));
    }
  });
});
