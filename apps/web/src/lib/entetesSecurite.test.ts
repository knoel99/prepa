import assert from "node:assert/strict";
import { describe, it } from "node:test";

import nextConfig from "../../next.config.ts";

const POLITIQUE_RAPPORT = [
  "default-src 'self'",
  "base-uri 'self'",
  "form-action 'self'",
  "frame-ancestors 'none'",
  "object-src 'none'",
  "script-src 'self' 'unsafe-inline' https://accounts.google.com https://appleid.cdn-apple.com",
  "style-src 'self' 'unsafe-inline' https://accounts.google.com",
  "img-src 'self' data: blob: https://accounts.google.com https://*.gstatic.com https://*.googleusercontent.com",
  "font-src 'self' data:",
  "connect-src 'self' https://accounts.google.com https://appleid.apple.com",
  "frame-src 'self' https://accounts.google.com https://appleid.apple.com",
].join("; ");

describe("en-têtes de sécurité", () => {
  it("publie HSTS, nosniff, le cadre et une CSP en rapport seulement", async () => {
    assert.equal(nextConfig.poweredByHeader, false);
    const headers = nextConfig.headers;
    if (typeof headers !== "function") {
      assert.fail("headers() manque");
    }
    const routes = await headers();
    assert.deepEqual(
      routes.map((route) => route.source),
      ["/((?!figures/corriges/|logos/).*)", "/figures/corriges/:path*", "/logos/:path*"],
    );
    const poses = routes[0]?.headers ?? [];
    const entetes = Object.fromEntries(poses.map((entete) => [entete.key, entete.value]));
    assert.equal(poses.length, Object.keys(entetes).length);
    assert.deepEqual(entetes, {
      "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
      "X-Content-Type-Options": "nosniff",
      "Referrer-Policy": "strict-origin-when-cross-origin",
      "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
      "X-Frame-Options": "DENY",
      "Content-Security-Policy": "frame-ancestors 'none'",
      "Content-Security-Policy-Report-Only": POLITIQUE_RAPPORT,
    });
    assert.equal(entetes["Content-Security-Policy"].includes("script-src"), false);
  });

  it("les figures SVG des corrigés ont leur propre CSP, sans rapport", async () => {
    const routes = await (nextConfig.headers as () => Promise<{ source: string; headers: { key: string; value: string }[] }[]>)();
    const tout = new RegExp(`^${routes[0]!.source}$`);
    assert.equal(tout.test("/figures/corriges/s_2026/a.svg"), false);
    assert.equal(tout.test("/epreuves/s_2026"), true);
    assert.equal(tout.test("/figures"), true);
    // Logos des banques : même CSP sans script que les figures.
    assert.equal(tout.test("/logos/bce.svg"), false);
    const logos = Object.fromEntries(routes[2]!.headers.map((e) => [e.key, e.value]));
    assert.equal(
      logos["Content-Security-Policy"],
      "default-src 'none'; style-src 'unsafe-inline'; font-src data:; img-src data:",
    );
    const entetes = Object.fromEntries(routes[1]!.headers.map((e) => [e.key, e.value]));
    assert.equal(
      entetes["Content-Security-Policy"],
      "default-src 'none'; style-src 'unsafe-inline'; font-src data:; img-src data:",
    );
    assert.equal(entetes["Content-Security-Policy-Report-Only"], undefined);
    assert.equal(entetes["X-Content-Type-Options"], "nosniff");
    assert.equal(entetes["Strict-Transport-Security"], "max-age=31536000; includeSubDomains");
  });
});
