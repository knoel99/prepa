"use client";

import { useEffect, useRef, useState } from "react";

import { modePartage } from "@/lib/partage";

const MOBILE = "(max-width: 899.98px)";

export function BoutonPartager({ chemin, titre }: { chemin: string; titre: string }) {
  const [etat, setEtat] = useState<"repos" | "copie" | "erreur">("repos");
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(
    () => () => {
      if (timer.current) clearTimeout(timer.current);
    },
    [],
  );

  function afficher(suivant: "copie" | "erreur") {
    setEtat(suivant);
    if (timer.current) clearTimeout(timer.current);
    timer.current = setTimeout(() => setEtat("repos"), 2000);
  }

  async function partager() {
    const url = new URL(chemin, window.location.origin).href;
    const mobile = window.matchMedia(MOBILE).matches;
    const natif = typeof navigator.share === "function";
    if (modePartage(mobile, natif) === "natif") {
      try {
        await navigator.share({ title: titre, url });
        return;
      } catch (error) {
        if (error instanceof DOMException && error.name === "AbortError") return;
      }
    }
    try {
      await navigator.clipboard.writeText(url);
      afficher("copie");
    } catch {
      afficher("erreur");
    }
  }

  const variante =
    etat === "copie" ? " bouton--valide" : etat === "erreur" ? " bouton--erreur" : "";
  const libelle =
    etat === "copie" ? "Lien copié" : etat === "erreur" ? "Échec de la copie" : "Partager";

  return (
    <button type="button" className={`bouton${variante}`} onClick={partager} aria-live="polite">
      {libelle}
    </button>
  );
}
