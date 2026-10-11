import type { Metadata } from "next";
import Link from "next/link";

import { detailEpreuve } from "@/lib/api";
import { slugValide } from "@/lib/discussions";
import { premierParam } from "@/lib/seo";
import { lireSessionPublique } from "@/lib/session";

import { FormulaireDepot } from "../formulaire";

export const metadata: Metadata = {
  title: "Déposer une copie",
  description: "Déposer une copie pour une notation indicative sur le barème 6+1.",
  robots: { index: false, follow: false },
};

export const dynamic = "force-dynamic";

export default async function PageNouveauDepot({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const session = await lireSessionPublique();
  const brut = premierParam((await searchParams).epreuve)?.trim() ?? "";
  const slug = slugValide(brut) ? brut : "";
  if (!session) {
    return (
      <div className="cadre mx-auto max-w-3xl">
        <h1 className="titre-page">Déposer une copie</h1>
        <p className="mt-4 max-w-xl text-gris">
          Connectez-vous pour déposer une copie et recevoir une notation. La lecture du catalogue
          reste ouverte sans compte.
        </p>
        <div className="mt-8 flex flex-wrap gap-2">
          <Link href="/compte/connexion" className="bouton">Connexion</Link>
          <Link href="/compte/inscription" className="bouton">Inscription</Link>
        </div>
      </div>
    );
  }

  let libelle: string | null = null;
  if (slug) {
    try {
      const ep = await detailEpreuve(slug);
      libelle = `${ep.concours} · ${ep.filiere} · ${ep.matiere} · ${ep.annee}`;
    } catch {
      libelle = null;
    }
  }

  return (
    <div className="cadre mx-auto max-w-3xl">
      <p>
        <Link
          href="/compte/depots"
          className="lien text-gris text-[13px]"
        >
          ← Mes dépôts
        </Link>
      </p>
      <h1 className="mt-4 titre-page">Déposer une copie</h1>
      <p className="mt-4 max-w-xl text-gris">
        La notation suit le barème 6+1. Tant que le correcteur modèle n&apos;est pas branché, le
        retour est indicatif : il structure les critères, il ne juge pas le fond.
      </p>
      <FormulaireDepot slugInitial={slug} libelleEpreuve={libelle} />
      <p className="mt-6 text-sm text-gris">
        <Link href="/epreuves" className="lien">
          Choisir une épreuve dans le catalogue
        </Link>
      </p>
    </div>
  );
}
