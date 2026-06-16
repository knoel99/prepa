"use client";

import { useRouter, useSearchParams } from "next/navigation";

const CONCOURS = ["", "X-ENS", "X", "ENS"];
const FILIERES = ["", "MP", "PC", "PT"];
const MATIERES = ["", "Maths A", "Maths B", "Physique", "Informatique A"];

export function FiltresCatalogue() {
  const router = useRouter();
  const sp = useSearchParams();

  function maj(cle: string, valeur: string) {
    const p = new URLSearchParams(sp.toString());
    if (valeur) p.set(cle, valeur);
    else p.delete(cle);
    router.push(`/epreuves?${p.toString()}`);
  }

  return (
    <div className="flex flex-wrap gap-3">
      <select
        className="rounded-md border border-stone-200 bg-white px-3 py-2 text-sm"
        value={sp.get("concours") ?? ""}
        onChange={(e) => maj("concours", e.target.value)}
        aria-label="Concours"
      >
        <option value="">Tous concours</option>
        {CONCOURS.filter(Boolean).map((c) => (
          <option key={c} value={c}>{c}</option>
        ))}
      </select>
      <select
        className="rounded-md border border-stone-200 bg-white px-3 py-2 text-sm"
        value={sp.get("filiere") ?? ""}
        onChange={(e) => maj("filiere", e.target.value)}
        aria-label="Filière"
      >
        <option value="">Toutes filières</option>
        {FILIERES.filter(Boolean).map((f) => (
          <option key={f} value={f}>{f}</option>
        ))}
      </select>
      <select
        className="rounded-md border border-stone-200 bg-white px-3 py-2 text-sm"
        value={sp.get("matiere") ?? ""}
        onChange={(e) => maj("matiere", e.target.value)}
        aria-label="Matière"
      >
        <option value="">Toutes matières</option>
        {MATIERES.filter(Boolean).map((m) => (
          <option key={m} value={m}>{m}</option>
        ))}
      </select>
      <input
        type="number"
        placeholder="Année"
        className="w-24 rounded-md border border-stone-200 bg-white px-3 py-2 text-sm"
        value={sp.get("annee") ?? ""}
        onChange={(e) => maj("annee", e.target.value)}
        aria-label="Année"
      />
    </div>
  );
}