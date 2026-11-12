import { connection } from "next/server";

import { urlsDuPlan, xmlUrlset } from "@/lib/planSite";

export const dynamic = "force-dynamic";

export async function GET(
  _requete: Request,
  contexte: { params: Promise<{ id: string }> },
): Promise<Response> {
  await connection();
  const brut = Number((await contexte.params).id);
  const urls = Number.isInteger(brut) ? await urlsDuPlan(brut) : null;
  if (!urls) return new Response(null, { status: 404 });
  return new Response(xmlUrlset(urls), {
    headers: {
      "Content-Type": "application/xml; charset=utf-8",
      "Cache-Control": "public, max-age=60",
    },
  });
}
