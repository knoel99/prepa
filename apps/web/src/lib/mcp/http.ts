/**
 * Couche HTTP du serveur MCP (route `/mcp`) : transport « streamable » sans
 * session, réponses JSON, CORS ouvert en lecture, débit et taille bornés.
 * Séparée de la route pour se tester sans Next.
 */
import { WebStandardStreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/webStandardStreamableHttp.js";

import { cleClient } from "../client.ts";
import { lireBorne } from "../lectureBornee.ts";
import { Limiteur } from "./limite.ts";
import { creerServeur, type SourceCatalogue } from "./serveur.ts";

/** Taille maximale d'une requête JSON-RPC (octets). Les appels d'outils sont minuscules. */
export const MAX_CORPS = 32 * 1024;

const CORS: Record<string, string> = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type, Accept, Mcp-Protocol-Version, Mcp-Session-Id, Last-Event-ID",
  "Access-Control-Expose-Headers": "Mcp-Session-Id",
  "Access-Control-Max-Age": "86400",
};

function reponseJson(statut: number, corps: unknown, extra: Record<string, string> = {}): Response {
  return new Response(JSON.stringify(corps), {
    status: statut,
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...CORS, ...extra },
  });
}

function erreurRpc(statut: number, code: number, message: string, extra?: Record<string, string>): Response {
  return reponseJson(statut, { jsonrpc: "2.0", error: { code, message }, id: null }, extra);
}

export function optionsMcp(): Response {
  return new Response(null, { status: 204, headers: { ...CORS, "Cache-Control": "no-store" } });
}

/** Serveur sans état : pas de flux serveur→client, donc GET et DELETE n'ont pas de sens. */
export function methodeNonPermise(): Response {
  return erreurRpc(405, -32000, "Méthode non permise : ce serveur MCP est sans état, utilisez POST.", {
    Allow: "POST, OPTIONS",
  });
}

const limiteurParDefaut = new Limiteur();

export async function traiterPost(
  requete: Request,
  source: SourceCatalogue,
  limiteur: Limiteur = limiteurParDefaut,
): Promise<Response> {
  const verdict = limiteur.verifier(cleClient(requete.headers));
  if (!verdict.autorise) {
    return erreurRpc(429, -32000, "Trop de requêtes. Réessayez dans un instant.", {
      "Retry-After": String(verdict.reessayerDansS),
    });
  }

  const declare = Number(requete.headers.get("content-length") ?? "0");
  if (Number.isFinite(declare) && declare > MAX_CORPS) {
    return erreurRpc(413, -32000, "Requête trop volumineuse.");
  }
  const octets = await lireBorne(requete.body, MAX_CORPS);
  if (!octets) return erreurRpc(413, -32000, "Requête trop volumineuse.");
  const brut = new TextDecoder().decode(octets);
  let corps: unknown;
  try {
    corps = JSON.parse(brut);
  } catch {
    return erreurRpc(400, -32700, "JSON illisible.");
  }

  // Un client qui oublie l'en-tête Accept reçoit quand même du JSON.
  const entetes = new Headers(requete.headers);
  entetes.set("Accept", "application/json, text/event-stream");
  entetes.set("Content-Type", "application/json");
  const adaptee = new Request(requete.url, { method: "POST", headers: entetes, body: brut });

  const transport = new WebStandardStreamableHTTPServerTransport({
    sessionIdGenerator: undefined,
    enableJsonResponse: true,
  });
  const serveur = creerServeur(source);
  try {
    await serveur.connect(transport);
    const reponse = await transport.handleRequest(adaptee, { parsedBody: corps });
    const sortie = new Headers(reponse.headers);
    for (const [cle, valeur] of Object.entries(CORS)) sortie.set(cle, valeur);
    sortie.set("Cache-Control", "no-store");
    return new Response(reponse.body, { status: reponse.status, headers: sortie });
  } catch {
    return erreurRpc(500, -32603, "Erreur interne du serveur MCP.");
  } finally {
    await transport.close().catch(() => undefined);
    await serveur.close().catch(() => undefined);
  }
}
