"use client";

import { useState, type ReactNode } from "react";
import { CopieViewer } from "./CopieViewer";
import { CopierBouton } from "./CopierBouton";

/**
 * Panneau de consultation d'un document : la barre d'outils reste sur le verre,
 * le document lui-même se lit sur LA FEUILLE (papier opaque — la seule surface
 * claire de la charte). Deux vues :
 * - « Lecture » : Markdown rendu (LaTeX via KaTeX) ;
 * - « Source » : le Markdown/LaTeX brut, copiable en un clic.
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
      className="segments__btn"
    >
      {label}
    </button>
  );

  return (
    <div>
      <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
        <div className="flex min-w-0 flex-wrap items-center gap-3">{enTete}</div>
        <div className="flex flex-wrap items-center gap-2">
          <div className="segments segments--mini" role="group" aria-label="Vue du document">
            {bouton("lecture", "Lecture")}
            {bouton("source", "Source")}
          </div>
          <CopierBouton texte={contenu} />
          {pdfHref && (
            <a href={pdfHref} target="_blank" rel="noopener" className="btn btn--verre btn--mini mono">
              PDF ↗
            </a>
          )}
        </div>
      </div>

      <div className="feuille p-6 sm:p-10">
        {vue === "lecture" ? (
          <CopieViewer contenu={contenu} />
        ) : (
          <pre className="overflow-x-auto rounded-xl border border-plume/15 bg-plume/5 p-5 text-[0.85rem] leading-relaxed whitespace-pre-wrap text-plume">
            {contenu}
          </pre>
        )}
        {pied}
      </div>
    </div>
  );
}
