"use client";

import { useEffect } from "react";

/**
 * Le reflet — élément signature de la charte « Sous verre ».
 * Un unique écouteur délégué pose --lx/--ly sur le panneau .verre survolé ;
 * le CSS (.verre::after) y dessine l'éclat spéculaire qui suit le pointeur.
 * Coût : un rAF par frame de mouvement, uniquement sur pointeur fin —
 * rien sur écran tactile (le CSS masque aussi l'éclat sous hover:none).
 */
export function Reflet() {
  useEffect(() => {
    if (!window.matchMedia("(pointer: fine)").matches) return;

    let raf = 0;
    let dernier: PointerEvent | null = null;

    const appliquer = () => {
      raf = 0;
      if (!dernier) return;
      const cible = (dernier.target as Element | null)?.closest?.(".verre");
      if (!(cible instanceof HTMLElement)) return;
      const r = cible.getBoundingClientRect();
      cible.style.setProperty("--lx", `${dernier.clientX - r.left}px`);
      cible.style.setProperty("--ly", `${dernier.clientY - r.top}px`);
    };

    const surMouvement = (e: PointerEvent) => {
      dernier = e;
      if (!raf) raf = requestAnimationFrame(appliquer);
    };

    document.addEventListener("pointermove", surMouvement, { passive: true });
    return () => {
      document.removeEventListener("pointermove", surMouvement);
      if (raf) cancelAnimationFrame(raf);
    };
  }, []);

  return null;
}
