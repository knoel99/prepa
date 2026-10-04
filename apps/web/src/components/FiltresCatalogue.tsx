"use client";

import { useEffect, useId, useRef, useState } from "react";
import { useRouter } from "next/navigation";

import { libelleBanque } from "@/lib/banques";
import { libelleFiliere } from "@/lib/filieres";
import {
  casesDuPanneau,
  estVueDefaut,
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
  /** Nombre d'épreuves de la vue courante, affiché à droite des pastilles. */
  nombre: number;
};

function libelleZone(cle: CleFiltre, valeur: string): string {
  if (cle === "concours") return libelleBanque(valeur);
  if (cle === "filiere") return libelleFiliere(valeur);
  return valeur;
}

/** Les panneaux concours et filière parlent en libellés, pas en segments stockés. */
function valeursAffichees(cle: CleFiltre, valeurs: readonly string[]): string[] {
  if (cle !== "concours" && cle !== "filiere") return [...valeurs];
  const vus = new Set<string>();
  const sortie: string[] = [];
  for (const valeur of valeurs) {
    const libelle = libelleZone(cle, valeur);
    if (vus.has(libelle)) continue;
    vus.add(libelle);
    sortie.push(libelle);
  }
  return sortie;
}

const ZONES: { cle: CleFiltre; label: string }[] = [
  { cle: "concours", label: "Concours" },
  { cle: "filiere", label: "Filière" },
  { cle: "matiere", label: "Matière" },
  { cle: "annee", label: "Année" },
];

function libelleRetrait(tag: TagFiltre): string {
  if (tag.cle === "q") return `Retirer la recherche ${tag.valeur}`;
  if (tag.cle === "corrige") return "Retirer le filtre copie commentée";
  return `Retirer ${tag.libelle}`;
}

function Chevron({ ouvert }: { ouvert: boolean }) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width="12"
      height="12"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      className={ouvert ? "rotate-180" : undefined}
    >
      <path d="m6 9 6 6 6-6" />
    </svg>
  );
}

/**
 * Filtres du catalogue. Une zone ouvre les valeurs publiées ; la validation
 * pose des tags. La croix d'un tag retire ce filtre tout de suite.
 */
export function FiltresCatalogue({ options, etat, nombre }: Props) {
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
    const courantAffiche = valeursAffichees(cle, courant);
    setListe([...courantAffiche.filter((valeur) => !deja.has(valeur)), ...publiees]);
    setCochees(valeursAffichees(cle, casesDuPanneau(etatRef.current, cle, options.annees)));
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
    aller(toutSupprimer());
  }

  function valider() {
    if (!panneau) return;
    aller(validerPanneau(etatRef.current, panneau, cochees, options.annees));
  }

  const tags = tagsActifs(etat, options.annees);
  const montrerCorrige = options.avecCorrige || etat.corrige;
  const montrerTout = !estVueDefaut(etat);
  const zoneOuverte = ZONES.find((zoneFiltre) => zoneFiltre.cle === panneau);

  const compte =
    nombre.toLocaleString("fr-FR") + " épreuve" + (nombre === 1 ? "" : "s");

  return (
    <div ref={zone}>
      <form
        className="flex flex-col gap-2"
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
        <label className="relative block w-full max-w-72">
          <svg
            xmlns="http://www.w3.org/2000/svg"
            width="13"
            height="13"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="1.8"
            strokeLinecap="round"
            strokeLinejoin="round"
            aria-hidden="true"
            className="pointer-events-none absolute top-1/2 left-2.5 -translate-y-1/2 text-[#a3a3a3]"
          >
            <circle cx="11" cy="11" r="8" />
            <path d="m21 21-4.3-4.3" />
          </svg>
          <input
            type="search"
            name="q"
            placeholder="Rechercher (matière, concours, année)…"
            className="h-[30px] w-full rounded-md border border-[#e0e0e0] bg-white pr-2.5 pl-8 text-[13px] text-[#0a0a0a] outline-none placeholder:text-[#a3a3a3] focus:border-[#168a49]"
            value={recherche}
            onChange={(event) => majRecherche(event.target.value)}
            aria-label="Recherche"
          />
        </label>
        <div className="flex flex-wrap items-center gap-1.5">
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
            const ouvert = panneau === cle;
            return (
              <button
                key={cle}
                type="button"
                className={`inline-flex min-h-[30px] cursor-pointer items-center gap-1.5 rounded-md border bg-white px-2.5 text-[12.5px] font-semibold hover:text-[#0a0a0a] ${
                  ouvert ? "border-[#0a0a0a] text-[#0a0a0a]" : "border-[#e0e0e0] text-[#525252]"
                }`}
                aria-expanded={ouvert}
                aria-haspopup="dialog"
                aria-controls={ouvert ? titrePanneau : undefined}
                onClick={() => ouvrir(cle)}
              >
                {label}
                <Chevron ouvert={ouvert} />
              </button>
            );
          })}
          {montrerCorrige && (
            <label className="flex items-center gap-1.5 text-[12.5px] text-[#525252]">
              <input
                type="checkbox"
                name="corrige"
                value="1"
                checked={etat.corrige}
                onChange={(event) => aller({ ...etatRef.current, corrige: event.target.checked })}
              />
              Avec copie commentée
            </label>
          )}
          {montrerTout && (
            <button
              type="button"
              onClick={supprimerTout}
              className="text-[12.5px] text-[#737373] underline hover:text-[#0a0a0a]"
            >
              Tout supprimer
            </button>
          )}
          <span className="ml-auto font-mono text-[11px] whitespace-nowrap text-[#8a8a8a] tabular-nums">
            {compte}
          </span>
        </div>
      </form>

      {zoneOuverte && (
        <div
          id={titrePanneau}
          role="dialog"
          aria-modal="false"
          aria-label={zoneOuverte.label}
          className="mt-2 rounded-md border border-[#e0e0e0] bg-white p-3"
        >
          <div className="flex flex-wrap gap-3 text-[13px]">
            <button type="button" className="underline" onClick={() => setCochees(liste)}>
              Tout sélectionner
            </button>
            <button type="button" className="underline" onClick={() => setCochees([])}>
              Tout désélectionner
            </button>
          </div>
          {liste.length === 0 ? (
            <p className="mt-3 text-[13px] text-[#737373]">Aucune valeur publiée.</p>
          ) : (
            <ul className="mt-3 grid max-h-64 grid-cols-1 gap-1 overflow-y-auto sm:grid-cols-2">
              {liste.map((valeur) => (
                <li key={valeur}>
                  <label className="flex items-center gap-2 text-[13px]">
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
          <button type="button" className="capsule mt-3" onClick={valider}>
            Valider
          </button>
        </div>
      )}

      {tags.length > 0 && (
        <ul className="mt-2 flex flex-wrap gap-1.5" aria-label="Filtres actifs">
          {tags.map((tag) => (
            <li
              key={`${tag.cle}:${tag.valeur}`}
              className="flex items-center gap-1 rounded-md border border-[#e0e0e0] bg-white px-2 py-0.5 text-[12.5px]"
            >
              <span className="max-w-xs truncate">{tag.libelle}</span>
              <button
                type="button"
                className="px-0.5 text-base leading-none text-[#737373] hover:text-[#0a0a0a]"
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
