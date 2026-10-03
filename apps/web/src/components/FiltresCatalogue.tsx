"use client";

import { useEffect, useId, useRef, useState } from "react";
import { useRouter } from "next/navigation";

import {
  casesDuPanneau,
  estCatalogueEntier,
  hrefFiltres,
  retirerTag,
  tagsActifs,
  toutSupprimer,
  validerPanneau,
  type CleFiltre,
  type EtatFiltres,
  type OptionsFiltres,
  type TagFiltre,
} from "@/lib/filtres";

type Props = {
  options: OptionsFiltres;
  etat: EtatFiltres;
};

const ZONES: { cle: CleFiltre; label: string }[] = [
  { cle: "concours", label: "Concours" },
  { cle: "filiere", label: "Filière" },
  { cle: "matiere", label: "Matière" },
  { cle: "annee", label: "Année" },
];

const champ =
  "border border-neutral-300 bg-white px-2 py-1 text-sm text-neutral-900";

function libelleRetrait(tag: TagFiltre): string {
  if (tag.cle === "q") return `Retirer la recherche ${tag.valeur}`;
  if (tag.cle === "corrige") return "Retirer le filtre avec corrigé";
  return `Retirer ${tag.libelle}`;
}

/**
 * Filtres du catalogue. Une zone ouvre les valeurs publiées ; la validation
 * pose des tags. La croix d'un tag retire ce filtre tout de suite.
 */
export function FiltresCatalogue({ options, etat }: Props) {
  const router = useRouter();
  const titrePanneau = useId();
  const zone = useRef<HTMLDivElement>(null);
  const [recherche, setRecherche] = useState(etat.q);
  // Recolle le champ à l'URL quand `q` change (retour arrière, croix, tout supprimer).
  const [qVu, setQVu] = useState(etat.q);
  if (etat.q !== qVu) {
    setQVu(etat.q);
    setRecherche(etat.q);
  }
  const debounce = useRef<ReturnType<typeof setTimeout> | null>(null);
  // État d'URL connu, mis à jour tout de suite dans `aller` pour qu'un second
  // changement (debounce de la recherche) ne perde pas le premier.
  const etatRef = useRef(etat);
  useEffect(() => {
    etatRef.current = etat;
  }, [etat]);

  const [panneau, setPanneau] = useState<CleFiltre | null>(null);
  const [liste, setListe] = useState<string[]>([]);
  const [cochees, setCochees] = useState<string[]>([]);

  useEffect(
    () => () => {
      if (debounce.current) clearTimeout(debounce.current);
    },
    [],
  );

  useEffect(() => {
    if (!panneau) return;
    function surCle(event: KeyboardEvent) {
      if (event.key === "Escape") setPanneau(null);
    }
    function surPointer(event: MouseEvent) {
      if (!zone.current?.contains(event.target as Node)) setPanneau(null);
    }
    document.addEventListener("keydown", surCle);
    document.addEventListener("mousedown", surPointer);
    return () => {
      document.removeEventListener("keydown", surCle);
      document.removeEventListener("mousedown", surPointer);
    };
  }, [panneau]);

  function aller(suivant: EtatFiltres, fermerPanneau = true) {
    etatRef.current = suivant;
    if (fermerPanneau) setPanneau(null);
    router.push(hrefFiltres(suivant));
  }

  function publieesDe(cle: CleFiltre): string[] {
    if (cle === "concours") return options.concours;
    if (cle === "filiere") return options.filieres;
    if (cle === "matiere") return options.matieres;
    return options.annees.map(String);
  }

  function ouvrir(cle: CleFiltre) {
    if (panneau === cle) {
      setPanneau(null);
      return;
    }
    const publiees = publieesDe(cle);
    const deja = new Set(publiees);
    const courant = cle === "annee" ? etatRef.current.annees : etatRef.current[cle];
    setListe([...courant.filter((valeur) => !deja.has(valeur)), ...publiees]);
    setCochees(casesDuPanneau(etatRef.current, cle, options.annees));
    setPanneau(cle);
  }

  function basculer(valeur: string, coche: boolean) {
    setCochees((courantes) => {
      if (coche) return courantes.includes(valeur) ? courantes : [...courantes, valeur];
      return courantes.filter((item) => item !== valeur);
    });
  }

  function majRecherche(valeur: string) {
    setRecherche(valeur);
    if (debounce.current) clearTimeout(debounce.current);
    debounce.current = setTimeout(() => {
      aller({ ...etatRef.current, q: valeur.trim() }, false);
    }, 300);
  }

  function retirer(tag: TagFiltre) {
    if (debounce.current) clearTimeout(debounce.current);
    if (tag.cle === "q") setRecherche("");
    aller(retirerTag(etatRef.current, tag));
  }

  function supprimerTout() {
    if (debounce.current) clearTimeout(debounce.current);
    setRecherche("");
    aller(toutSupprimer(options.annees));
  }

  function valider() {
    if (!panneau) return;
    aller(validerPanneau(etatRef.current, panneau, cochees, options.annees));
  }

  const tags = tagsActifs(etat, options.annees);
  const montrerCorrige = options.avecCorrige || etat.corrige;
  const montrerTout = !estCatalogueEntier(etat, options.annees);
  const zoneOuverte = ZONES.find((zoneFiltre) => zoneFiltre.cle === panneau);

  return (
    <div className="mt-8" ref={zone}>
      <form
        className="flex flex-wrap items-center gap-2"
        role="search"
        aria-label="Filtrer le catalogue"
        action="/"
        method="get"
        onSubmit={(event) => {
          event.preventDefault();
          if (debounce.current) clearTimeout(debounce.current);
          aller({ ...etatRef.current, q: recherche.trim() });
        }}
      >
        <input
          type="search"
          name="q"
          placeholder="Rechercher (matière, concours, année)…"
          className={`${champ} w-full sm:w-64`}
          value={recherche}
          onChange={(event) => majRecherche(event.target.value)}
          aria-label="Recherche"
        />
        {etat.concours.map((valeur) => (
          <input key={`concours-${valeur}`} type="hidden" name="concours" value={valeur} />
        ))}
        {etat.filiere.map((valeur) => (
          <input key={`filiere-${valeur}`} type="hidden" name="filiere" value={valeur} />
        ))}
        {etat.matiere.map((valeur) => (
          <input key={`matiere-${valeur}`} type="hidden" name="matiere" value={valeur} />
        ))}
        {etat.annees.map((valeur) => (
          <input key={`annee-${valeur}`} type="hidden" name="annee" value={valeur} />
        ))}
        {ZONES.map(({ cle, label }) => {
          const publiees = publieesDe(cle);
          const courant = cle === "annee" ? etat.annees : etat[cle];
          if (publiees.length === 0 && courant.length === 0) return null;
          return (
            <button
              key={cle}
              type="button"
              className={`${champ} cursor-pointer ${panneau === cle ? "border-neutral-900" : ""}`}
              aria-expanded={panneau === cle}
              aria-haspopup="dialog"
              aria-controls={panneau === cle ? titrePanneau : undefined}
              onClick={() => ouvrir(cle)}
            >
              {label}
            </button>
          );
        })}
        {montrerCorrige && (
          <label className="flex items-center gap-1.5 text-sm text-neutral-600">
            <input
              type="checkbox"
              name="corrige"
              value="1"
              checked={etat.corrige}
              onChange={(event) => aller({ ...etatRef.current, corrige: event.target.checked })}
            />
            Avec corrigé
          </label>
        )}
        {montrerTout && (
          <button
            type="button"
            onClick={supprimerTout}
            className="text-sm text-neutral-500 underline hover:text-neutral-900"
          >
            Tout supprimer
          </button>
        )}
      </form>

      {zoneOuverte && (
        <div
          id={titrePanneau}
          role="dialog"
          aria-modal="false"
          aria-label={zoneOuverte.label}
          className="mt-2 border border-neutral-300 bg-white p-3"
        >
          <div className="flex flex-wrap gap-3 text-sm">
            <button type="button" className="underline" onClick={() => setCochees(liste)}>
              Tout sélectionner
            </button>
            <button type="button" className="underline" onClick={() => setCochees([])}>
              Tout désélectionner
            </button>
          </div>
          {liste.length === 0 ? (
            <p className="mt-3 text-sm text-neutral-500">Aucune valeur publiée.</p>
          ) : (
            <ul className="mt-3 grid max-h-64 grid-cols-1 gap-1 overflow-y-auto sm:grid-cols-2">
              {liste.map((valeur) => (
                <li key={valeur}>
                  <label className="flex items-center gap-2 text-sm">
                    <input
                      type="checkbox"
                      checked={cochees.includes(valeur)}
                      onChange={(event) => basculer(valeur, event.target.checked)}
                    />
                    {valeur}
                  </label>
                </li>
              ))}
            </ul>
          )}
          <button type="button" className="btn mt-3" onClick={valider}>
            Valider
          </button>
        </div>
      )}

      {tags.length > 0 && (
        <ul className="mt-3 flex flex-wrap gap-2" aria-label="Filtres actifs">
          {tags.map((tag) => (
            <li
              key={`${tag.cle}:${tag.valeur}`}
              className="flex items-center gap-1 border border-neutral-300 bg-white px-2 py-0.5 text-sm"
            >
              <span className="max-w-xs truncate">{tag.libelle}</span>
              <button
                type="button"
                className="px-0.5 text-base leading-none text-neutral-500 hover:text-neutral-900"
                aria-label={libelleRetrait(tag)}
                onClick={() => retirer(tag)}
              >
                ×
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
