"use client";

import { useState } from "react";
import type { CopieDetail } from "@/lib/types";
import { CopieViewer } from "./CopieViewer";

export function CopieSelector({ copies }: { copies: CopieDetail[] }) {
  const [idx, setIdx] = useState(0);
  const copie = copies[idx];

  if (!copie) {
    return (
      <p className="text-stone-500">Aucune copie publiée pour cette épreuve.</p>
    );
  }

  return (
    <div>
      {copies.length > 1 && (
        <div className="mb-6 flex flex-wrap gap-2">
          {copies.map((c, i) => (
            <button
              key={c.id}
              type="button"
              onClick={() => setIdx(i)}
              className={`rounded-md px-3 py-1.5 text-sm font-medium transition ${
                i === idx
                  ? "bg-stone-900 text-white"
                  : "bg-stone-100 text-stone-700 hover:bg-stone-200"
              }`}
            >
              {c.provider}
            </button>
          ))}
        </div>
      )}

      <div className="mb-4 flex flex-wrap items-center gap-2">
        <span
          className={`rounded-full px-2.5 py-0.5 text-xs font-medium ${
            copie.type === "corrigé"
              ? "bg-indigo-50 text-indigo-800 ring-1 ring-indigo-200"
              : "bg-stone-100 text-stone-700 ring-1 ring-stone-200"
          }`}
        >
          {copie.type === "corrigé" ? "Corrigé" : "Copie IA"}
        </span>
        <span className="text-xs text-stone-500">{copie.model}</span>
        {copie.cout_usd && (
          <span className="text-xs text-stone-400">
            coût génération : {copie.cout_usd} $
          </span>
        )}
      </div>

      <CopieViewer contenu={copie.contenu} />

      {copie.analyse && (
        <details className="mt-10 rounded-lg border border-stone-200 bg-stone-50 p-4">
          <summary className="cursor-pointer font-medium text-stone-700">
            Audit question → rapport de jury
          </summary>
          <div className="mt-4">
            <CopieViewer contenu={copie.analyse} />
          </div>
        </details>
      )}
    </div>
  );
}