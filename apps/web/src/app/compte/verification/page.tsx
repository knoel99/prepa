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
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Confirmation d&apos;adresse</h1>
      <FormulaireConfirmation jeton={jeton} />
    </div>
  );
}
