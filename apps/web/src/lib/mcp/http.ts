/**
 * Couche HTTP du serveur MCP (route `/mcp`) : JSON-RPC 2.0 sans session,
 * réponses JSON, CORS ouvert en lecture, débit et taille bornés.
 */
import { cleClient } from "../client.ts";
import { lireBorne } from "../lectureBornee.ts";
import { Limiteur } from "./limite.ts";
import { traiterMessageRpc, type SourceCatalogue } from "./serveur.ts";

/** Taille maximale d'une requête JSON-RPC (octets). Les appels d'outils sont minuscules. */
export const MAX_CORPS = 32 * 1024;

export const CORS_MCP: Record<string, string> = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type, Accept, Mcp-Protocol-Version, Mcp-Session-Id, Last-Event-ID",
  "Access-Control-Expose-Headers": "Mcp-Session-Id",
  "Access-Control-Max-Age": "86400",
};

function reponseJson(statut: number, corps: unknown, extra: Record<string, string> = {}): Response {
  return new Response(JSON.stringify(corps), {
    status: statut,
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...CORS_MCP, ...extra },
  });
}

function erreurRpc(statut: number, code: number, message: string, extra?: Record<string, string>): Response {
  return reponseJson(statut, { jsonrpc: "2.0", error: { code, message }, id: null }, extra);
}

export function optionsMcp(): Response {
  return new Response(null, { status: 204, headers: { ...CORS_MCP, "Cache-Control": "no-store" } });
}

/** Serveur sans état : pas de flux serveur→client, donc GET et DELETE n'ont pas de sens. */
export function methodeNonPermise(): Response {
  return erreurRpc(405, -32000, "Méthode non permise : ce serveur MCP est sans état, utilisez POST.", {
    Allow: "POST, OPTIONS",
  });
}

const limiteurParDefaut = new Limiteur();

/** Nom venu du client, réduit à un jeton sûr pour une ligne de journal (pas d'injection de lignes). */
function jeton(valeur: unknown): string {
  return typeof valeur === "string" ? valeur.replace(/[^\w./-]/g, "_").slice(0, 60) || "?" : "?";
}

/**
 * Lignes de journal `[mcp] …` d'une requête JSON-RPC, pour la mesure d'audience
 * (scripts/audience.py) : méthode, outil appelé, nom du client à l'initialisation. Aucune IP.
 */
export function lignesJournal(corps: unknown): string[] {
  const messages = Array.isArray(corps) ? corps : [corps];
  return messages.flatMap((m) => {
    if (!m || typeof m !== "object" || typeof (m as { method?: unknown }).method !== "string") return [];
    const { method, params } = m as { method: string; params?: Record<string, unknown> };
    if (method === "tools/call") return [`[mcp] tools/call outil=${jeton(params?.name)}`];
    if (method === "initialize") {
      const client = (params?.clientInfo as { name?: unknown } | undefined)?.name;
      return [`[mcp] initialize client=${jeton(client)}`];
    }
    return method.startsWith("notifications/") ? [] : [`[mcp] ${jeton(method)}`];
  });
}

export type SortieMcp = {
  statut: number;
  corps: string | null;
  entetes: Record<string, string>;
};

/**
 * Cœur sans dépendance Web `Request`/`Response` : utilisable directement depuis
 * `node:http` sans charger `undici`, et enveloppé par `traiterPost` pour les tests.
 */
export async function traiterChargeMcp(
  brut: string,
  entetes: { get(nom: string): string | null },
  source: SourceCatalogue,
  limiteur: Limiteur = limiteurParDefaut,
): Promise<SortieMcp> {
  const verdict = limiteur.verifier(cleClient(entetes));
  if (!verdict.autorise) {
    return {
      statut: 429,
      corps: JSON.stringify({ jsonrpc: "2.0", error: { code: -32000, message: "Trop de requêtes. Réessayez dans un instant." }, id: null }),
      entetes: {
        "Content-Type": "application/json",
        "Cache-Control": "no-store",
        "Retry-After": String(verdict.reessayerDansS),
        ...CORS_MCP,
      },
    };
  }

  let corps: unknown;
  try {
    corps = JSON.parse(brut);
  } catch {
    return {
      statut: 400,
      corps: JSON.stringify({ jsonrpc: "2.0", error: { code: -32700, message: "JSON illisible." }, id: null }),
      entetes: { "Content-Type": "application/json", "Cache-Control": "no-store", ...CORS_MCP },
    };
  }
  for (const ligne of lignesJournal(corps)) console.info(ligne);

  try {
    if (Array.isArray(corps)) {
      if (corps.length === 0) {
        return {
          statut: 400,
          corps: JSON.stringify({ jsonrpc: "2.0", error: { code: -32600, message: "Lot JSON-RPC vide." }, id: null }),
          entetes: { "Content-Type": "application/json", "Cache-Control": "no-store", ...CORS_MCP },
        };
      }
      const reponses = (await Promise.all(corps.map((m) => traiterMessageRpc(m, source)))).filter(
        (r): r is NonNullable<typeof r> => r !== null,
      );
      if (reponses.length === 0) {
        return { statut: 202, corps: null, entetes: { "Cache-Control": "no-store", ...CORS_MCP } };
      }
      return {
        statut: 200,
        corps: JSON.stringify(reponses),
        entetes: { "Content-Type": "application/json", "Cache-Control": "no-store", ...CORS_MCP },
      };
    }

    const reponse = await traiterMessageRpc(corps, source);
    if (reponse === null) {
      return { statut: 202, corps: null, entetes: { "Cache-Control": "no-store", ...CORS_MCP } };
    }
    return {
      statut: 200,
      corps: JSON.stringify(reponse),
      entetes: { "Content-Type": "application/json", "Cache-Control": "no-store", ...CORS_MCP },
    };
  } catch {
    return {
      statut: 500,
      corps: JSON.stringify({ jsonrpc: "2.0", error: { code: -32603, message: "Erreur interne du serveur MCP." }, id: null }),
      entetes: { "Content-Type": "application/json", "Cache-Control": "no-store", ...CORS_MCP },
    };
  }
}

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

  // Le débit a déjà été décompté ci-dessus pour éviter un double comptage.
  const sansDoubleLimite = { verifier: () => ({ autorise: true as const, reessayerDansS: 0 }) } as unknown as Limiteur;
  const sortie = await traiterChargeMcp(brut, requete.headers, source, sansDoubleLimite);
  return new Response(sortie.corps, { status: sortie.statut, headers: sortie.entetes });
}
