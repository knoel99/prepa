"use client";

import { useMemo } from "react";
import type { CopieDetail } from "@/lib/types";
import { CopieViewer, ancre } from "./CopieViewer";

function sommaire(contenu: string): { id: string; titre: string }[] {
  const titres: { id: string; titre: string }[] = [];
  for (const ligne of contenu.split("\n")) {
    const m = /^##\s+(.+?)\s*$/.exec(ligne);
    if (m) titres.push({ id: ancre(m[1]), titre: m[1] });
  }
  return titres;
}

/**
 * Choisit LA copie à exposer au client parmi celles publiées.
 * Règle : un seul document par épreuve — le meilleur — sans jamais montrer
 * le banc d'essai interne (modèle, provider, coût de génération). La sélection
 * du modèle est un choix éditorial tranché en coulisse (cf. /methode) ;
 * le client lit le résultat, pas la comparaison.
 * Priorité : corrigé publié › copie IA publiée › premier document disponible.
 */
function choisirCopie(copies: CopieDetail[]): CopieDetail | undefined {
  const publiees = copies.filter((c) => c.published);
  const pool = publiees.length > 0 ? publiees : copies;
  const rang = (c: CopieDetail) => (c.type === "corrigé" ? 0 : 1);
  return [...pool].sort((a, b) => rang(a) - rang(b))[0];
}

export function CopieSelector({ copies }: { copies: CopieDetail[] }) {
  const copie = useMemo(() => choisirCopie(copies), [copies]);
  const toc = useMemo(() => (copie ? sommaire(copie.contenu) : []), [copie]);

  if (!copie) {
    return (
      <div className="paper seyes rounded-lg p-10 text-center">
        <p className="font-serif text-lg text-ink">
          Aucune copie publiée pour cette épreuve
        </p>
        <p className="mt-2 text-sm text-ink-2">
          Le sujet est référencé, mais le corrigé n&apos;est pas encore publié.
        </p>
      </div>
    );
  }

  const corrige = copie.type === "corrigé";

  return (
    <div>
      {/* Bandeau : la nature du document, sans jargon de modèle ni coût.
          Le client sait s'il lit un corrigé (calé sur le jury) ou une copie IA. */}
      <div className="mb-6 flex flex-wrap items-center gap-3 border-b border-rule pb-4">
        {corrige ? (
          <>
            <span className="stamp">✓ Vu — jury</span>
            <span className="text-sm text-ink-2">
              Corrigé relu à l&apos;aune du rapport de jury de l&apos;épreuve.
            </span>
          </>
        ) : (
          <>
            <span className="chip">Copie IA</span>
            <span className="text-sm text-ink-2">
              Copie au programme et sur annales — sans le rapport de cette
              épreuve.
            </span>
          </>
        )}
      </div>

      <div className="lg:grid lg:grid-cols-[1fr_13rem] lg:gap-8">
        <div className="marge lg:order-1">
          <CopieViewer contenu={copie.contenu} />

          {copie.analyse && (
            <details className="mt-12 rounded-lg border border-rule bg-panel/60 p-5">
              <summary className="mono cursor-pointer text-[0.8rem] uppercase tracking-wide text-ink">
                Audit question → rapport de jury
              </summary>
              <p className="mt-2 text-sm text-ink-2">
                Question par question : ce que le jury a valorisé ou sanctionné.
              </p>
              <div className="mt-4">
                <CopieViewer contenu={copie.analyse} />
              </div>
            </details>
          )}
        </div>

        {/* Sommaire des questions */}
        {toc.length > 0 && (
          <aside className="hidden lg:order-2 lg:block">
            <div className="sticky top-24">
              <p className="eyebrow">Sommaire</p>
              <nav className="mt-3 flex flex-col gap-1.5 border-l border-rule">
                {toc.map((t) => (
                  <a
                    key={t.id}
                    href={`#${t.id}`}
                    className="-ml-px border-l border-transparent pl-3 text-sm text-ink-2 transition hover:border-marge hover:text-ink"
                  >
                    {t.titre}
                  </a>
                ))}
              </nav>
            </div>
          </aside>
        )}
      </div>
    </div>
  );
}
