import Link from "next/link";
import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { detailEpreuve, rapportMarkdown } from "@/lib/api";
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
        `${ep.matiere} ${ep.concours} ${ep.annee}, filière ${ep.filiere} : rapport ` +
        "de jury et corrigé IA en Markdown/LaTeX copiable — énoncé consulté à la source officielle.",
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

  // Ligne légale : le Markdown du SUJET n'est plus chargé ni rendu — l'énoncé
  // n'est pas rehébergé (l'onglet Sujet renvoie au PDF officiel de la banque).
  const rapportMd = ep.has_rapport_markdown ? await rapportMarkdown(slug) : null;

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

      <Link href="/epreuves" className="mono text-xs text-encre hover:text-encre-dark">
        ← Catalogue
      </Link>

      {/* En-tête de l'épreuve */}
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
            Rapport et corrigé se lisent dans la page (LaTeX rendu) et se copient en
            Markdown en un clic. L&apos;énoncé se consulte à la source officielle.
          </p>
        </div>
      </header>

      <EpreuveTabs
        slug={ep.slug}
        concours={ep.concours}
        annee={ep.annee}
        rapportMd={rapportMd?.contenu ?? null}
        hasSujetPdf={ep.has_sujet}
        hasRapportPdf={ep.has_rapport}
        copies={ep.copies}
      />
    </div>
  );
}
