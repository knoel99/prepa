import Link from "next/link";
import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { detailEpreuve, rapportMarkdown, sujetMarkdown } from "@/lib/api";
import { EpreuveTabs } from "@/components/EpreuveTabs";

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  try {
    const ep = await detailEpreuve(slug);
    const label = ep.has_corrige ? "Corrigé" : "Sujet et copie IA";
    return {
      title: `${label} ${ep.matiere} ${ep.concours} ${ep.annee}`,
      description:
        `${ep.matiere} ${ep.concours} ${ep.annee}, filière ${ep.filiere} : sujet, ` +
        "rapport de jury et corrigé IA — en PDF et en Markdown/LaTeX copiable.",
      alternates: { canonical: `/epreuves/${slug}` },
    };
  } catch {
    return { title: "Épreuve" };
  }
}

export default async function PageEpreuve({ params }: Props) {
  const { slug } = await params;
  let ep;
  try {
    ep = await detailEpreuve(slug);
  } catch {
    notFound();
  }

  // Les sources Markdown sont chargées côté serveur, en parallèle : la page arrive
  // complète, les onglets basculent ensuite sans aucune requête.
  const [sujetMd, rapportMd] = await Promise.all([
    ep.has_sujet_markdown ? sujetMarkdown(slug) : Promise.resolve(null),
    ep.has_rapport_markdown ? rapportMarkdown(slug) : Promise.resolve(null),
  ]);

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "LearningResource",
    name: `${ep.concours} ${ep.filiere} ${ep.matiere} ${ep.annee}`,
    educationalLevel: "preparatory class",
    inLanguage: "fr",
  };

  return (
    <div className="mx-auto max-w-5xl px-4 py-10">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />

      <Link href="/epreuves" className="mono text-xs text-ink-2 hover:text-ink">
        ← Catalogue
      </Link>

      {/* En-tête de l'épreuve */}
      <header className="mt-4 flex flex-wrap items-end justify-between gap-6 pb-6">
        <div>
          <p className="eyebrow">
            {ep.concours} · {ep.filiere} · session {ep.annee}
          </p>
          <h1 className="mt-2 font-serif text-4xl font-medium tracking-tight text-ink">
            {ep.matiere}
          </h1>
          <p className="mt-2 max-w-xl text-sm text-ink-2">
            Chaque document se lit dans la page (LaTeX rendu), se copie en Markdown en un
            clic, et reste disponible en PDF.
          </p>
        </div>
      </header>

      <EpreuveTabs
        slug={ep.slug}
        sujetMd={sujetMd?.contenu ?? null}
        rapportMd={rapportMd?.contenu ?? null}
        hasSujetPdf={ep.has_sujet}
        hasRapportPdf={ep.has_rapport}
        copies={ep.copies}
      />
    </div>
  );
}
