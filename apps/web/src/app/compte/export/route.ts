import { NextResponse } from "next/server";

import { entetesInternes, origineApi } from "@/lib/origine";
import { jetonAcces } from "@/lib/session";

export const dynamic = "force-dynamic";

export async function GET(request: Request) {
  const access = await jetonAcces();
  if (!access) {
    return NextResponse.redirect(new URL("/compte", request.url));
  }
  const amont = await fetch(`${origineApi()}/api/auth/export/`, {
    headers: entetesInternes({ Authorization: `Bearer ${access}` }),
    cache: "no-store",
  });
  if (!amont.ok) {
    return NextResponse.redirect(new URL("/compte", request.url));
  }
  const corps = await amont.text();
  return new NextResponse(corps, {
    status: 200,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Content-Disposition": 'attachment; filename="donnees-compte.json"',
      "Cache-Control": "no-store",
    },
  });
}
