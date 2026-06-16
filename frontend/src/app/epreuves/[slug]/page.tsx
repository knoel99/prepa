import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { detailEpreuve } from "@/lib/api";
import { CopieSelector } from "@/components/CopieSelector";
import { TutorButton } from "@/components/TutorButton";

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  try {
    const ep = await detailEpreuve(slug);
    const label =
      ep.copies[0]?.type === "corrigé" ? "Corrigé" : "Copie IA";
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

  const titre = `${ep.matiere} ${ep.annee}`;

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "LearningResource",
    name: `${ep.concours} ${ep.filiere} ${ep.matiere} ${ep.annee}`,
    educationalLevel: "preparatory class",
    inLanguage: "fr",
  };

  return (
    <div className="mx-auto max-w-3xl px-4 py-10">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />
      <p className="text-sm font-medium uppercase tracking-wide text-stone-500">
        {ep.concours} · {ep.filiere}
      </p>
      <h1 className="mt-1 font-serif text-3xl font-semibold text-stone-900">
        {ep.matiere} — {ep.annee}
      </h1>
      <div className="mt-4 flex flex-wrap gap-3">
        <TutorButton slug={ep.slug} titre={titre} />
      </div>
      <div className="mt-10 rounded-xl border border-stone-200 bg-white p-6 shadow-sm sm:p-8">
        <CopieSelector copies={ep.copies} />
      </div>
    </div>
  );
}