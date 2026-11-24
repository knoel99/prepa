/**
 * Pages fiche et catalogue servies en ISR : le proxy (`src/proxy.ts`) range les
 * paramètres utiles de l'adresse dans un segment de chemin (la « clé ») et
 * réécrit vers une route sans `searchParams`, que Next garde en cache et ne
 * recalcule qu'au plus une fois par période de revalidation. L'adresse vue par
 * le visiteur ne change pas.
 *
 * Seuls les paramètres lus par la page entrent dans la clé, dans un ordre fixe :
 * `?utm_…`, `?r=…` ou l'ordre des paramètres ne créent pas d'entrée de cache.
 */
import { lireFiltres, serialiserFiltres } from "./filtres.ts";

export type Parametres = Record<string, string | string[] | undefined>;

/** Clé de la vue sans paramètre. */
export const CLE_VIDE = "_";

/** Paramètres lus par la fiche (`doc`, `mode`, `vue`, `corrige`), une valeur chacun. */
export const PARAMETRES_FICHE = ["corrige", "doc", "mode", "vue"] as const;

/** Segments sous `/epreuves/` qui ne sont pas des fiches. */
export const SEGMENTS_RESERVES = new Set(["compte", "liste"]);

function encoder(serie: string): string {
  return serie ? Buffer.from(serie, "utf8").toString("base64url") : CLE_VIDE;
}

/** Paramètres d'une clé ; une clé illisible vaut la vue sans paramètre. */
export function parametresDepuisCle(cle: string): Parametres {
  const sortie: Parametres = {};
  if (!cle || cle === CLE_VIDE || !/^[A-Za-z0-9_-]+$/.test(cle)) return sortie;
  let serie: string;
  try {
    serie = Buffer.from(cle, "base64url").toString("utf8");
  } catch {
    return sortie;
  }
  for (const [nom, valeur] of new URLSearchParams(serie)) {
    const deja = sortie[nom];
    sortie[nom] = deja === undefined ? valeur : [...(Array.isArray(deja) ? deja : [deja]), valeur];
  }
  return sortie;
}

/** Clé d'une fiche : ses quatre paramètres (première valeur), dans l'ordre alphabétique. */
export function cleFiche(params: URLSearchParams): string {
  const gardes = new URLSearchParams();
  for (const nom of PARAMETRES_FICHE) {
    const valeur = params.get(nom);
    if (valeur) gardes.set(nom, valeur);
  }
  return encoder(gardes.toString());
}

function enObjet(params: URLSearchParams): Parametres {
  const sortie: Parametres = {};
  for (const nom of new Set(params.keys())) {
    const valeurs = params.getAll(nom);
    sortie[nom] = valeurs.length > 1 ? valeurs : valeurs[0];
  }
  return sortie;
}

/**
 * Clé du catalogue : filtres relus puis réécrits (`serialiserFiltres`), page au-delà
 * de la première. `null` quand la page doit rester rendue à chaque requête :
 * recherche libre (`q`, infinité de valeurs) ou ancienne adresse `affichage=galerie`
 * (redirigée par la page).
 */
export function cleCatalogue(params: URLSearchParams): string | null {
  if (params.get("q")?.trim()) return null;
  if (params.getAll("affichage").includes("galerie")) return null;
  const gardes = new URLSearchParams(serialiserFiltres(lireFiltres(enObjet(params))));
  const page = Number(params.get("page"));
  if (Number.isInteger(page) && page > 1) gardes.set("page", String(page));
  return encoder(gardes.toString());
}
