"use client";

import { useRouter, useSearchParams } from "next/navigation";

// Une banque = un couple (concours, filière). L'accueil est X-first ; HEC à un clic.
const BANQUES = [
  { concours: "X-ENS", filiere: "MP", label: "X-ENS · MP" },
  { concours: "HEC", filiere: "ECG", label: "HEC · ECG" },
];

/** Contrôle segmenté de verre : le sélecteur de banque. */
export function BasculeBanque() {
  const router = useRouter();
  const sp = useSearchParams();
  const concoursActif = sp.get("concours") ?? "X-ENS";

  function choisir(concours: string, filiere: string) {
    const p = new URLSearchParams(sp.toString());
    p.set("concours", concours);
    p.set("filiere", filiere);
    p.delete("matiere"); // les matières diffèrent d'une banque à l'autre
    p.delete("page");
    router.push(`/?${p.toString()}`);
  }

  return (
    <div role="tablist" aria-label="Banque" className="segments">
      {BANQUES.map((b) => (
        <button
          key={b.concours}
          role="tab"
          aria-selected={concoursActif === b.concours}
          onClick={() => choisir(b.concours, b.filiere)}
          className="segments__btn mono !text-[0.78rem]"
        >
          {b.label}
        </button>
      ))}
    </div>
  );
}
