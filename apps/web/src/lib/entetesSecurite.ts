/**
 * Politique active limitée à l'anti-iframe.
 * ponytail : pas de CSP complète (scripts, styles) — l'ancienne version Report-Only
 * n'avait aucun point de collecte ; en poser une appliquée, avec des nonces, quand un
 * besoin le justifie.
 */
const POLITIQUE_CADRES = "frame-ancestors 'none'";

export type EnteteHttp = { key: string; value: string };

export function entetesSecurite(): EnteteHttp[] {
  return [
    { key: "Strict-Transport-Security", value: "max-age=31536000; includeSubDomains" },
    { key: "X-Content-Type-Options", value: "nosniff" },
    { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
    { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
    { key: "X-Frame-Options", value: "DENY" },
    { key: "Content-Security-Policy", value: POLITIQUE_CADRES },
  ];
}
