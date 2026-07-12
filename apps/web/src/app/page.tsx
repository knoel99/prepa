import { Suspense } from "react";
import { listerEpreuves } from "@/lib/api";
import type { EpreuveList } from "@/lib/types";
import { BasculeBanque } from "@/components/BasculeBanque";
import { CatalogueVide } from "@/components/CatalogueVide";
import { FiltresCatalogue } from "@/components/FiltresCatalogue";
import { GrilleAnnales } from "@/components/GrilleAnnales";
import { Pagination } from "@/components/Pagination";

export const metadata = {
  title: "La Belle Copie — sujets et corrigés",
  description:
    "Grille des écrits X-ENS MP : sujet et rapport sur polytechnique.edu, corrigés IA hébergés ici.",
};

// Miroir de PAGE_SIZE de l'API (apps/api/config/settings.py) — un test Django vérifie l'alignement.
const PAGE_SIZE = 100;

async function ListeEpreuves({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | undefined>>;
}) {
  const sp = await searchParams;
  const page = Math.max(1, Number(sp.page) || 1);
  const filtres = {
    // Défaut X-ENS/MP seulement quand aucune banque n'est demandée. Si concours est posé
    // (ex. HEC), ne pas forcer filiere=MP — sinon HEC (ECG) renverrait zéro épreuve.
    concours: sp.concours ?? "X-ENS",
    filiere: sp.filiere ?? (sp.concours ? undefined : "MP"),
    matiere: sp.matiere,
    annee: sp.annee ? Number(sp.annee) : undefined,
    q: sp.q,
    page: page > 1 ? page : undefined,
  };
  const avecFiltres = Boolean(
    sp.concours || sp.filiere || sp.matiere || sp.annee || sp.q,
  );

  let count = 0;
  let epreuves: EpreuveList[] = [];
  try {
    const data = await listerEpreuves(filtres);
    // Masque les fiches sans rien à consulter (ex. ligne d'épreuve périmée en base,
    // sans sujet/rapport officiel ni corrigé) — elles n'ont pas de section à afficher.
    epreuves = data.results.filter(
      (e) => e.sujet_url || e.rapport_url || e.has_corrige || e.nb_copies > 0,
    );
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

  return (
    <div>
      <GrilleAnnales epreuves={epreuves} />
      {count > PAGE_SIZE && (
        <Pagination count={count} page={page} pageSize={PAGE_SIZE} searchParams={sp} />
      )}
    </div>
  );
}

export default function Accueil({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | undefined>>;
}) {
  return (
    <div className="mx-auto max-w-6xl px-4 py-12">
      <p className="eyebrow">Écrits · classes préparatoires</p>
      <h1 className="mt-3 font-serif text-4xl font-semibold tracking-tight text-ink">
        Sujets et corrigés
      </h1>
      <p className="mt-3 max-w-2xl text-ink-2">
        Une grille par matière, les colonnes sont les sessions. Le sujet et le rapport
        ouvrent le PDF officiel de la banque ; seul le corrigé IA est lu ici.
      </p>

      <div className="mt-6">
        <Suspense fallback={<div className="h-9 w-56 animate-pulse rounded-md bg-panel" />}>
          <BasculeBanque />
        </Suspense>
      </div>

      <div className="mt-6">
        <Suspense fallback={<div className="h-11 animate-pulse rounded-lg bg-panel" />}>
          <FiltresCatalogue />
        </Suspense>
      </div>

      <div className="mt-10">
        <Suspense
          fallback={
            <div className="space-y-8">
              {[1, 2].map((i) => (
                <div key={i} className="h-40 animate-pulse rounded-lg bg-panel" />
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