import { Suspense } from "react";
import { listerEpreuves } from "@/lib/api";
import type { EpreuveList } from "@/lib/types";
import { CatalogueVide } from "@/components/CatalogueVide";
import { EpreuveCard } from "@/components/EpreuveCard";
import { FiltresCatalogue } from "@/components/FiltresCatalogue";
import { Pagination } from "@/components/Pagination";

export const metadata = {
  title: "La Belle Copie — sujets et corrigés",
  description:
    "Sujets, rapports de jury et corrigés IA X / X-ENS — consultables en Markdown/LaTeX, énoncé à la source officielle.",
};

// Doit rester aligné sur REST_FRAMEWORK["PAGE_SIZE"] côté API.
const PAGE_SIZE = 24;

const ORDRE_MATIERE = ["Maths A", "Maths B", "Physique", "Informatique A"];

function grouper(epreuves: EpreuveList[]): [string, EpreuveList[]][] {
  const groupes = new Map<string, EpreuveList[]>();
  for (const ep of epreuves) {
    const liste = groupes.get(ep.matiere) ?? [];
    liste.push(ep);
    groupes.set(ep.matiere, liste);
  }
  return [...groupes.entries()].sort((a, b) => {
    const ia = ORDRE_MATIERE.indexOf(a[0]);
    const ib = ORDRE_MATIERE.indexOf(b[0]);
    return (ia === -1 ? 99 : ia) - (ib === -1 ? 99 : ib);
  });
}

async function ListeEpreuves({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | undefined>>;
}) {
  const sp = await searchParams;
  const page = Math.max(1, Number(sp.page) || 1);
  const filtres = {
    concours: sp.concours,
    filiere: sp.filiere,
    matiere: sp.matiere,
    annee: sp.annee ? Number(sp.annee) : undefined,
    q: sp.q,
    page: page > 1 ? page : undefined,
  };
  const avecFiltres = Boolean(sp.concours || sp.filiere || sp.matiere || sp.annee || sp.q);

  let count = 0;
  let epreuves: EpreuveList[] = [];
  try {
    const data = await listerEpreuves(filtres);
    epreuves = data.results;
    count = data.count;
  } catch {
    return (
      <div className="paper seyes rounded-lg p-8 text-center">
        <p className="eyebrow text-marge">API hors ligne</p>
        <p className="mt-3 text-ink-2">
          Le catalogue n&apos;a pas répondu. Lancez <code className="mono text-sm text-ink">make dev</code>{" "}
          (API Django sur le port 8000).
        </p>
      </div>
    );
  }

  if (epreuves.length === 0) {
    if (!avecFiltres) return <CatalogueVide />;
    return (
      <div className="paper seyes rounded-lg p-10 text-center">
        <p className="font-serif text-xl text-ink">Aucune épreuve ne correspond</p>
        <p className="mt-2 text-ink-2">Élargissez les filtres ou videz la recherche.</p>
      </div>
    );
  }

  const groupes = grouper(epreuves);

  return (
    <div>
      <div className="space-y-12">
        {groupes.map(([matiere, liste]) => (
          <section key={matiere}>
            <div className="flex items-baseline justify-between border-b border-rule pb-2">
              <h2 className="font-serif text-2xl font-medium text-ink">{matiere}</h2>
              <span className="mono text-xs text-ink-2">
                {liste.length} épreuve{liste.length > 1 ? "s" : ""}
              </span>
            </div>
            <div className="mt-5 grid gap-3">
              {liste
                .sort((a, b) => b.annee - a.annee)
                .map((ep) => (
                  <EpreuveCard key={ep.slug} ep={ep} />
                ))}
            </div>
          </section>
        ))}
      </div>
      <Pagination count={count} page={page} pageSize={PAGE_SIZE} searchParams={sp} />
    </div>
  );
}

export default function Accueil({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | undefined>>;
}) {
  return (
    <div className="mx-auto max-w-5xl px-4 py-12">
      <p className="eyebrow">X / X-ENS · MP</p>
      <h1 className="mt-3 font-serif text-4xl font-semibold tracking-tight text-ink">
        Sujets et corrigés
      </h1>
      <p className="mt-3 max-w-xl text-ink-2">
        Rapports de jury et corrigés IA, classés par matière. Lecture libre, sans
        compte — l&apos;énoncé se consulte à la source officielle.
      </p>

      <div className="mt-8">
        <Suspense fallback={<div className="h-11 animate-pulse rounded-lg bg-panel" />}>
          <FiltresCatalogue />
        </Suspense>
      </div>

      <div className="mt-10">
        <Suspense
          fallback={
            <div className="grid gap-3 sm:grid-cols-2">
              {[1, 2, 3, 4].map((i) => (
                <div key={i} className="h-20 animate-pulse rounded-lg bg-panel" />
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
