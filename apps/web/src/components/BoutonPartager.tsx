"use client";

import { useRetourCopie } from "./useRetourCopie";

const MOBILE = "(max-width: 899.98px)";

/** Téléphone avec feuille de partage : partage natif. Ailleurs, ou sans l'API : le lien est copié. */
export function BoutonPartager({ chemin, titre }: { chemin: string; titre: string }) {
  const { etat, copier, classe } = useRetourCopie();

  async function partager() {
    const url = new URL(chemin, window.location.origin).href;
    if (window.matchMedia(MOBILE).matches && typeof navigator.share === "function") {
      try {
        await navigator.share({ title: titre, url });
        return;
      } catch (error) {
        if (error instanceof DOMException && error.name === "AbortError") return;
      }
    }
    await copier(url);
  }

  const libelle = etat === "copie" ? "Lien copié" : etat === "erreur" ? "Échec de la copie" : "Partager";
  return (
    <button type="button" className={classe} onClick={partager} aria-live="polite">
      {libelle}
    </button>
  );
}
