/**
 * Pages retirées (site gratuit, sans IA intégrée ni compte), encore indexées :
 * redirections permanentes (308) vers la page qui les remplace. Lues par
 * `next.config.ts`.
 */
export const REDIRECTIONS_RETRAITS = [
  { source: "/tarifs", destination: "/soutenir" },
  { source: "/abonnement/:chemin*", destination: "/soutenir" },
  { source: "/entrainement", destination: "/epreuves" },
  { source: "/entrainement/:chemin*", destination: "/epreuves" },
  { source: "/cgv", destination: "/mentions-legales" },
  { source: "/compte", destination: "/contribuer" },
  { source: "/compte/:chemin*", destination: "/contribuer" },
] as const;

/**
 * Fiches renommées : ancien slug → nouveau slug. Les 9 épreuves « HEC » 2025 sont des
 * épreuves de la banque BCE ; l'école conceptrice entre dans la matière
 * (`docs/PLAN-BANQUES.md` § 2.2). Le management (HEC Paris) relève de la voie ECT.
 * Même table que `ALIAS_IDENTITE` côté API (`apps/api/catalog/alias_identite.py`).
 */
export const SLUGS_RENOMMES: Readonly<Record<string, string>> = {
  "hec_ecg_maths-approfondies_2025": "bce_ecg_maths-approfondies-essec-hec_2025",
  "hec_ecg_maths-2-approfondies_2025": "bce_ecg_maths-2-approfondies-escp-hec_2025",
  "hec_ecg_maths-appliquees_2025": "bce_ecg_maths-appliquees-essec-hec_2025",
  "hec_ecg_maths-2-appliquees_2025": "bce_ecg_maths-2-appliquees-essec_2025",
  "hec_ecg_culture-generale_2025": "bce_ecg_culture-generale-emlyon-hec_2025",
  hec_ecg_esh_2025: "bce_ecg_esh-essec-hec_2025",
  hec_ecg_hggmc_2025: "bce_ecg_hggmc-essec_2025",
  "hec_ecg_synthese-de-textes_2025": "bce_ecg_synthese-de-textes-escp-hec_2025",
  hec_ecg_management_2025: "bce_ect_management-hec_2025",
};

/**
 * Ancien catalogue sur l'accueil (`/?q=…`) : 308 vers `/epreuves`, une règle par
 * paramètre de filtre (les conditions `has` d'une règle se cumulent). Next recopie
 * la requête telle quelle ; un accueil sans filtre (`/?utm=…`) reste sur place.
 */
export const CLES_ANCIEN_ACCUEIL = ["famille", "concours", "filiere", "matiere", "annee", "q", "corrige", "page"] as const;

export function redirectionsAncienAccueil() {
  return CLES_ANCIEN_ACCUEIL.map((cle) => ({
    source: "/",
    has: [{ type: "query" as const, key: cle }],
    destination: "/epreuves",
    permanent: true as const,
  }));
}

export function redirectionsRetraits() {
  return REDIRECTIONS_RETRAITS.map((r) => ({ ...r, permanent: true as const }));
}

/** 308 de chaque ancienne fiche (et de ses sous-chemins) vers la nouvelle ; la requête suit. */
export function redirectionsSlugs() {
  return Object.entries(SLUGS_RENOMMES).flatMap(([ancien, nouveau]) => [
    { source: `/epreuves/${ancien}`, destination: `/epreuves/${nouveau}`, permanent: true as const },
    {
      source: `/epreuves/${ancien}/:chemin*`,
      destination: `/epreuves/${nouveau}/:chemin*`,
      permanent: true as const,
    },
  ]);
}
