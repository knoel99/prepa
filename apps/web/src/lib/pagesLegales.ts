export const PLACEHOLDER_KIM = "[À COMPLÉTER PAR KIM]" as const;
export const ANCRE_RETRACTATION = "droit-de-retractation" as const;
export const LIENS_LEGAUX = [
  { href: "/mentions-legales", libelle: "Mentions légales" },
  { href: "/confidentialite", libelle: "Confidentialité" },
  { href: "/cgv", libelle: "CGV" },
] as const;
export const HREF_RETRACTATION = `/cgv#${ANCRE_RETRACTATION}` as const;
