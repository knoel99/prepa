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

/** Légende du code couleur — enseigne, en trois marques, la thèse du produit. */
function Legende() {
  const items = [
    { cle: "Sujet", couleur: "var(--color-ink-2)", texte: "l'épreuve, telle que posée" },
    { cle: "Copie", couleur: "var(--color-encre)", texte: "la main de l'IA-candidate" },
    { cle: "Jury", couleur: "var(--color-jury)", texte: "relu à l'aune du rapport" },
  ];
  return (
    <dl className="bc-legende reveal reveal-4" aria-label="Code couleur">
      {items.map((it) => (
        <div key={it.cle} className="bc-legende__item">
          <span className="bc-legende__pastille" style={{ background: it.couleur }} aria-hidden />
          <dt className="bc-legende__cle">{it.cle}</dt>
          <dd className="text-ink-2">{it.texte}</dd>
        </div>
      ))}
    </dl>
  );
}

export default function Accueil({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | undefined>>;
}) {
  return (
    <div className="mx-auto max-w-6xl px-4 pb-16 pt-10 sm:pt-14">
      {/* Hero éditorial — la marge du correcteur se trace, l'annotation « Vu. »
          se pose : la copie, lue par le jury, rendue visible. */}
      <header className="bc-hero seyes marge-trace">
        <span className="marge-note" aria-hidden>
          Vu.
        </span>
        <p className="eyebrow reveal reveal-1">Écrits · classes préparatoires · X-ENS → toutes banques</p>
        <h1 className="bc-titre reveal reveal-2 mt-4 max-w-4xl">
          Le sujet, le rapport du jury,
          <br />
          <em>et la copie</em> qui va avec.
        </h1>
        <p className="reveal reveal-3 mt-6 max-w-2xl text-lg leading-relaxed text-ink-2">
          Pour chaque épreuve, une <strong className="font-semibold text-ink">copie complète</strong>{" "}
          rédigée au programme du bon millésime, qui suit la numérotation du sujet et n&apos;emploie
          que des outils autorisés — <span className="text-marge">relue à l&apos;aune du rapport du jury</span>.
          Lecture libre, sans compte, Markdown copiable en un clic.
        </p>
        <div className="mt-7">
          <Legende />
        </div>
      </header>

      {/* Bande d'outils : le sélecteur de banque et les filtres, façon en-tête de copie. */}
      <section
        aria-label="Explorer le catalogue"
        className="bc-barre mt-12 flex flex-col gap-4 p-4 sm:flex-row sm:items-center sm:justify-between sm:gap-6"
      >
        <Suspense fallback={<div className="h-9 w-56 animate-pulse rounded-md bg-panel" />}>
          <BasculeBanque />
        </Suspense>
        <Suspense fallback={<div className="h-11 flex-1 animate-pulse rounded-md bg-panel" />}>
          <FiltresCatalogue />
        </Suspense>
      </section>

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