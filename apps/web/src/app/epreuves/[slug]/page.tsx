import Link from "next/link";
import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { detailEpreuve } from "@/lib/api";
import { CopieSelector } from "@/components/CopieSelector";

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  try {
    const ep = await detailEpreuve(slug);
    const label = ep.copies.some((c) => c.type === "corrigé")
      ? "Corrigé"
      : "Copie IA";
    return {
      title: `${label} ${ep.matiere} ${ep.concours} ${ep.annee}`,
      description: `${label} ${ep.matiere}, filière ${ep.filiere}, session ${ep.annee}.`,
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

  const corrige = ep.copies.some((c) => c.type === "corrigé");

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
      <header className="mt-4 flex flex-wrap items-end justify-between gap-6 border-b border-rule pb-6">
        <div>
          <p className="eyebrow">
            {ep.concours} · {ep.filiere} · session {ep.annee}
          </p>
          <h1 className="mt-2 font-serif text-4xl font-medium tracking-tight text-ink">
            {ep.matiere}
          </h1>
          <div className="mt-3 flex flex-wrap gap-2">
            {ep.has_sujet && <span className="chip">Sujet référencé</span>}
            {ep.has_rapport && <span className="chip chip--jury">Rapport de jury</span>}
            {corrige && <span className="chip chip--marge">Corrigé disponible</span>}
          </div>
        </div>
      </header>

      {/* La copie */}
      <div className="mt-10">
        <CopieSelector copies={ep.copies} />
      </div>
    </div>
  );
}
