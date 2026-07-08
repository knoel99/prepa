"use client";

import { useState, type ReactNode } from "react";
import { CopieViewer } from "./CopieViewer";
import { CopierBouton } from "./CopierBouton";

/**
 * Panneau de consultation d'un document (sujet, rapport, copie) :
 * - vue « Lecture » : Markdown rendu (LaTeX via KaTeX) ;
 * - vue « Source » : le Markdown/LaTeX brut, copiable en un clic ;
 * - accès au PDF original s'il existe.
 * Aucune requête ici : le contenu arrive du serveur (SSR), la bascule est instantanée.
 */
export function DocumentPanneau({
  contenu,
  pdfHref,
  enTete,
  pied,
}: {
  contenu: string;
  pdfHref?: string;
  enTete?: ReactNode;
  pied?: ReactNode;
}) {
  const [vue, setVue] = useState<"lecture" | "source">("lecture");

  const bouton = (v: "lecture" | "source", label: string) => (
    <button
      type="button"
      onClick={() => setVue(v)}
      aria-pressed={vue === v}
      className={`mono rounded-md px-3 py-1.5 text-[0.75rem] transition ${
        vue === v ? "bg-ink text-paper" : "text-ink-2 hover:text-ink"
      }`}
    >
      {label}
    </button>
  );

  return (
    <div>
      <div className="mb-5 flex flex-wrap items-center justify-between gap-3 border-b border-rule pb-4">
        <div className="flex min-w-0 items-center gap-3">{enTete}</div>
        <div className="flex items-center gap-2">
          <div className="flex rounded-md border border-rule p-0.5">
            {bouton("lecture", "Lecture")}
            {bouton("source", "Source")}
          </div>
          <CopierBouton texte={contenu} />
          {pdfHref && (
            <a
              href={pdfHref}
              target="_blank"
              rel="noopener"
              className="mono rounded-md border border-rule px-3 py-1.5 text-[0.75rem] text-ink-2 transition hover:border-ink hover:text-ink"
            >
              PDF ↗
            </a>
          )}
        </div>
      </div>

      {vue === "lecture" ? (
        <CopieViewer contenu={contenu} />
      ) : (
        <pre className="overflow-x-auto rounded-lg border border-rule bg-panel/60 p-5 text-[0.85rem] leading-relaxed text-ink whitespace-pre-wrap">
          {contenu}
        </pre>
      )}

      {pied}
    </div>
  );
}
