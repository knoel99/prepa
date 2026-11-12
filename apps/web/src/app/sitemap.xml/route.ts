import { connection } from "next/server";

import { nombrePlans, xmlIndex } from "@/lib/planSite";

export const dynamic = "force-dynamic";

export async function GET(): Promise<Response> {
  await connection();
  const xml = xmlIndex(await nombrePlans());
  return new Response(xml, {
    headers: {
      "Content-Type": "application/xml; charset=utf-8",
      "Cache-Control": "public, max-age=60",
    },
  });
}
