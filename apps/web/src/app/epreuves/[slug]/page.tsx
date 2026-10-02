import Link from "next/link";
import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { ApiException, detailEpreuve } from "@/lib/api";
import { EpreuveTabs, ongletActif, ongletDisponible } from "@/components/EpreuveTabs";
import type { VueDocument } from "@/components/DocumentPanneau";

type Props = {
  params: Promise<{ slug: string }>;
  searchParams: Promise<Record<string, string | string[] | undefined>>;
};

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  try {
    const ep = await detailEpreuve(slug);
    return { title: `${ep.matiere} ${ep.annee}` };
  } catch (error) {
    if (error instanceof ApiException && error.status === 404) notFound();
    return { title: "Épreuve" };
  }
}

export default async function PageEpreuve({ params, searchParams }: Props) {
  const { slug } = await params;
  const sp = await searchParams;
  const demande = sp.doc;
  const doc = Array.isArray(demande) ? demande[0] : demande;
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

  return (
    <div className="mx-auto max-w-3xl px-6 py-12">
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
        actif={ongletActif(doc, ongletDisponible(ep.sujet_url, ep.rapport_url, ep.copies))}
        vue={vue}
      />
    </div>
  );
}
