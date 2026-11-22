import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { LIENS_LEGAUX } from "./pagesLegales.ts";

describe("pages légales", () => {
  it("liste les deux liens dans l'ordre, sans CGV (plus aucune vente)", () => {
    assert.deepEqual(
      LIENS_LEGAUX.map((lien) => lien.href),
      ["/mentions-legales", "/confidentialite"],
    );
  });
});
