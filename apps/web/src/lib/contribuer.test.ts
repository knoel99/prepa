import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import { DEPOT_CORRIGES_OUVERT, DEPOT_CORRIGES_URL, MCP_URL } from "./marque.ts";

describe("page Contribuer", () => {
  const page = readFileSync(new URL("../app/contribuer/page.tsx", import.meta.url), "utf8");

  it("annonce le dépôt des corrigés, fermé pour l'instant", () => {
    assert.equal(DEPOT_CORRIGES_URL, "https://github.com/knoel99/corriges-concours");
    assert.equal(DEPOT_CORRIGES_OUVERT, false);
    assert.match(page, /Bientôt/);
  });

  it("ne lie le dépôt et ne cite les licences que s'il est ouvert", () => {
    const ouvert = page.slice(page.indexOf("{DEPOT_CORRIGES_OUVERT ? ("), page.indexOf(") : ("));
    assert.match(ouvert, /CC BY 4\.0/);
    assert.match(ouvert, /MIT/);
    assert.match(ouvert, /href=\{DEPOT_CORRIGES_URL\}/);
    const ferme = page.slice(page.indexOf(") : ("));
    assert.doesNotMatch(ferme, /CC BY|MIT|DEPOT_CORRIGES_URL/);
  });

  it("décrit le signalement, la modification et la question", () => {
    for (const mot of [/Signaler une erreur/, /« Modifier »/, /Poser une question/, /compte/]) {
      assert.match(page, mot);
    }
  });

  it("explique comment brancher le serveur MCP", () => {
    assert.equal(MCP_URL, "https://sujet-corriges.ai/mcp");
    assert.match(page, /\{MCP_URL\}/);
    assert.match(page, /ChatGPT/);
  });
});
