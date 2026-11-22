export type SectionRail = "catalogue" | "methode" | "contribuer" | "soutenir";

function sous(chemin: string, racine: string): boolean {
  return chemin === racine || chemin.startsWith(`${racine}/`);
}

/** Section de la barre à marquer active pour un chemin donné (`null` : aucune). */
export function sectionRail(chemin: string): SectionRail | null {
  if (sous(chemin, "/epreuves")) return "catalogue";
  if (sous(chemin, "/methode")) return "methode";
  if (sous(chemin, "/contribuer")) return "contribuer";
  if (sous(chemin, "/soutenir")) return "soutenir";
  return null;
}

/** `page` sur la page même, `true` dans sa section, rien ailleurs. */
export function ariaCourant(
  chemin: string,
  href: string,
  section: SectionRail,
): "page" | "true" | undefined {
  if (chemin === href) return "page";
  return sectionRail(chemin) === section ? "true" : undefined;
}
