import type { Metadata } from "next";

import { destinationApresCompte } from "@/lib/entrainement";
import { premierParam } from "@/lib/seo";

import { Parcours } from "../parcours";

export const metadata: Metadata = {
  title: "Connexion",
  description: "Connexion par e-mail ou par un fournisseur. La lecture du catalogue reste publique.",
};

export const dynamic = "force-dynamic";

export default async function PageConnexion({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const params = await searchParams;
  const ensuite = destinationApresCompte(premierParam(params.ensuite) ?? "");
  const reinitialise = premierParam(params.reinitialise) === "1";
  return (
    <Parcours
      mode="connexion"
      erreur={premierParam(params.erreur)}
      ensuite={ensuite === "/compte" ? undefined : ensuite}
      info={reinitialise ? "Mot de passe mis à jour. Vous pouvez vous connecter." : undefined}
    />
  );
}
