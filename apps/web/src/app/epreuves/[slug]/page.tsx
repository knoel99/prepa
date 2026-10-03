import Link from "next/link";
import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { ApiException, detailEpreuve } from "@/lib/api";
import { JsonLd } from "@/components/JsonLd";
import { EpreuveTabs } from "@/components/EpreuveTabs";
import type { VueDocument } from "@/components/DocumentPanneau";
import { ongletDisponible, type Onglet, type StockDocuments } from "@/lib/onglets";
import type { EpreuveDetail } from "@/lib/types";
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

function texteOuRien(valeur: string | null | undefined): string | null {
  if (typeof valeur !== "string" || !valeur.trim()) return null;
  return valeur;
}

function stockDe(ep: EpreuveDetail): StockDocuments {
  return {
    sujetMarkdown: ep.has_sujet_markdown || Boolean(texteOuRien(ep.sujet_markdown)),
    rapportMarkdown: ep.has_rapport_markdown || Boolean(texteOuRien(ep.rapport_markdown)),
    sujetPdf: ep.has_sujet_pdf,
    rapportPdf: ep.has_rapport_pdf,
    copieMarkdown: ep.has_copie_markdown || Boolean(texteOuRien(ep.copie_markdown)),
    copiePdf: ep.has_copie_pdf,
  };
}

function dispoDe(ep: EpreuveDetail) {
  return ongletDisponible(
    ep.sujet_url,
    ep.rapport_url,
    ep.copies,
    stockDe(ep),
    ep.copies_commentees,
  );
}

function texteActif(ep: EpreuveDetail, actif: Onglet | null): string | null {
  if (actif === "sujet") return texteOuRien(ep.sujet_markdown);
  if (actif === "rapport") return texteOuRien(ep.rapport_markdown);
  if (actif === "copie" && ep.copies_commentees.length === 0) {
    if (!ep.copies.some((c) => !c.avec_rapport_jury && c.contenu.trim())) {
      return texteOuRien(ep.copie_markdown);
    }
  }
  return null;
}

export async function generateMetadata({ params, searchParams }: Props): Promise<Metadata> {
  const { slug } = await params;
  const sp = await searchParams;
  try {
    const ep = await detailEpreuve(slug);
    const ref = referencementEpreuve(slug, premierParam(sp.doc), dispoDe(ep));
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

  const ref = referencementEpreuve(ep.slug, doc, dispoDe(ep));
  const texteStocke = texteActif(ep, ref.actif);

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
        copiesCommentees={ep.copies_commentees}
        stock={stockDe(ep)}
        texteStocke={texteStocke}
        actif={ref.actif}
        vue={vue}
      />
    </div>
  );
}
