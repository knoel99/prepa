import type { Metadata } from "next";

import { destinationApresCompte } from "@/lib/entrainement";
import { premierParam } from "@/lib/seo";

import { Parcours } from "../parcours";

export const metadata: Metadata = {
  title: "Inscription",
  description:
    "Inscription par e-mail ou par un fournisseur. La lecture du catalogue reste publique.",
};

export const dynamic = "force-dynamic";

export default async function PageInscription({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const params = await searchParams;
  const ensuite = destinationApresCompte(premierParam(params.ensuite) ?? "");
  return (
    <Parcours
      mode="inscription"
      erreur={premierParam(params.erreur)}
      ensuite={ensuite === "/compte" ? undefined : ensuite}
    />
  );
}
