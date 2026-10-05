/**
 * Sonde Render du front. Répond sans interroger l'API ni rendre le catalogue :
 * la page d'accueil dépasse le délai de 5 s de la sonde pendant un déploiement,
 * et Render retire alors le service du routage (502) alors que l'API est saine.
 */
export const dynamic = "force-dynamic";

export function GET() {
  return Response.json(
    { status: "ok" },
    { headers: { "Cache-Control": "no-store" } },
  );
}
