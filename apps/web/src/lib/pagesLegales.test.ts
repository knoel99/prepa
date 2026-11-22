import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { EDITEUR, HEBERGEURS, LIENS_LEGAUX } from "./pagesLegales.ts";

describe("pages légales", () => {
  it("liste les deux liens dans l'ordre, sans CGV (plus aucune vente)", () => {
    assert.deepEqual(
      LIENS_LEGAUX.map((lien) => lien.href),
      ["/mentions-legales", "/confidentialite"],
    );
  });

  it("cite la LCEN pour l'éditeur et deux hébergeurs avec leur site", () => {
    assert.match(EDITEUR, /6-III-2/);
    assert.deepEqual(HEBERGEURS.map((h) => h.nom), ["Render Services, Inc.", "Cloudflare, Inc."]);
    assert.ok(HEBERGEURS.every((h) => h.url.startsWith("https://")));
  });
});
