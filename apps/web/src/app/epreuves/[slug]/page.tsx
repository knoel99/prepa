import Link from "next/link";
import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { ApiException, detailEpreuve } from "@/lib/api";
import { JsonLd } from "@/components/JsonLd";
import { EpreuveTabs } from "@/components/EpreuveTabs";
import type { VueDocument } from "@/components/DocumentPanneau";
import { ongletDisponible } from "@/lib/onglets";
import {
  descriptionEpreuve,
  donneesFilAriane,
  metaPage,
  premierParam,
  referencementEpreuve,
  titreEpreuve,
} from "@/lib/seo";

type Props = {
  params: Promise<{ slug: string }>;
  searchParams: Promise<Record<string, string | string[] | undefined>>;
};

export async function generateMetadata({ params, searchParams }: Props): Promise<Metadata> {
  const { slug } = await params;
  const sp = await searchParams;
  try {
    const ep = await detailEpreuve(slug);
    const ref = referencementEpreuve(
      slug,
      premierParam(sp.doc),
      ongletDisponible(ep.sujet_url, ep.rapport_url, ep.copies),
    );
    return metaPage({
      titre: titreEpreuve(ep),
      description: descriptionEpreuve(ep),
      canonical: ref.canonical,
      noindex: ref.noindex,
    });
  } catch (error) {
    if (error instanceof ApiException && error.status === 404) notFound();
    return { title: "Épreuve", robots: { index: false, follow: false } };
  }
}

export default async function PageEpreuve({ params, searchParams }: Props) {
  const { slug } = await params;
  const sp = await searchParams;
  const doc = premierParam(sp.doc);
  const vueDemande = sp.vue;
  const vueBrute = Array.isArray(vueDemande) ? vueDemande[0] : vueDemande;
  const vue: VueDocument = vueBrute === "source" ? "source" : "lecture";
  let ep;
  try {
    ep = await detailEpreuve(slug);
  } catch (error) {
    if (error instanceof ApiException && error.status === 404) ep = undefined;
    else throw error;
  }
  if (!ep) notFound();

  const ref = referencementEpreuve(
    ep.slug,
    doc,
    ongletDisponible(ep.sujet_url, ep.rapport_url, ep.copies),
  );

  return (
    <div className="mx-auto max-w-3xl px-6 py-12">
      {!ref.noindex && (
        <JsonLd data={donneesFilAriane(`${ep.matiere} ${ep.annee}`, ref.canonical)} />
      )}
      <Link href="/" className="text-sm text-neutral-500 underline">
        Catalogue
      </Link>
      <header className="mt-6">
        <p className="text-sm text-neutral-500">
          {ep.concours} · {ep.filiere} · {ep.annee}
        </p>
        <h1 className="mt-1 font-serif text-3xl tracking-tight">{ep.matiere}</h1>
      </header>
      <EpreuveTabs
        slug={ep.slug}
        sujetUrl={ep.sujet_url}
        rapportUrl={ep.rapport_url}
        copies={ep.copies}
        actif={ref.actif}
        vue={vue}
      />
    </div>
  );
}
