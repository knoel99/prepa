"use client";

import { useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";

import { anneeLaPlusRecente, anneeRetenue, type OptionsFiltres } from "@/lib/filtres";

type Props = {
  options: OptionsFiltres;
  concours: string;
  filiere: string;
  matiere: string;
  annee: string;
  q: string;
  corrige: boolean;
};

const champ =
  "border border-neutral-300 bg-white px-2 py-1 text-sm text-neutral-900";

function avecCourante(options: string[], courante: string): string[] {
  if (courante && !options.includes(courante)) return [courante, ...options];
  return options;
}

/**
 * Filtres du catalogue. Les options viennent des épreuves publiées ;
 * chaque changement met à jour la query string lue par la page d'accueil.
 */
export function FiltresCatalogue({
  options,
  concours,
  filiere,
  matiere,
  annee,
  q,
  corrige,
}: Props) {
  const router = useRouter();
  const anneeVisible = anneeRetenue(annee, options.annees);
  const [recherche, setRecherche] = useState(q);
  // Recolle le champ à l'URL quand `q` change (retour arrière, réinitialisation).
  const [qVu, setQVu] = useState(q);
  if (q !== qVu) {
    setQVu(q);
    setRecherche(q);
  }
  const debounce = useRef<ReturnType<typeof setTimeout> | null>(null);
  // État d'URL connu, mis à jour tout de suite dans `naviguer` pour qu'un
  // second changement (debounce de la recherche) ne perde pas le premier.
  const courant = useRef({ concours, filiere, matiere, annee: anneeVisible, q, corrige });

  useEffect(() => {
    courant.current = { concours, filiere, matiere, annee: anneeVisible, q, corrige };
  }, [concours, filiere, matiere, anneeVisible, q, corrige]);

  useEffect(
    () => () => {
      if (debounce.current) clearTimeout(debounce.current);
    },
    [],
  );

  function naviguer(cle: string, valeur: string) {
    const etat = { ...courant.current };
    if (cle === "concours") etat.concours = valeur;
    else if (cle === "filiere") etat.filiere = valeur;
    else if (cle === "matiere") etat.matiere = valeur;
    else if (cle === "annee") etat.annee = valeur;
    else if (cle === "q") etat.q = valeur;
    else if (cle === "corrige") etat.corrige = valeur === "1";
    courant.current = etat;

    const p = new URLSearchParams();
    if (etat.concours) p.set("concours", etat.concours);
    if (etat.filiere) p.set("filiere", etat.filiere);
    if (etat.matiere) p.set("matiere", etat.matiere);
    if (etat.annee) p.set("annee", etat.annee);
    if (etat.q) p.set("q", etat.q);
    if (etat.corrige) p.set("corrige", "1");
    const s = p.toString();
    router.push(s ? `/?${s}` : "/");
  }

  function majRecherche(valeur: string) {
    setRecherche(valeur);
    if (debounce.current) clearTimeout(debounce.current);
    debounce.current = setTimeout(() => naviguer("q", valeur.trim()), 300);
  }

  const concoursOpts = avecCourante(options.concours, concours);
  const filiereOpts = avecCourante(options.filieres, filiere);
  const matiereOpts = avecCourante(options.matieres, matiere);
  const anneeOpts = avecCourante(options.annees.map(String), anneeVisible);
  const anneeParDefaut = anneeLaPlusRecente(options.annees);
  // L'année la plus récente est l'état de repos : elle ne compte pas comme un filtre posé.
  const actifs = Boolean(
    concours ||
      filiere ||
      matiere ||
      q ||
      corrige ||
      (anneeVisible !== "" && anneeVisible !== anneeParDefaut),
  );
  const montrerCorrige = options.avecCorrige || corrige;

  return (
    <form
      className="mt-8 flex flex-wrap items-center gap-2"
      role="search"
      aria-label="Filtrer le catalogue"
      action="/"
      method="get"
      onSubmit={(e) => {
        e.preventDefault();
        if (debounce.current) clearTimeout(debounce.current);
        naviguer("q", recherche.trim());
      }}
    >
      <input
        type="search"
        name="q"
        placeholder="Rechercher (matière, concours, année)…"
        className={`${champ} w-full sm:w-64`}
        value={recherche}
        onChange={(e) => majRecherche(e.target.value)}
        aria-label="Recherche"
      />
      <span className="text-sm text-neutral-500">Filtrer</span>
      {concoursOpts.length > 0 && (
        <select
          name="concours"
          className={champ}
          value={concours}
          onChange={(e) => naviguer("concours", e.target.value)}
          aria-label="Concours"
        >
          <option value="">Tous les concours</option>
          {concoursOpts.map((c) => (
            <option key={c} value={c}>
              {c}
            </option>
          ))}
        </select>
      )}
      {filiereOpts.length > 0 && (
        <select
          name="filiere"
          className={champ}
          value={filiere}
          onChange={(e) => naviguer("filiere", e.target.value)}
          aria-label="Filière"
        >
          <option value="">Toutes les filières</option>
          {filiereOpts.map((f) => (
            <option key={f} value={f}>
              {f}
            </option>
          ))}
        </select>
      )}
      {matiereOpts.length > 0 && (
        <select
          name="matiere"
          className={champ}
          value={matiere}
          onChange={(e) => naviguer("matiere", e.target.value)}
          aria-label="Matière"
        >
          <option value="">Toutes les matières</option>
          {matiereOpts.map((m) => (
            <option key={m} value={m}>
              {m}
            </option>
          ))}
        </select>
      )}
      {anneeOpts.length > 0 && (
        <select
          name="annee"
          className={champ}
          value={anneeVisible}
          onChange={(e) => naviguer("annee", e.target.value)}
          aria-label="Année"
        >
          {anneeOpts.map((a) => (
            <option key={a} value={a}>
              {a}
            </option>
          ))}
        </select>
      )}
      {montrerCorrige && (
        <label className="flex items-center gap-1.5 text-sm text-neutral-600">
          <input
            type="checkbox"
            name="corrige"
            value="1"
            checked={corrige}
            onChange={(e) => naviguer("corrige", e.target.checked ? "1" : "")}
          />
          Avec corrigé
        </label>
      )}
      {actifs && (
        <button
          type="button"
          onClick={() => {
            if (debounce.current) clearTimeout(debounce.current);
            setRecherche("");
            courant.current = {
              concours: "",
              filiere: "",
              matiere: "",
              annee: anneeParDefaut,
              q: "",
              corrige: false,
            };
            // Sans année dans l'adresse, l'accueil se replace sur la plus récente.
            router.push("/");
          }}
          className="text-sm text-neutral-500 underline hover:text-neutral-900"
        >
          Réinitialiser
        </button>
      )}
    </form>
  );
}
