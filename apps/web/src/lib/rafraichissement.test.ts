import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { issueDuRafraichissement } from "./rafraichissement.ts";

describe("rafraîchissement de session", () => {
  it("abandonne le corps d'un 401 sans attendre la fin du flux", async () => {
    let annule = false;
    const flux = new ReadableStream({
      pull() {
        return new Promise(() => {});
      },
      cancel() {
        annule = true;
      },
    });
    const debut = Date.now();
    const issu = await issueDuRafraichissement(new Response(flux, { status: 401 }));
    assert.equal(issu.ok, false);
    if (!issu.ok) assert.equal(issu.effacer, true);
    assert.equal(annule, true);
    assert.ok(Date.now() - debut < 500);
  });

  it("retient le nouveau jeton d'accès et le refresh tourné", async () => {
    const issu = await issueDuRafraichissement(
      Response.json({ access: "nouveau-access", refresh: "nouveau-refresh" }),
    );
    assert.deepEqual(issu, { ok: true, access: "nouveau-access", refresh: "nouveau-refresh" });
  });

  it("ne prend pas un 502 pour une session morte", async () => {
    const issu = await issueDuRafraichissement(Response.json({ detail: "bad gateway" }, { status: 502 }));
    assert.deepEqual(issu, { ok: false, effacer: false });
  });
});
