"use client";

import { useMemo, useState } from "react";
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

export function CopieSelector({ copies }: { copies: CopieDetail[] }) {
  const [idx, setIdx] = useState(0);
  const copie = copies[idx];
  const toc = useMemo(() => (copie ? sommaire(copie.contenu) : []), [copie]);

  if (!copie) {
    return (
      <div className="paper seyes rounded-lg p-10 text-center">
        <p className="font-serif text-lg text-ink">
          Aucune copie publiée pour cette épreuve
        </p>
        <p className="mt-2 text-sm text-ink-2">
          Le sujet est référencé, mais la copie n&apos;est pas encore générée.
        </p>
      </div>
    );
  }

  const corrige = copie.type === "corrigé";

  return (
    <div>
      {/* Sélecteur de provider */}
      {copies.length > 1 && (
        <div className="mb-5 flex flex-wrap items-center gap-2">
          <span className="eyebrow mr-1">Modèle</span>
          {copies.map((c, i) => (
            <button
              key={c.id}
              type="button"
              onClick={() => setIdx(i)}
              className={`mono rounded-md px-3 py-1.5 text-[0.75rem] transition ${
                i === idx
                  ? "bg-ink text-paper"
                  : "border border-rule bg-white text-ink-2 hover:text-ink"
              }`}
            >
              {c.provider}
            </button>
          ))}
        </div>
      )}

      {/* Bandeau méta de la copie */}
      <div className="mb-6 flex flex-wrap items-center gap-3 border-b border-rule pb-4">
        {corrige ? (
          <span className="stamp">✓ Vu — jury</span>
        ) : (
          <span className="chip">Copie IA</span>
        )}
        <span className="mono text-xs text-ink-2">{copie.model}</span>
        {copie.cout_usd && (
          <span className="mono text-xs text-ink-2">
            génération {copie.cout_usd} $
          </span>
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
