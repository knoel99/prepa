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
      ["/:path*"],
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
});
