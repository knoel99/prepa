import type { NextRequest } from "next/server";

import { demarrer } from "@/lib/oauth";

export const dynamic = "force-dynamic";

export async function GET(
  request: NextRequest,
  context: { params: Promise<{ fournisseur: string }> },
) {
  const { fournisseur } = await context.params;
  return demarrer(request, fournisseur);
}
