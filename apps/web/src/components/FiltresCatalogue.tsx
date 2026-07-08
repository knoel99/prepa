"use client";

import { useEffect, useRef, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";

const CONCOURS = ["X-ENS", "X", "ENS", "Démo"];
const FILIERES = ["MP", "PC", "PT"];
const MATIERES = ["Maths A", "Maths B", "Physique", "Informatique A"];

const selectClass =
  "mono rounded-md border border-rule bg-white px-3 py-2 text-[0.8rem] text-ink focus:border-ink focus:outline-none";

export function FiltresCatalogue() {
  const router = useRouter();
  const sp = useSearchParams();
  const actifs = ["concours", "filiere", "matiere", "annee", "q"].some((k) => sp.get(k));

  // Recherche libre, débouncée (300 ms) pour ne pas naviguer à chaque frappe.
  const [recherche, setRecherche] = useState(sp.get("q") ?? "");
  const debounce = useRef<ReturnType<typeof setTimeout> | null>(null);
  useEffect(() => () => {
    if (debounce.current) clearTimeout(debounce.current);
  }, []);

  function maj(cle: string, valeur: string) {
    const p = new URLSearchParams(sp.toString());
    if (valeur) p.set(cle, valeur);
    else p.delete(cle);
    p.delete("page"); // tout changement de filtre revient à la première page
    router.push(`/epreuves?${p.toString()}`);
  }

  function majRecherche(valeur: string) {
    setRecherche(valeur);
    if (debounce.current) clearTimeout(debounce.current);
    debounce.current = setTimeout(() => maj("q", valeur.trim()), 300);
  }

  return (
    <div className="flex flex-wrap items-center gap-3">
      <input
        type="search"
        placeholder="Rechercher (matière, concours, année)…"
        className={`${selectClass} w-64 max-w-full`}
        value={recherche}
        onChange={(e) => majRecherche(e.target.value)}
        aria-label="Recherche"
      />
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
          onClick={() => {
            setRecherche("");
            router.push("/epreuves");
          }}
          className="mono text-[0.75rem] text-marge hover:underline"
        >
          Réinitialiser ✕
        </button>
      )}
    </div>
  );
}
