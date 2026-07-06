"use client";

import { useRouter, useSearchParams } from "next/navigation";

const CONCOURS = ["X-ENS", "X", "ENS"];
const FILIERES = ["MP", "PC", "PT"];
const MATIERES = ["Maths A", "Maths B", "Physique", "Informatique A"];

const selectClass =
  "mono rounded-md border border-rule bg-white px-3 py-2 text-[0.8rem] text-ink focus:border-ink focus:outline-none";

export function FiltresCatalogue() {
  const router = useRouter();
  const sp = useSearchParams();
  const actifs = ["concours", "filiere", "matiere", "annee"].some((k) => sp.get(k));

  function maj(cle: string, valeur: string) {
    const p = new URLSearchParams(sp.toString());
    if (valeur) p.set(cle, valeur);
    else p.delete(cle);
    router.push(`/epreuves?${p.toString()}`);
  }

  return (
    <div className="flex flex-wrap items-center gap-3">
      <span className="eyebrow mr-1">Filtrer</span>
      <select
        className={selectClass}
        value={sp.get("concours") ?? ""}
        onChange={(e) => maj("concours", e.target.value)}
        aria-label="Concours"
      >
        <option value="">Tous concours</option>
        {CONCOURS.map((c) => (
          <option key={c} value={c}>
            {c}
          </option>
        ))}
      </select>
      <select
        className={selectClass}
        value={sp.get("filiere") ?? ""}
        onChange={(e) => maj("filiere", e.target.value)}
        aria-label="Filière"
      >
        <option value="">Toutes filières</option>
        {FILIERES.map((f) => (
          <option key={f} value={f}>
            {f}
          </option>
        ))}
      </select>
      <select
        className={selectClass}
        value={sp.get("matiere") ?? ""}
        onChange={(e) => maj("matiere", e.target.value)}
        aria-label="Matière"
      >
        <option value="">Toutes matières</option>
        {MATIERES.map((m) => (
          <option key={m} value={m}>
            {m}
          </option>
        ))}
      </select>
      <input
        type="number"
        inputMode="numeric"
        placeholder="Année"
        className={`${selectClass} w-24`}
        value={sp.get("annee") ?? ""}
        onChange={(e) => maj("annee", e.target.value)}
        aria-label="Année"
      />
      {actifs && (
        <button
          type="button"
          onClick={() => router.push("/epreuves")}
          className="mono text-[0.75rem] text-marge hover:underline"
        >
          Réinitialiser ✕
        </button>
      )}
    </div>
  );
}
