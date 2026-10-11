import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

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
      <div className="cadre mx-auto max-w-3xl">
        <h1 className="titre-page">Sujet d&apos;entraînement inédit</h1>
        <p className="mt-4 max-w-xl text-gris">
          Connectez-vous pour rouvrir ce sujet. Il n&apos;apparaît pas dans le catalogue des
          annales.
        </p>
        <div className="mt-8">
          <Link
            href={`/compte/connexion?ensuite=/entrainement/${slug}`}
            prefetch={false}
            className="bouton"
          >
            Connexion
          </Link>
        </div>
      </div>
    );
  }

  const charge = await chargerSujet(slug);
  if ("statut" in charge && charge.statut === 404) notFound();
  if ("erreur" in charge) {
    return (
      <div className="cadre mx-auto max-w-3xl">
        <h1 className="titre-page">Sujet inédit</h1>
        <p className="mt-4 text-sm text-danger" role="alert">
          {charge.erreur}
        </p>
        <p className="mt-6">
          <Link href="/entrainement" className="lien">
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
    <div className="cadre mx-auto max-w-3xl">
      <p className="text-sm">
        <Link href="/entrainement" className="lien">
          S&apos;entraîner
        </Link>
      </p>
      <h1 className="mt-4 titre-page">
        {libelleConcoursInedit(sujet.concours)} {libelleFiliere(sujet.filiere)} {sujet.matiere}{" "}
        {sujet.annee}
      </h1>
      <p className="mt-4 rounded-lg border border-filet bg-surface px-3 py-2 text-sm leading-relaxed">
        <strong>{sujet.etiquette}.</strong> Ce document n&apos;est pas une annale officielle du
        concours. {libelleMode(sujet.mode)}
        {sujet.theme ? ` — thème : ${sujet.theme}` : ""}. {dateCourte(sujet.cree_le)}.
      </p>
      <nav className="selecteur mt-6 mb-4" aria-label="Partie du sujet inédit">
        <Link
          href={hrefPartie(sujet.slug, "sujet")}
          className="selecteur__option"
          aria-current={partie === "sujet" ? "page" : undefined}
        >
          Sujet
        </Link>
        {sujet.copie.trim() ? (
          <Link
            href={hrefPartie(sujet.slug, "copie")}
            className="selecteur__option"
            aria-current={partie === "copie" ? "page" : undefined}
          >
            Copie de référence
          </Link>
        ) : null}
        {sujet.notice.trim() ? (
          <Link
            href={hrefPartie(sujet.slug, "notice")}
            className="selecteur__option"
            aria-current={partie === "notice" ? "page" : undefined}
          >
            Notice
          </Link>
        ) : null}
      </nav>
      <DocumentPanneau contenu={textePartie(partie, sujet)} baseHref={baseHref} vue={vue} />
    </div>
  );
}
