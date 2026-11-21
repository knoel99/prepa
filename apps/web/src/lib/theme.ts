/**
 * Mode sombre : trois choix, mémorisés dans le cookie `theme`.
 *
 * - `systeme` (défaut) : pas d'attribut sur `<html>`, la CSS suit
 *   `prefers-color-scheme` ;
 * - `clair` / `sombre` : `data-theme="light"` / `"dark"` posé par le layout
 *   serveur dès le premier rendu. Aucun script inline : pas de flash, et la
 *   CSP n'a rien à autoriser.
 *
 * Le cookie n'est pas HttpOnly : le sélecteur l'écrit côté client
 * (`document.cookie`), le serveur le relit à la requête suivante.
 */

export const NOM_COOKIE_THEME = "theme";

export const CHOIX_THEME = ["systeme", "clair", "sombre"] as const;
export type ChoixTheme = (typeof CHOIX_THEME)[number];

export const CHOIX_THEME_DEFAUT: ChoixTheme = "systeme";

/** Un an : le choix survit aux visites espacées. */
export const DUREE_COOKIE_THEME = 60 * 60 * 24 * 365;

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

/** Valeur brute du cookie → choix ; toute valeur inconnue retombe sur `systeme`. */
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

/** Ligne `document.cookie` qui mémorise le choix (Lax, tout le site, un an). */
export function cookieTheme(choix: ChoixTheme, https: boolean): string {
  const secure = https ? "; Secure" : "";
  return `${NOM_COOKIE_THEME}=${choix}; Path=/; Max-Age=${DUREE_COOKIE_THEME}; SameSite=Lax${secure}`;
}

/** Relit le choix dans une chaîne `document.cookie` (ou un en-tête `Cookie`). */
export function choixDepuisCookies(entete: string | undefined | null): ChoixTheme {
  if (!entete) return CHOIX_THEME_DEFAUT;
  for (const morceau of entete.split(";")) {
    const egal = morceau.indexOf("=");
    if (egal < 0) continue;
    if (morceau.slice(0, egal).trim() === NOM_COOKIE_THEME) {
      return lireChoixTheme(decodeURIComponent(morceau.slice(egal + 1)));
    }
  }
  return CHOIX_THEME_DEFAUT;
}
