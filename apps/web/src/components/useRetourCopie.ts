"use client";

import { useEffect, useRef, useState } from "react";

export type EtatCopie = "repos" | "copie" | "erreur";

/**
 * Copie un texte dans le presse-papiers et garde le retour deux secondes :
 * vert si copié, rouge si le navigateur refuse. `classe` porte cette couleur.
 */
export function useRetourCopie() {
  const [etat, setEtat] = useState<EtatCopie>("repos");
  const minuterie = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(
    () => () => {
      if (minuterie.current) clearTimeout(minuterie.current);
    },
    [],
  );

  async function copier(texte: string) {
    let suivant: EtatCopie = "copie";
    try {
      await navigator.clipboard.writeText(texte);
    } catch {
      suivant = "erreur";
    }
    setEtat(suivant);
    if (minuterie.current) clearTimeout(minuterie.current);
    minuterie.current = setTimeout(() => setEtat("repos"), 2000);
  }

  const classe = etat === "copie" ? "bouton bouton--valide" : etat === "erreur" ? "bouton bouton--erreur" : "bouton";
  return { etat, copier, classe };
}
