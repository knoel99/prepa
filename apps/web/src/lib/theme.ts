/**
 * Mode sombre : trois choix, gardés dans le navigateur (`localStorage`, clé `theme`).
 *
 * - `systeme` (défaut) : pas d'attribut sur `<html>`, la CSS suit `prefers-color-scheme` ;
 * - `clair` / `sombre` : `data-theme="light"` / `"dark"`, posé avant le premier rendu
 *   par le script en tête du layout (`SCRIPT_THEME`), puis par le sélecteur.
 *
 * Le choix ne part jamais au serveur : les pages restent statiques et le site ne
 * pose aucun cookie.
 */

export const CLE_THEME = "theme";

export const CHOIX_THEME = ["systeme", "clair", "sombre"] as const;
export type ChoixTheme = (typeof CHOIX_THEME)[number];

export const CHOIX_THEME_DEFAUT: ChoixTheme = "systeme";

export const LIBELLES_THEME: Record<ChoixTheme, string> = {
  systeme: "Système",
  clair: "Clair",
  sombre: "Sombre",
};

/** Couleur de la barre du navigateur : celle de `--color-fond` dans chaque thème. */
export const COULEUR_FOND_CLAIR = "#ffffff";
export const COULEUR_FOND_SOMBRE = "#151617";

export function estChoixTheme(valeur: unknown): valeur is ChoixTheme {
  return typeof valeur === "string" && (CHOIX_THEME as readonly string[]).includes(valeur);
}

/** Valeur mémorisée → choix ; toute valeur inconnue retombe sur `systeme`. */
export function lireChoixTheme(valeur: string | undefined | null): ChoixTheme {
  const nette = valeur?.trim().toLowerCase();
  return estChoixTheme(nette) ? nette : CHOIX_THEME_DEFAUT;
}

/** Valeur de `data-theme` sur `<html>` ; `undefined` = suivre le système. */
export function attributTheme(choix: ChoixTheme): "light" | "dark" | undefined {
  if (choix === "clair") return "light";
  if (choix === "sombre") return "dark";
  return undefined;
}

/** Valeur de `color-scheme` (méta et contrôles natifs). */
export function schemaCouleurs(choix: ChoixTheme): "light" | "dark" | "light dark" {
  if (choix === "clair") return "light";
  if (choix === "sombre") return "dark";
  return "light dark";
}

export type CouleurTheme = { media?: string; color: string };

/** `theme-color` : une couleur si le choix est forcé, deux (media) sinon. */
export function couleursTheme(choix: ChoixTheme): CouleurTheme[] {
  if (choix === "clair") return [{ color: COULEUR_FOND_CLAIR }];
  if (choix === "sombre") return [{ color: COULEUR_FOND_SOMBRE }];
  return [
    { media: "(prefers-color-scheme: light)", color: COULEUR_FOND_CLAIR },
    { media: "(prefers-color-scheme: dark)", color: COULEUR_FOND_SOMBRE },
  ];
}

/**
 * Script inline du `<head>` : pose `data-theme` d'après le choix mémorisé, pendant
 * l'analyse du HTML, avant la première peinture (pas de flash). Stockage refusé
 * (navigation privée stricte) : on suit le système.
 */
export const SCRIPT_THEME =
  `try{var t=localStorage.getItem(${JSON.stringify(CLE_THEME)});` +
  `if(t==="clair")document.documentElement.dataset.theme="light";` +
  `else if(t==="sombre")document.documentElement.dataset.theme="dark"}catch(e){}`;
