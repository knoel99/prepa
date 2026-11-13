/**
 * Route `/vues/<slug>` : balise du compteur de vues (POST du navigateur).
 *
 * Elle filtre (préchargement, robot, provenance, débit par adresse), lit ou
 * tire l'identifiant du visiteur (cookie first-party HttpOnly), puis relaie
 * vers Django avec l'en-tête du front. Elle renvoie le compte à jour : la
 * fiche, rendue en cache, affiche ainsi un nombre frais.
 */

import { cleClient, Limiteur } from "./mcp/limite.ts";
import {
  DUREE_COOKIE_VISITEUR_S,
  NOM_COOKIE_VISITEUR,
  estPrechargement,
  estRobot,
  identifiantValide,
  lireCompte,
  provenanceAcceptee,
  slugValide,
} from "./vues.ts";

/** 60 balises par minute et par adresse, comme le serveur MCP. */
const limiteurParDefaut = new Limiteur();

export type RelaisVue = (slug: string, visiteur: string, userAgent: string) => Promise<Response>;

export type OptionsBalise = {
  relais: RelaisVue;
  limiteur?: Limiteur;
  /** `Secure` sur le cookie (production). */
  securise: boolean;
  tirer?: () => string;
};

function lireCookie(entete: string | null, nom: string): string | null {
  if (!entete) return null;
  for (const morceau of entete.split(";")) {
    const [cle, ...reste] = morceau.trim().split("=");
    if (cle === nom) return reste.join("=");
  }
  return null;
}

export function cookieVisiteur(valeur: string, securise: boolean): string {
  const attributs = [
    `${NOM_COOKIE_VISITEUR}=${valeur}`,
    "Path=/",
    `Max-Age=${DUREE_COOKIE_VISITEUR_S}`,
    "HttpOnly",
    "SameSite=Lax",
  ];
  if (securise) attributs.push("Secure");
  return attributs.join("; ");
}

function json(corps: unknown, statut = 200, cookie?: string): Response {
  const entetes = new Headers({
    "Content-Type": "application/json",
    "Cache-Control": "no-store",
    "X-Robots-Tag": "noindex",
  });
  if (cookie) entetes.append("Set-Cookie", cookie);
  return new Response(JSON.stringify(corps), { status: statut, headers: entetes });
}

/** Réponse sans comptage : le client garde le nombre qu'il affiche. */
const SANS_COMPTE = { nb_vues: null, comptee: false };

export async function traiterBalise(
  requete: Request,
  slug: string,
  options: OptionsBalise,
): Promise<Response> {
  if (!slugValide(slug)) return json({ detail: "Fiche inconnue." }, 404);
  const entetes = requete.headers;
  if (estPrechargement(entetes) || estRobot(entetes.get("user-agent"))) return json(SANS_COMPTE);
  const hote = (entetes.get("x-forwarded-host") ?? entetes.get("host") ?? new URL(requete.url).host)
    .split(",")[0]
    .trim();
  if (!provenanceAcceptee(entetes, hote)) return json(SANS_COMPTE, 403);
  const verdict = (options.limiteur ?? limiteurParDefaut).verifier(cleClient(entetes));
  if (!verdict.autorise) return json(SANS_COMPTE, 429);

  const lu = lireCookie(entetes.get("cookie"), NOM_COOKIE_VISITEUR);
  const nouveau = !identifiantValide(lu);
  const visiteur = nouveau ? (options.tirer ?? (() => crypto.randomUUID()))() : (lu as string);

  let amont: Response;
  try {
    amont = await options.relais(slug, visiteur, entetes.get("user-agent") ?? "");
  } catch {
    return json(SANS_COMPTE, 503);
  }
  if (amont.status === 404) return json({ detail: "Fiche inconnue." }, 404);
  if (!amont.ok) return json(SANS_COMPTE, 502);
  let corps: unknown = null;
  try {
    corps = await amont.json();
  } catch {
    corps = null;
  }
  const cookie = nouveau ? cookieVisiteur(visiteur, options.securise) : undefined;
  return json(
    { nb_vues: lireCompte(corps), comptee: Boolean((corps as { comptee?: unknown })?.comptee) },
    200,
    cookie,
  );
}
