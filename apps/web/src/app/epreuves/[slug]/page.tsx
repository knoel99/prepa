import Link from "next/link";
import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { detailEpreuve } from "@/lib/api";
import { EpreuveTabs } from "@/components/EpreuveTabs";

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  try {
    const ep = await detailEpreuve(slug);
    const label = ep.has_corrige ? "Corrigé" : "Copie IA";
    return {
      title: `${label} ${ep.matiere} ${ep.concours} ${ep.annee}`,
      description:
        `${ep.matiere} ${ep.concours} ${ep.annee}, filière ${ep.filiere} : corrigé IA ` +
        "hébergé ici — sujet et rapport sur la banque d'origine.",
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

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "LearningResource",
    name: `${ep.concours} ${ep.filiere} ${ep.matiere} ${ep.annee}`,
    educationalLevel: "preparatory class",
    inLanguage: "fr",
  };

  return (
    <div className="mx-auto max-w-5xl px-4 pb-16 pt-4">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />

      <Link href="/" className="mono text-xs text-encre transition hover:text-craie">
        ← Catalogue
      </Link>

      <header className="mt-5 pb-8">
        <p className="eyebrow reveal reveal-1">
          {ep.concours} · {ep.filiere} · session {ep.annee} ·{" "}
          {ep.annee <= 2022 ? "programme 2013" : "programme 2021"}
        </p>
        <h1 className="reveal reveal-2 mt-3 font-display text-4xl font-semibold tracking-tight text-craie sm:text-5xl">
          {ep.matiere} <span className="font-medium text-brume">— {ep.annee}</span>
        </h1>
        <p className="reveal reveal-3 mt-3 max-w-xl text-sm text-brume">
          Corrigé IA en lecture sur papier, source Markdown copiable. Sujet et rapport :
          lien direct vers la banque.
        </p>
      </header>

      <EpreuveTabs
        concours={ep.concours}
        sujetUrl={ep.sujet_url}
        rapportUrl={ep.rapport_url}
        hasSujet={ep.has_sujet}
        hasRapport={ep.has_rapport}
        copies={ep.copies}
      />
    </div>
  );
}
