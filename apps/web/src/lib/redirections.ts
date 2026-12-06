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
 * Les 25 suivantes sont des fiches en double, créées pour des corrigés publiés sous
 * d'autres libellés que le registre ; la fiche du registre porte désormais le corrigé.
 * Même table que `ALIAS_IDENTITE` (HEC) et `ALIAS_DOUBLONS_CORRIGES` côté API
 * (`apps/api/catalog/alias_identite.py`).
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
  "agro-veto_bcpst_svt-sur-documents_2016": "agro-veto_bcpst_svt_2016",
  "agro-veto_bcpst_svt-sur-documents_2017": "agro-veto_bcpst_svt_2017",
  "agro-veto_bcpst_svt-sur-documents_2018": "agro-veto_bcpst_svt_2018",
  "agro-veto_bcpst_sciences-de-la-vie-et-de-la-terre_2019": "agro-veto_bcpst_svt_2019",
  "agro-veto_bcpst_sciences-de-la-vie-et-de-la-terre_2020": "agro-veto_bcpst_svt_2020",
  "agro-veto_bcpst_sciences-de-la-vie-et-de-la-terre_2021": "agro-veto_bcpst_svt_2021",
  "ens-de-cachan_d1_composition-dordre-economique_2012": "ens-rennes_d1_composition-dordre-economique_2012",
  "ens-de-cachan_d1_droit-civil_2012": "ens-rennes_d1_droit-civil_2012",
  "ens-de-cachan_d1_droit-commercial_2012": "ens-rennes_d1_droit-commercial_2012",
  "ens-de-cachan_d1_droit-public_2012": "ens-rennes_d1_droit-public_2012",
  "ens-de-cachan_d1_composition-dordre-economique_2013": "ens-rennes_d1_composition-dordre-economique_2013",
  "ens-de-cachan_d1_droit-civil_2013": "ens-rennes_d1_droit-civil_2013",
  "ens-de-cachan_d1_droit-commercial_2013": "ens-rennes_d1_droit-commercial_2013",
  "ens-de-cachan_d1_droit-public_2013": "ens-rennes_d1_droit-public_2013",
  ccinp_pc_mathematiques_2024: "ccinp_pc_maths_2024",
  "ccinp_psi_sciences-industrielles-de-lingenieur_2024": "ccinp_psi_sciences-industrielles_2024",
  "ccinp_psi_sciences-industrielles-de-lingenieur_2025": "ccinp_psi_sciences-industrielles_2025",
  "centralesupelec_mpi_physique-chimie-2_2024": "centrale-supelec_mpi_physique-chimie-2_2024",
  "centralesupelec_mpi_physique-chimie-2_2025": "centrale-supelec_mpi_physique-chimie-2_2025",
  "centrale-supelec_pc_mathematiques-1_2024": "centrale-supelec_pc_maths-1_2024",
  "centrale-supelec_pc_mathematiques-1_2025": "centrale-supelec_pc_maths-1_2025",
  "centrale-supelec_pc_mathematiques-2_2024": "centrale-supelec_pc_maths-2_2024",
  "centrale-supelec_pc_mathematiques-2_2025": "centrale-supelec_pc_maths-2_2025",
  "centralesupelec_pc_physique-2_2024": "centrale-supelec_pc_physique-2_2024",
  "centralesupelec_pc_physique-2_2025": "centrale-supelec_pc_physique-2_2025",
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
