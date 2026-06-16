import { Suspense } from "react";
import { listerEpreuves } from "@/lib/api";
import { EpreuveCard } from "@/components/EpreuveCard";
import { FiltresCatalogue } from "@/components/FiltresCatalogue";

export const metadata = {
  title: "Catalogue des épreuves",
  description: "Copies IA et corrigés X / X-ENS par concours, filière et matière.",
};

async function ListeEpreuves({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | undefined>>;
}) {
  const sp = await searchParams;
  const filtres = {
    concours: sp.concours,
    filiere: sp.filiere,
    matiere: sp.matiere,
    annee: sp.annee ? Number(sp.annee) : undefined,
  };

  let epreuves: Awaited<ReturnType<typeof listerEpreuves>>["results"] = [];
  try {
    const data = await listerEpreuves(filtres);
    epreuves = data.results;
  } catch {
    return (
      <p className="rounded-lg border border-amber-200 bg-amber-50 p-4 text-sm text-amber-900">
        Impossible de joindre l&apos;API. Lancez Django sur le port 8000 puis
        exécutez <code className="font-mono">ingest_catalogue</code>.
      </p>
    );
  }

  if (epreuves.length === 0) {
    return (
      <p className="text-stone-500">
        Aucune épreuve trouvée. Ingérez des copies avec{" "}
        <code className="font-mono text-sm">manage.py ingest_catalogue</code>.
      </p>
    );
  }

  return (
    <div className="grid gap-4 sm:grid-cols-2">
      {epreuves.map((ep) => (
        <EpreuveCard key={ep.slug} ep={ep} />
      ))}
    </div>
  );
}

export default function PageCatalogue({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | undefined>>;
}) {
  return (
    <div className="mx-auto max-w-5xl px-4 py-10">
      <h1 className="font-serif text-3xl font-semibold text-stone-900">
        Catalogue
      </h1>
      <p className="mt-2 text-stone-600">
        Épreuves X / X-ENS avec copies IA publiées gratuitement.
      </p>
      <div className="mt-6">
        <Suspense fallback={<div className="h-10 animate-pulse rounded bg-stone-100" />}>
          <FiltresCatalogue />
        </Suspense>
      </div>
      <div className="mt-8">
        <Suspense
          fallback={
            <div className="grid gap-4 sm:grid-cols-2">
              {[1, 2, 3, 4].map((i) => (
                <div key={i} className="h-28 animate-pulse rounded-lg bg-stone-100" />
              ))}
            </div>
          }
        >
          <ListeEpreuves searchParams={searchParams} />
        </Suspense>
      </div>
    </div>
  );
}