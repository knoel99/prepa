"use client";

import { useEffect, useRef, useState } from "react";

/**
 * Copie un texte (la source Markdown/LaTeX d'un document) dans le presse-papiers,
 * avec retour visuel : menthe si copié, corail si refus du navigateur. Pensé pour
 * « coller dans un chatbot tiers » : un clic, tout le document, aucune sélection.
 */
export function CopierBouton({ texte, label = "Copier le Markdown" }: { texte: string; label?: string }) {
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
    etat === "copie" ? "btn--valide" : etat === "erreur" ? "btn--erreur" : "";

  return (
    <button
      type="button"
      onClick={copier}
      className={`btn btn--verre btn--mini mono ${variante}`}
      aria-live="polite"
    >
      {etat === "copie" ? "Copié ✓" : etat === "erreur" ? "Échec de la copie" : `${label} ⧉`}
    </button>
  );
}
