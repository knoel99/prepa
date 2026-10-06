import type { Metadata } from "next";
import Link from "next/link";

import { BoutonNavigation } from "@/components/BoutonNavigation";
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
      <div className="mx-auto max-w-3xl px-6 py-12">
        <h1 className="font-serif text-3xl tracking-tight">Déposer une copie</h1>
        <p className="mt-4 max-w-xl text-neutral-600">
          Connectez-vous pour déposer une copie et recevoir une notation. La lecture du catalogue
          reste ouverte sans compte.
        </p>
        <div className="mt-8 flex flex-wrap gap-2">
          <BoutonNavigation href="/compte/connexion">Connexion</BoutonNavigation>
          <BoutonNavigation href="/compte/inscription">Inscription</BoutonNavigation>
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
    <div className="mx-auto max-w-3xl px-6 py-12">
      <p>
        <Link
          href="/compte/depots"
          className="text-neutral-500 underline decoration-neutral-300 underline-offset-2"
        >
          ← Mes dépôts
        </Link>
      </p>
      <h1 className="mt-4 font-serif text-3xl tracking-tight">Déposer une copie</h1>
      <p className="mt-4 max-w-xl text-neutral-600">
        La notation suit le barème 6+1. Tant que le correcteur modèle n&apos;est pas branché, le
        retour est indicatif : il structure les critères, il ne juge pas le fond.
      </p>
      <FormulaireDepot slugInitial={slug} libelleEpreuve={libelle} />
      <p className="mt-6 text-sm text-neutral-600">
        <Link href="/" className="underline decoration-neutral-300 underline-offset-2">
          Choisir une épreuve dans le catalogue
        </Link>
      </p>
    </div>
  );
}
