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
    <div className="mx-auto max-w-5xl px-4 py-10">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />

      <Link href="/" className="mono text-xs text-encre hover:text-encre-dark">
        ← Catalogue
      </Link>

      <header className="mt-4 flex flex-wrap items-end justify-between gap-6 pb-6">
        <div>
          <p className="eyebrow">
            {ep.concours} · {ep.filiere} · session {ep.annee} ·{" "}
            {ep.annee <= 2022 ? "programme 2013" : "programme 2021"}
          </p>
          <h1 className="mt-2 font-serif text-4xl font-semibold tracking-tight text-ink sm:text-5xl">
            {ep.matiere} <span className="font-medium text-ink-2/70">— {ep.annee}</span>
          </h1>
          <p className="mt-2 max-w-xl text-sm text-ink-2">
            Corrigé IA en lecture et copie Markdown. Sujet et rapport : lien direct vers la
            banque.
          </p>
        </div>
      </header>

      <EpreuveTabs
        concours={ep.concours}
        annee={ep.annee}
        sujetUrl={ep.sujet_url}
        rapportUrl={ep.rapport_url}
        hasSujet={ep.has_sujet}
        hasRapport={ep.has_rapport}
        copies={ep.copies}
      />
    </div>
  );
}