"use client";

import type { KeyboardEvent, ReactNode } from "react";

/**
 * Liste d'onglets-liens : flèches gauche/droite, Début et Fin déplacent
 * le focus d'un onglet à l'autre ; Entrée suit le lien.
 */
export function OngletsClavier({ children }: { children: ReactNode }) {
  function surTouche(event: KeyboardEvent<HTMLDivElement>) {
    const onglets = Array.from(event.currentTarget.querySelectorAll<HTMLElement>('[role="tab"]'));
    const courant = onglets.indexOf(document.activeElement as HTMLElement);
    if (courant < 0) return;
    let cible = courant;
    if (event.key === "ArrowRight") cible = (courant + 1) % onglets.length;
    else if (event.key === "ArrowLeft") cible = (courant - 1 + onglets.length) % onglets.length;
    else if (event.key === "Home") cible = 0;
    else if (event.key === "End") cible = onglets.length - 1;
    else return;
    event.preventDefault();
    onglets[cible]?.focus();
  }

  return (
    <div role="tablist" aria-label="Documents" className="selecteur" onKeyDown={surTouche}>
      {children}
    </div>
  );
}
