"use client";

import { useEffect, useRef, useState } from "react";

/**
 * Copie un texte (la source Markdown/LaTeX d'un document) dans le presse-papiers,
 * avec retour visuel. Pensé pour « coller dans un chatbot tiers » : un clic, tout
 * le document, aucune sélection manuelle.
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

  return (
    <button
      type="button"
      onClick={copier}
      className="mono inline-flex items-center gap-1.5 rounded-md border border-rule px-3 py-1.5 text-[0.75rem] text-ink-2 transition hover:border-ink hover:text-ink"
      aria-live="polite"
    >
      {etat === "copie" ? "Copié ✓" : etat === "erreur" ? "Échec de la copie" : `${label} ⧉`}
    </button>
  );
}
