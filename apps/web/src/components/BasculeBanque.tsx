"use client";

import { useRouter, useSearchParams } from "next/navigation";

// Une banque = un couple (concours, filière). L'accueil est X-first ; HEC à un clic.
const BANQUES = [
  { concours: "X-ENS", filiere: "MP", label: "X-ENS · MP" },
  { concours: "HEC", filiere: "ECG", label: "HEC · ECG" },
];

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
    <div role="tablist" aria-label="Banque" className="inline-flex rounded-md border border-rule bg-panel p-0.5">
      {BANQUES.map((b) => {
        const actif = concoursActif === b.concours;
        return (
          <button
            key={b.concours}
            role="tab"
            aria-selected={actif}
            onClick={() => choisir(b.concours, b.filiere)}
            className={`mono rounded-[5px] px-4 py-1.5 text-[0.8rem] transition ${
              actif ? "bg-encre text-white" : "text-ink-2 hover:text-ink"
            }`}
          >
            {b.label}
          </button>
        );
      })}
    </div>
  );
}
