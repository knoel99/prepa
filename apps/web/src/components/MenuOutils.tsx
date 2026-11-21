"use client";

import { useEffect, useRef, type ReactNode } from "react";

export function MenuOutils({
  children,
  libelle = "Outils",
}: {
  children: ReactNode;
  libelle?: string;
}) {
  const ref = useRef<HTMLDetailsElement>(null);

  useEffect(() => {
    const details = ref.current;
    if (!details) return;
    function fermerSiDehors(event: PointerEvent) {
      if (!details?.open) return;
      if (event.target instanceof Node && details.contains(event.target)) return;
      details.open = false;
    }

    function surTouche(event: KeyboardEvent) {
      if (event.key !== "Escape" || !details?.open) return;
      details.open = false;
      details.querySelector("summary")?.focus();
    }

    document.addEventListener("pointerdown", fermerSiDehors);
    document.addEventListener("keydown", surTouche);
    return () => {
      document.removeEventListener("pointerdown", fermerSiDehors);
      document.removeEventListener("keydown", surTouche);
    };
  }, []);

  return (
    <details ref={ref} className="menu-outils">
      <summary className="menu-outils__bouton">
        {libelle} <span aria-hidden="true">▾</span>
      </summary>
      <div className="menu-outils__panneau">{children}</div>
    </details>
  );
}
