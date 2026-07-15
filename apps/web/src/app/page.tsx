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
    // Panne réseau ou API arrêtée : état d'échec dessiné, jamais silencieux.
    return (
      <div className="verre p-10 text-center">
        <p className="eyebrow eyebrow--corail">API hors ligne</p>
        <p className="mx-auto mt-3 max-w-md text-brume">
          Le catalogue n&apos;a pas répondu. Lancez{" "}
          <code className="mono text-sm text-craie">make dev</code>{" "}
          (API Django sur le port 8000), puis rechargez cette page.
        </p>
      </div>
    );
  }

  if (epreuves.length === 0) {
    if (!avecFiltres) return <CatalogueVide />;
    return (
      <div className="verre p-10 text-center">
        <p className="font-display text-xl text-craie">Aucune épreuve ne correspond</p>
        <p className="mt-2 text-brume">Élargissez les filtres ou videz la recherche.</p>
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

/** Légende du code lumière : ce que disent l'encre, la craie et la menthe. */
function Legende() {
  const items = [
    { cle: "Sujet", couleur: "var(--color-brume)", texte: "l'épreuve, telle que posée" },
    { cle: "Copie", couleur: "var(--color-encre)", texte: "la main de l'IA-candidate" },
    { cle: "Jury", couleur: "var(--color-menthe)", texte: "relue à l'aune du rapport" },
  ];
  return (
    <ul className="flex flex-wrap gap-2" aria-label="Code couleur">
      {items.map((it) => (
        <li key={it.cle} className="jeton">
          <span className="jeton__pastille" style={{ background: it.couleur, color: it.couleur }} aria-hidden />
          <span className="mono text-[0.68rem] font-semibold uppercase tracking-[0.12em] text-craie">
            {it.cle}
          </span>
          <span className="hidden sm:inline">{it.texte}</span>
        </li>
      ))}
    </ul>
  );
}

export default function Accueil({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | undefined>>;
}) {
  return (
    <div className="mx-auto max-w-6xl px-4 pb-16 pt-8 sm:pt-14">
      {/* Hero — la thèse matérielle de la charte, énoncée en toutes lettres. */}
      <header>
        <p className="eyebrow reveal reveal-1">Annales · X-ENS MP → toutes banques</p>
        <h1 className="hero-titre reveal reveal-2 mt-4 max-w-4xl">
          L&apos;annale <em>sous verre</em>,
          <br />
          la copie sur papier.
        </h1>
        {/* Rupture de grille volontaire : le chapô décroche à droite, filet en marge. */}
        <div className="reveal reveal-3 mt-8 max-w-2xl border-l border-white/15 pl-6 sm:ml-[14%]">
          <p className="text-lg leading-relaxed text-brume">
            Pour chaque épreuve : le sujet officiel, le rapport du jury, et une{" "}
            <strong className="font-semibold text-craie">copie complète</strong>{" "}
            rédigée par IA au programme du bon millésime — relue à l&apos;aune de ce même
            rapport. Lecture libre, sans compte, Markdown copiable en un clic.
          </p>
          <div className="mt-5">
            <Legende />
          </div>
        </div>
      </header>

      {/* Bande d'outils : banque, recherche et filtres sous le même verre. */}
      <section
        aria-label="Explorer le catalogue"
        className="verre reveal reveal-4 mt-12 flex flex-col gap-4 p-4 sm:flex-row sm:flex-wrap sm:items-center"
      >
        <Suspense fallback={<div className="h-10 w-56 animate-pulse rounded-full bg-white/5" />}>
          <BasculeBanque />
        </Suspense>
        <Suspense fallback={<div className="h-10 flex-1 animate-pulse rounded-full bg-white/5" />}>
          <FiltresCatalogue />
        </Suspense>
      </section>

      <div className="mt-10">
        <Suspense
          fallback={
            <div className="space-y-8">
              {[1, 2].map((i) => (
                <div key={i} className="h-44 animate-pulse rounded-3xl bg-white/5" />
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
