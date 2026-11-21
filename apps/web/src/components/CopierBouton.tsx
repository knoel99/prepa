"use client";

import { useRetourCopie } from "./useRetourCopie";

/**
 * Copie un texte (la source Markdown/LaTeX d'un document) dans le presse-papiers.
 * Pensé pour « coller dans un chatbot tiers » : un clic, tout le document, aucune sélection.
 */
export function CopierBouton({
  texte,
  label = "Copier",
  cible = "la source Markdown",
}: {
  texte: string;
  label?: string;
  /** Ce qui est copié, lu par les lecteurs d'écran après le libellé. */
  cible?: string;
}) {
  const { etat, copier, classe } = useRetourCopie();
  return (
    <button type="button" onClick={() => copier(texte)} className={classe} aria-live="polite">
      {etat === "copie" ? (
        "Copié ✓"
      ) : etat === "erreur" ? (
        "Échec de la copie"
      ) : (
        <>
          {label}
          <span className="sr-only"> {cible}</span>
        </>
      )}
    </button>
  );
}
