import { detailEpreuve, lireTexte } from "@/lib/api";
import { lireInstantane } from "@/lib/instantane";
import { methodeNonPermise, optionsMcp, traiterPost } from "@/lib/mcp/http";
import type { SourceCatalogue } from "@/lib/mcp/serveur";

// Serveur MCP public en lecture seule (transport HTTP « streamable », sans session).
// Le catalogue est lu par les appels serveur de `lib/api` (secret front posé là) ;
// la recherche filtre l'instantané en mémoire (`lib/recherche.ts`).
const source: SourceCatalogue = { fiches: lireInstantane, detail: detailEpreuve, texte: lireTexte };

export async function POST(requete: Request): Promise<Response> {
  return traiterPost(requete, source);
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
