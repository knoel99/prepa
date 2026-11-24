"use client";

import { useEffect, useId, useRef, useState } from "react";

import { libelleBanque, libelleFamille, type Famille } from "@/lib/banques";
import {
  comparerLibellesFiltres,
  correspondFiltreListe,
  effacerFiltres,
  etatFamille,
  FORMATS_CORRIGE,
  LIBELLES_FORMAT_CORRIGE,
  serialiserFiltres,
  tagsActifs,
  validerPanneau,
  type CleFiltre,
  type EtatFiltres,
} from "@/lib/filtres";
import { normaliser, type Facettes, type OptionFacette } from "@/lib/recherche";

export type RubriqueFiltre = CleFiltre | "famille" | "documents";

const RUBRIQUES: readonly RubriqueFiltre[] = ["famille", "concours", "filiere", "discipline", "matiere", "annee", "documents"];
const TITRES: Record<RubriqueFiltre, string> = {
  famille: "Catégorie",
  concours: "Concours ou examen",
  filiere: "Filière ou voie",
  discipline: "Matière",
  matiere: "Épreuve",
  annee: "Session",
  documents: "Documents disponibles",
};
const DOCUMENTS = [
  ["corrige", "Avec corrigé"],
  ["rapport", "Avec rapport du jury"],
  ["sujet", "Avec sujet"],
] as const;

function libelleRubrique(rubrique: RubriqueFiltre, famille: Famille | undefined) {
  if (rubrique === "filiere" && famille === "enseignement") return "Discipline";
  return TITRES[rubrique];
}

/** Valeurs de l'état ramenées sur la valeur du menu qui leur correspond (« mp » → « MP »). */
function casesCochees(etat: EtatFiltres, rubrique: CleFiltre, options: readonly OptionFacette[]): string[] {
  const valeurs = rubrique === "annee" ? etat.annees : (etat[rubrique] ?? []);
  const cle = (v: string) => normaliser(rubrique === "concours" ? libelleBanque(v) : v);
  return [
    ...new Set(
      valeurs.map((v) => options.find((o) => cle(o.valeur) === cle(v) || normaliser(o.libelle) === cle(v))?.valeur ?? v),
    ),
  ];
}

function Nombre({ n }: { n: number | undefined }) {
  return n === undefined ? null : <span className="panneau-filtres__nombre" aria-hidden="true">{n.toLocaleString("fr-FR")}</span>;
}

function DetailFiltre({
  rubrique,
  options,
  etat,
  actualiser,
}: {
  rubrique: CleFiltre;
  options: readonly OptionFacette[];
  etat: EtatFiltres;
  actualiser: (etat: EtatFiltres) => void;
}) {
  const [recherche, setRecherche] = useState("");
  const cochees = casesCochees(etat, rubrique, options);
  const parValeur = new Map(options.map((o) => [o.valeur, o]));
  // « Autres épreuves » ferme la liste des matières, hors de l'ordre alphabétique.
  const rang = (valeur: string) => Number(rubrique === "discipline" && valeur === "autres");
  const valeurs = [...new Set([...cochees, ...options.map((o) => o.valeur)])].sort((a, b) =>
    rang(a) - rang(b) || comparerLibellesFiltres(parValeur.get(a)?.libelle ?? a, parValeur.get(b)?.libelle ?? b),
  );
  const visibles = valeurs.filter((valeur) => correspondFiltreListe(parValeur.get(valeur)?.libelle ?? valeur, valeur, recherche));

  return (
    <>
      {valeurs.length > 8 && (
        <input type="search" className="champ" placeholder="Chercher dans la liste…"
          aria-label="Chercher dans la liste" value={recherche}
          onChange={(event) => setRecherche(event.target.value)} />
      )}
      <fieldset className="panneau-filtres__choix">
        <legend className="sr-only">{libelleRubrique(rubrique, etat.famille)}</legend>
        {visibles.length === 0 && <p className="texte-aide">{valeurs.length ? "Aucun choix trouvé." : "Aucun choix disponible."}</p>}
        {visibles.map((valeur) => (
          <label className="panneau-filtres__option" key={valeur}>
            <span>{parValeur.get(valeur)?.libelle ?? valeur}</span>
            <Nombre n={parValeur.get(valeur)?.nombre} />
            <input type="checkbox" checked={cochees.includes(valeur)}
              onChange={(event) => {
                const selection = cochees.filter((item) => item !== valeur);
                if (event.target.checked) selection.push(valeur);
                actualiser(validerPanneau(etat, rubrique, selection));
              }} />
          </label>
        ))}
      </fieldset>
    </>
  );
}

type Mesure = { adresse: string; nombre: number; facettes: Facettes } | { adresse: string; nombre: null };

/**
 * Panneau des filtres : les choix restent en brouillon jusqu'à « Afficher N épreuves ».
 * Le nombre et les effectifs du brouillon viennent de la route serveur `/epreuves/compte`
 * (instantané filtré en mémoire), jamais de l'API Django.
 */
export function PanneauFiltres({
  etat,
  facettes,
  entree,
  nombre,
  fermer,
  appliquer,
}: {
  etat: EtatFiltres;
  facettes: Facettes;
  entree: RubriqueFiltre | null;
  nombre: number;
  fermer: () => void;
  appliquer: (etat: EtatFiltres) => void;
}) {
  const dialogue = useRef<HTMLDialogElement>(null);
  const titre = useRef<HTMLHeadingElement>(null);
  const idTitre = useId();
  const [brouillon, setBrouillon] = useState(etat);
  const [rubrique, setRubrique] = useState<RubriqueFiltre | null>(entree);
  const adresse = serialiserFiltres(brouillon);
  const initiale = adresse === serialiserFiltres(etat);
  const [mesure, setMesure] = useState<Mesure>();
  const aJour = mesure?.adresse === adresse ? mesure : undefined;
  const total = initiale ? nombre : (aJour?.nombre ?? null);
  // Effectifs du brouillon dès qu'ils sont arrivés ; d'ici là, ceux de la page.
  const menus = initiale ? facettes : aJour?.nombre != null ? aJour.facettes : facettes;

  useEffect(() => {
    const element = dialogue.current;
    element?.showModal();
    return () => element?.close();
  }, []);

  useEffect(() => {
    titre.current?.focus();
  }, [rubrique]);

  useEffect(() => {
    if (initiale) return;
    const abandon = new AbortController();
    const attente = window.setTimeout(() => {
      fetch(`/epreuves/compte?${adresse}`, { signal: abandon.signal })
        .then((r) => (r.ok ? (r.json() as Promise<{ nombre: number; facettes: Facettes }>) : Promise.reject(new Error(String(r.status)))))
        .then((corps) => setMesure({ adresse, nombre: corps.nombre, facettes: corps.facettes }))
        .catch(() => {
          if (!abandon.signal.aborted) setMesure({ adresse, nombre: null });
        });
    }, 150);
    return () => {
      window.clearTimeout(attente);
      abandon.abort();
    };
  }, [adresse, initiale]);

  const tags = tagsActifs(brouillon, menus).filter((tag) => tag.cle !== "q");
  const titreRubrique = rubrique ? libelleRubrique(rubrique, brouillon.famille) : "Filtres";
  const libelleBouton = total === null ? "Afficher les épreuves"
    : total === 1 ? "Afficher 1 épreuve" : `Afficher ${total.toLocaleString("fr-FR")} épreuves`;
  const familles = [...menus.famille];
  if (brouillon.famille && !familles.some((f) => f.valeur === brouillon.famille)) {
    familles.push({ valeur: brouillon.famille, libelle: libelleFamille(brouillon.famille), nombre: 0 });
  }
  familles.sort((a, b) => comparerLibellesFiltres(a.libelle, b.libelle));

  return (
    <dialog ref={dialogue} aria-labelledby={idTitre} className="panneau-filtres"
      onClose={() => { if (!dialogue.current?.open) fermer(); }}>
      <header className="panneau-filtres__entete">
        {rubrique && (
          <button type="button" className="panneau-filtres__icone" aria-label="Retour aux filtres"
            onClick={() => setRubrique(null)}>←</button>
        )}
        <h2 ref={titre} id={idTitre} tabIndex={-1}>{titreRubrique}</h2>
        <button type="button" className="panneau-filtres__icone" aria-label="Fermer les filtres"
          onClick={() => dialogue.current?.close()}>×</button>
      </header>

      <div className="panneau-filtres__corps" key={rubrique ?? "filtres"}>
        {rubrique === null && (
          <ul className="panneau-filtres__rubriques" role="list">
            {RUBRIQUES.map((cleRubrique) => {
              const selection = cleRubrique === "famille"
                ? brouillon.famille ? [libelleFamille(brouillon.famille)] : []
                : tags.filter((tag) => cleRubrique === "documents"
                  ? tag.cle === "sujet" || tag.cle === "rapport" || tag.cle === "corrige" || tag.cle === "format_corrige"
                  : tag.cle === cleRubrique).map((tag) => tag.libelle);
              return (
                <li key={cleRubrique}>
                  <button type="button" onClick={() => setRubrique(cleRubrique)}>
                    <span>{libelleRubrique(cleRubrique, brouillon.famille)}</span>
                    <span className="panneau-filtres__valeur">
                      {selection.length > 1 ? `${selection[0]} +${selection.length - 1}`
                        : selection[0] ?? (cleRubrique === "annee" ? "Toutes" : "")}
                    </span>
                    <span aria-hidden="true">›</span>
                  </button>
                </li>
              );
            })}
          </ul>
        )}
        {rubrique === null && (
          // Présentation des résultats (`affichage=sessions`), réglée avec les filtres comme la « Vue » d'une appli d'annonces.
          <fieldset className="panneau-filtres__affichage">
            <legend>Affichage</legend>
            <div className="selecteur">
              {([[undefined, "Liste"], ["sessions", "Sessions"]] as const).map(([valeur, libelle]) => (
                <label key={libelle} className="selecteur__option">
                  <input type="radio" name="affichage" className="sr-only" checked={brouillon.affichage === valeur}
                    onChange={() => setBrouillon({ ...brouillon, affichage: valeur })} />
                  {libelle}
                </label>
              ))}
            </div>
          </fieldset>
        )}
        {rubrique === "famille" && (
          <fieldset className="panneau-filtres__choix">
            <legend className="sr-only">Catégorie</legend>
            <label className="panneau-filtres__option">
              <span>Toutes les catégories</span>
              <input type="radio" name="categorie" checked={!brouillon.famille}
                onChange={() => setBrouillon(etatFamille(brouillon, undefined))} />
            </label>
            {familles.map((famille) => (
              <label className="panneau-filtres__option" key={famille.valeur}>
                <span>{famille.libelle}</span>
                <Nombre n={famille.nombre} />
                <input type="radio" name="categorie" checked={brouillon.famille === famille.valeur}
                  onChange={() => setBrouillon(etatFamille(brouillon, famille.valeur as Famille))} />
              </label>
            ))}
          </fieldset>
        )}
        {rubrique === "documents" && (
          <fieldset className="panneau-filtres__choix">
            <legend className="sr-only">Documents disponibles</legend>
            {DOCUMENTS.map(([cleDocument, libelle]) => (
              <label className="panneau-filtres__option" key={cleDocument}>
                <span>{libelle}</span>
                <input type="checkbox" checked={Boolean(brouillon[cleDocument])}
                  onChange={(event) => {
                    const coche = event.target.checked;
                    setBrouillon(cleDocument === "corrige"
                      ? { ...brouillon, corrige: coche, formatsCorrige: undefined }
                      : { ...brouillon, [cleDocument]: coche || undefined });
                  }} />
              </label>
            ))}
            {brouillon.corrige && (
              <fieldset className="panneau-filtres__choix panneau-filtres__formats">
                <legend>Format du corrigé</legend>
                {FORMATS_CORRIGE.map((format) => (
                  <label className="panneau-filtres__option" key={format}>
                    <span>{LIBELLES_FORMAT_CORRIGE[format]}</span>
                    <input type="checkbox" checked={brouillon.formatsCorrige?.includes(format) ?? false}
                      onChange={(event) => {
                        const formats = (brouillon.formatsCorrige ?? []).filter((item) => item !== format);
                        if (event.target.checked) formats.push(format);
                        setBrouillon({ ...brouillon, formatsCorrige: formats });
                      }} />
                  </label>
                ))}
              </fieldset>
            )}
          </fieldset>
        )}
        {rubrique && rubrique !== "famille" && rubrique !== "documents" && (
          <DetailFiltre rubrique={rubrique} options={menus[rubrique]} etat={brouillon} actualiser={setBrouillon} />
        )}
      </div>

      <footer className="panneau-filtres__pied">
        {rubrique ? (
          <button type="button" className="capsule" onClick={() => setRubrique(null)}>Valider la sélection</button>
        ) : (
          <>
            <button type="button" className="bouton" onClick={() => setBrouillon(effacerFiltres(brouillon))}>
              Effacer
            </button>
            <button type="button" className="capsule" aria-live="polite" onClick={() => appliquer(brouillon)}>
              {libelleBouton}
            </button>
          </>
        )}
      </footer>
    </dialog>
  );
}
