/**
 * Compteur de vues des fiches, côté front (règles pures, sans I/O).
 *
 * Une vue = un visiteur unique sur une fiche, tous onglets confondus, dans une
 * fenêtre glissante de 30 minutes d'inactivité (tenue par Django,
 * `apps/api/catalog/vues.py`). Le visiteur est un identifiant aléatoire dans
 * un cookie first-party HttpOnly posé par la route `/vues/<slug>` : pas d'IP,
 * pas de compte, pas d'empreinte. Django n'en garde qu'un HMAC.
 *
 * Le comptage part du navigateur (les pages sont rendues en cache), jamais du
 * rendu serveur ni d'un préchargement.
 */

/** Cookie du visiteur anonyme. */
export const NOM_COOKIE_VISITEUR = "bc_visiteur";

/** Durée du cookie : 390 jours, sous le plafond de 13 mois de la CNIL. */
export const DUREE_COOKIE_VISITEUR_S = 390 * 24 * 60 * 60;

/** Route Next de la balise (POST). Hors `/api` : le proxy n'y touche pas. */
export function cheminBalise(slug: string): string {
  return `/vues/${encodeURIComponent(slug)}`;
}

const INSECABLE = " ";

/**
 * « 1 vue », « 1 234 vues » (séparateur des milliers français, espace
 * insécable avant le mot). Zéro, négatif ou illisible : chaîne vide.
 */
export function formaterVues(nombre: unknown): string {
  if (typeof nombre !== "number" || !Number.isInteger(nombre) || nombre < 1) return "";
  const mot = nombre === 1 ? "vue" : "vues";
  return `${nombre.toLocaleString("fr-FR")}${INSECABLE}${mot}`;
}

/** Identifiant tiré par la route (`crypto.randomUUID()`). Même forme qu'en Django. */
const ID_VISITEUR = /^[A-Za-z0-9_-]{16,64}$/;

export function identifiantValide(valeur: unknown): valeur is string {
  return typeof valeur === "string" && ID_VISITEUR.test(valeur);
}

/** Même alphabet que le `SlugField` de Django. */
const SLUG = /^[A-Za-z0-9_-]{1,160}$/;

export function slugValide(valeur: string): boolean {
  return SLUG.test(valeur);
}

/** Robots connus. Même liste que `catalog/vues.py`, qui refait le contrôle. */
const ROBOTS = new RegExp(
  [
    "\\bbot\\b",
    "bot/",
    "bot;",
    "bot\\)",
    "crawl",
    "spider",
    "slurp",
    "archiver",
    "facebookexternalhit",
    "embedly",
    "preview",
    "headless",
    "phantomjs",
    "puppeteer",
    "playwright",
    "selenium",
    "lighthouse",
    "pagespeed",
    "python-",
    "python/",
    "requests",
    "aiohttp",
    "httpx",
    "curl",
    "wget",
    "libwww",
    "go-http",
    "okhttp",
    "java/",
    "node-fetch",
    "undici",
    "axios",
    "scrapy",
    "httpclient",
    "monitor",
    "uptime",
    "pingdom",
    "statuscake",
    "validator",
    "feedfetcher",
    "mediapartners",
    "adsbot",
    "google-inspectiontool",
    "gptbot",
    "chatgpt",
    "claude",
    "anthropic",
    "perplexity",
    "ccbot",
    "bytespider",
    "petalbot",
    "yandex",
    "baidu",
  ].join("|"),
  "i",
);

/** Vrai pour un User-Agent vide ou de robot connu. */
export function estRobot(userAgent: string | null | undefined): boolean {
  const ua = (userAgent ?? "").trim();
  if (!ua) return true;
  return ROBOTS.test(ua);
}

/** Préchargement (Next, navigateur) : ne compte jamais. */
export function estPrechargement(entetes: Headers): boolean {
  if (entetes.has("next-router-prefetch")) return true;
  for (const nom of ["purpose", "sec-purpose", "x-purpose", "x-moz"]) {
    if ((entetes.get(nom) ?? "").toLowerCase().includes("prefetch")) return true;
  }
  return false;
}

/**
 * La balise vient d'une page du site. `Sec-Fetch-Site` (navigateurs récents)
 * doit valoir `same-origin` ; à défaut, `Origin`, s'il est présent, doit être
 * l'hôte servi. Une page tierce ne fait donc pas compter ses visiteurs.
 */
export function provenanceAcceptee(entetes: Headers, hote: string): boolean {
  const site = entetes.get("sec-fetch-site");
  if (site !== null) return site === "same-origin";
  const origine = entetes.get("origin");
  if (origine === null) return true;
  try {
    return new URL(origine).host === hote;
  } catch {
    return false;
  }
}

/** Voie Django de la balise, refusée au navigateur par le proxy `/api`. */
export function estVoieVueApi(chemin: string): boolean {
  return /^\/api\/catalog\/epreuves\/[^/]+\/vue\/?$/.test(chemin);
}

/** Lit la réponse de la route : le compte à jour, ou `null`. */
export function lireCompte(corps: unknown): number | null {
  if (!corps || typeof corps !== "object") return null;
  const brut = (corps as { nb_vues?: unknown }).nb_vues;
  return typeof brut === "number" && Number.isInteger(brut) && brut >= 0 ? brut : null;
}
