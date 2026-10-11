type DirectiveCsp = {
  nom: string;
  sources: readonly string[];
};

/**
 * Politique active limitée à l'anti-iframe.
 * Le reste est en Report-Only : l'appliquer bloquerait les scripts inline de
 * Next, les attributs `style` de KaTeX et le script du bouton Google.
 */
const POLITIQUE_CADRES = "frame-ancestors 'none'";

const GOOGLE = "https://accounts.google.com";
const APPLE_SCRIPT = "https://appleid.cdn-apple.com";
const APPLE_AUTH = "https://appleid.apple.com";

const DIRECTIVES_RAPPORT: readonly DirectiveCsp[] = [
  { nom: "default-src", sources: ["'self'"] },
  { nom: "base-uri", sources: ["'self'"] },
  { nom: "form-action", sources: ["'self'"] },
  { nom: "frame-ancestors", sources: ["'none'"] },
  { nom: "object-src", sources: ["'none'"] },
  {
    nom: "script-src",
    sources: ["'self'", "'unsafe-inline'", GOOGLE, APPLE_SCRIPT],
  },
  { nom: "style-src", sources: ["'self'", "'unsafe-inline'", GOOGLE] },
  {
    nom: "img-src",
    sources: [
      "'self'",
      "data:",
      "blob:",
      GOOGLE,
      "https://*.gstatic.com",
      "https://*.googleusercontent.com",
    ],
  },
  { nom: "font-src", sources: ["'self'", "data:"] },
  { nom: "connect-src", sources: ["'self'", GOOGLE, APPLE_AUTH] },
  { nom: "frame-src", sources: ["'self'", GOOGLE, APPLE_AUTH] },
];

function joindre(directives: readonly DirectiveCsp[]): string {
  return directives.map((directive) => `${directive.nom} ${directive.sources.join(" ")}`).join("; ");
}

export type EnteteHttp = { key: string; value: string };

export function entetesSecurite(): EnteteHttp[] {
  return [
    { key: "Strict-Transport-Security", value: "max-age=31536000; includeSubDomains" },
    { key: "X-Content-Type-Options", value: "nosniff" },
    { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
    { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
    { key: "X-Frame-Options", value: "DENY" },
    { key: "Content-Security-Policy", value: POLITIQUE_CADRES },
    { key: "Content-Security-Policy-Report-Only", value: joindre(DIRECTIVES_RAPPORT) },
  ];
}
