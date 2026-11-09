"use client";

import { useEffect, useRef, useState } from "react";

/**
 * Copie un texte (la source Markdown/LaTeX d'un document) dans le presse-papiers,
 * avec retour visuel : vert si copié, rouge si refus du navigateur. Pensé pour
 * « coller dans un chatbot tiers » : un clic, tout le document, aucune sélection.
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
  const [etat, setEtat] = useState<"repos" | "copie" | "erreur">("repos");
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(() => () => {
    if (timer.current) clearTimeout(timer.current);
  }, []);

  async function copier() {
    try {
      await navigator.clipboard.writeText(texte);
      setEtat("copie");
    } catch {
      setEtat("erreur");
    }
    if (timer.current) clearTimeout(timer.current);
    timer.current = setTimeout(() => setEtat("repos"), 2000);
  }

  const variante =
    etat === "copie" ? " bouton--valide" : etat === "erreur" ? " bouton--erreur" : "";

  return (
    <button
      type="button"
      onClick={copier}
      className={`bouton${variante}`}
      aria-live="polite"
    >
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
