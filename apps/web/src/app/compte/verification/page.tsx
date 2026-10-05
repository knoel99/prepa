import type { Metadata } from "next";

import { premierParam } from "@/lib/seo";

import { FormulaireConfirmation } from "../formulaires";

export const metadata: Metadata = {
  title: "Confirmation d'adresse",
  description: "Confirmez l'adresse du compte pour obtenir le rôle vérifié.",
};

export const dynamic = "force-dynamic";

export default async function PageVerification({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const jeton = premierParam((await searchParams).jeton) ?? "";
  return (
    <div className="mx-auto max-w-3xl px-6 py-12">
      <h1 className="font-serif text-3xl tracking-tight">Confirmation d&apos;adresse</h1>
      <FormulaireConfirmation jeton={jeton} />
    </div>
  );
}
