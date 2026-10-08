import type { Metadata } from "next";
import Link from "next/link";

import { premierParam } from "@/lib/seo";

import { FormulaireNouveauMotDePasse, FormulaireOubli } from "../formulaires";

export const metadata: Metadata = {
  title: "Mot de passe oublié",
  description: "Demander un lien ou choisir un nouveau mot de passe.",
};

export const dynamic = "force-dynamic";

export default async function PageReinitialisation({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const jeton = premierParam((await searchParams).jeton) ?? "";
  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">
        {jeton ? "Nouveau mot de passe" : "Mot de passe oublié"}
      </h1>
      {jeton ? <FormulaireNouveauMotDePasse jeton={jeton} /> : <FormulaireOubli />}
      <p className="mt-8 text-sm">
        <Link href="/compte/connexion" className="lien text-gris">
          Retour à la connexion
        </Link>
      </p>
    </div>
  );
}
