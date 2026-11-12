import { methodeNonPermise, optionsMcp, traiterPost } from "@/lib/mcp/http";
import { sourceApi } from "@/lib/mcp/sourceApi";

// Serveur MCP public en lecture seule (transport HTTP « streamable », sans session).
export const dynamic = "force-dynamic";

export async function POST(requete: Request): Promise<Response> {
  return traiterPost(requete, sourceApi);
}

export function GET(): Response {
  return methodeNonPermise();
}

export function DELETE(): Response {
  return methodeNonPermise();
}

export function OPTIONS(): Response {
  return optionsMcp();
}
