import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { BoutonNavigation } from "@/components/BoutonNavigation";
import { DocumentPanneau, type VueDocument } from "@/components/DocumentPanneau";
import { dateCourte } from "@/lib/discussions";
import {
  ETIQUETTE,
  hrefPartie,
  libelleConcoursInedit,
  libelleMode,
  partieDemandee,
  slugInedit,
  type PartieInedit,
} from "@/lib/entrainement";
import { libelleFiliere } from "@/lib/filieres";
import { premierParam } from "@/lib/seo";
import { lireSessionPublique } from "@/lib/session";

import { chargerSujet } from "../lecture";

type Props = {
  params: Promise<{ slug: string }>;
  searchParams: Promise<Record<string, string | string[] | undefined>>;
};

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  return {
    title: "Sujet d'entraînement inédit",
    description: `${ETIQUETTE}. Ce n'est pas une annale officielle.`,
    robots: { index: false, follow: false },
    alternates: { canonical: `/entrainement/${slug}` },
  };
}

export const dynamic = "force-dynamic";

function textePartie(
  partie: PartieInedit,
  sujet: { contenu: string; copie: string; notice: string },
): string {
  if (partie === "copie") return sujet.copie;
  if (partie === "notice") return sujet.notice;
  return sujet.contenu;
}

export default async function PageSujetInedit({ params, searchParams }: Props) {
  const { slug } = await params;
  if (!slugInedit(slug)) notFound();
  const sp = await searchParams;
  const session = await lireSessionPublique();
  if (!session) {
    return (
      <div className="mx-auto max-w-3xl px-6 py-12">
        <h1 className="font-serif text-3xl tracking-tight">Sujet d&apos;entraînement inédit</h1>
        <p className="mt-4 max-w-xl text-neutral-600">
          Connectez-vous pour rouvrir ce sujet. Il n&apos;apparaît pas dans le catalogue des
          annales.
        </p>
        <div className="mt-8">
          <BoutonNavigation href={`/compte/connexion?ensuite=/entrainement/${slug}`}>
            Connexion
          </BoutonNavigation>
        </div>
      </div>
    );
  }

  const charge = await chargerSujet(slug);
  if ("statut" in charge && charge.statut === 404) notFound();
  if ("erreur" in charge) {
    return (
      <div className="mx-auto max-w-3xl px-6 py-12">
        <h1 className="font-serif text-3xl tracking-tight">Sujet inédit</h1>
        <p className="mt-4 text-sm text-[#6b2d2d]" role="alert">
          {charge.erreur}
        </p>
        <p className="mt-6">
          <Link href="/entrainement" className="underline">
            Retour aux sujets
          </Link>
        </p>
      </div>
    );
  }

  const sujet = charge.sujet;
  const partie = partieDemandee(premierParam(sp.partie), {
    copie: Boolean(sujet.copie.trim()),
    notice: Boolean(sujet.notice.trim()),
  });
  const vueBrute = premierParam(sp.vue);
  const vue: VueDocument = vueBrute === "source" ? "source" : "lecture";
  // DocumentPanneau ajoute `&vue=source` : la base contient déjà une query.
  const baseHref = `/entrainement/${sujet.slug}?partie=${partie}`;

  return (
    <div className="mx-auto max-w-3xl px-6 py-12">
      <p className="text-sm">
        <Link href="/entrainement" className="underline">
          S&apos;entraîner
        </Link>
      </p>
      <h1 className="mt-4 font-serif text-3xl tracking-tight">
        {libelleConcoursInedit(sujet.concours)} {libelleFiliere(sujet.filiere)} {sujet.matiere}{" "}
        {sujet.annee}
      </h1>
      <p className="mt-4 border border-[#ededed] bg-[#fafafa] px-3 py-2 text-sm leading-relaxed">
        <strong>{sujet.etiquette}.</strong> Ce document n&apos;est pas une annale officielle du
        concours. {libelleMode(sujet.mode)}
        {sujet.theme ? ` — thème : ${sujet.theme}` : ""}. {dateCourte(sujet.cree_le)}.
      </p>
      <div className="segments mt-8" role="group" aria-label="Partie du sujet inédit">
        <Link
          href={hrefPartie(sujet.slug, "sujet")}
          className="segments__btn"
          aria-selected={partie === "sujet"}
        >
          Sujet
        </Link>
        {sujet.copie.trim() ? (
          <Link
            href={hrefPartie(sujet.slug, "copie")}
            className="segments__btn"
            aria-selected={partie === "copie"}
          >
            Copie de référence
          </Link>
        ) : null}
        {sujet.notice.trim() ? (
          <Link
            href={hrefPartie(sujet.slug, "notice")}
            className="segments__btn"
            aria-selected={partie === "notice"}
          >
            Notice
          </Link>
        ) : null}
      </div>
      <DocumentPanneau contenu={textePartie(partie, sujet)} baseHref={baseHref} vue={vue} />
    </div>
  );
}
