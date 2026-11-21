import type { NextRequest } from "next/server";

import { lireFiltres, parametresEnObjet } from "@/lib/filtres";
import { lireInstantane } from "@/lib/instantane";
import { facettes, filtrer } from "@/lib/recherche";

/**
 * Compte en direct du panneau Filtres : nombre d'épreuves du brouillon et effectifs
 * de ses menus, calculés sur l'instantané (mêmes paramètres d'adresse que `/epreuves`).
 * Le navigateur n'appelle jamais l'API Django pour cela.
 */
export async function GET(requete: NextRequest): Promise<Response> {
  const fiches = await lireInstantane();
  if (!fiches) return Response.json({ detail: "Catalogue momentanément indisponible." }, { status: 503 });
  const etat = lireFiltres(parametresEnObjet(requete.nextUrl.searchParams));
  return Response.json(
    { nombre: filtrer(fiches, etat).length, facettes: facettes(fiches, etat) },
    { headers: { "Cache-Control": "public, max-age=60" } },
  );
}
