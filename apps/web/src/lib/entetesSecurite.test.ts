import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { entetesSecuritePour } from "../serveur/routage.ts";

describe("en-têtes de sécurité", () => {
  it("publie HSTS, nosniff et la CSP anti-iframe", () => {
    const poses = entetesSecuritePour("/epreuves/s_2026");
    const entetes = Object.fromEntries(poses.map((entete) => [entete.key, entete.value]));
    assert.equal(poses.length, Object.keys(entetes).length);
    assert.deepEqual(entetes, {
      "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
      "X-Content-Type-Options": "nosniff",
      "Referrer-Policy": "strict-origin-when-cross-origin",
      "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
      "X-Frame-Options": "DENY",
      "Content-Security-Policy": "frame-ancestors 'none'",
    });
    assert.equal(entetes["Content-Security-Policy"]!.includes("script-src"), false);
  });

  it("les figures SVG des corrigés et les logos ont leur propre CSP sans script", () => {
    const cspFigure = "default-src 'none'; style-src 'unsafe-inline'; font-src data:; img-src data:";
    for (const chemin of ["/figures/corriges/s_2026/a.svg", "/logos/bce.svg"]) {
      const entetes = Object.fromEntries(entetesSecuritePour(chemin).map((e) => [e.key, e.value]));
      assert.equal(entetes["Content-Security-Policy"], cspFigure, chemin);
      assert.equal(entetes["X-Content-Type-Options"], "nosniff", chemin);
      assert.equal(entetes["Strict-Transport-Security"], "max-age=31536000; includeSubDomains", chemin);
    }
    const pageFigures = Object.fromEntries(entetesSecuritePour("/figures").map((e) => [e.key, e.value]));
    assert.equal(pageFigures["Content-Security-Policy"], "frame-ancestors 'none'");
  });
});
