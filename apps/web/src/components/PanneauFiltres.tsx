"use client";

import { useEffect, useId, useRef, useState } from "react";

import { compterEpreuves, lireFacettes } from "@/lib/apiFiltres";
import { libelleFamille, type Famille } from "@/lib/banques";
import {
  alignerMatieres,
  comparerLibellesFiltres,
  concoursEffectifs,
  correspondFiltreListe,
  effacerFiltres,
  etatFamille,
  FORMATS_CORRIGE,
  hrefFiltres,
  LIBELLES_FORMAT_CORRIGE,
  libelleOptionFiltre,
  optionsDepuisFacettes,
  optionsPourFamille,
  tagsActifs,
  validerPanneau,
  type CleFiltre,
  type EtatFiltres,
  type OptionsFiltres,
} from "@/lib/filtres";

export type RubriqueFiltre = CleFiltre | "famille" | "documents";

const RUBRIQUES: readonly RubriqueFiltre[] = ["famille", "concours", "filiere", "matiere", "annee", "documents"];
const TITRES: Record<RubriqueFiltre, string> = {
  famille: "Catégorie",
  concours: "Concours ou examen",
  filiere: "Filière ou voie",
  matiere: "Matière ou épreuve",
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

function cleFacettes(etat: EtatFiltres, rubrique: RubriqueFiltre | null) {
  const concours = rubrique === "concours" ? concoursEffectifs({ ...etat, concours: [] }) : concoursEffectifs(etat);
  return JSON.stringify([concours, rubrique === "matiere" ? etat.filiere : []]);
}

function valeursFiltre(options: OptionsFiltres, rubrique: CleFiltre): string[] {
  if (rubrique === "annee") return options.annees.map(String);
  if (rubrique === "filiere") return options.filieres;
  if (rubrique === "matiere") return options.matieres;
  return options.concours;
}

function casesCochees(etat: EtatFiltres, rubrique: CleFiltre, options: string[]) {
  if (rubrique === "annee") return etat.annees;
  if (rubrique === "matiere") return alignerMatieres(etat.matiere, options);
  return [...new Set(etat[rubrique].map((valeur) => libelleOptionFiltre(rubrique, valeur)))];
}

function DetailFiltre({
  rubrique,
  options,
  etat,
  actualiser,
  reessayer,
}: {
  rubrique: CleFiltre;
  options: OptionsFiltres | null | undefined;
  etat: EtatFiltres;
  actualiser: (etat: EtatFiltres) => void;
  reessayer: () => void;
}) {
  const [recherche, setRecherche] = useState("");
  if (options === undefined) return <p role="status" className="texte-aide">Chargement des choix…</p>;
  if (options === null) return (
    <div>
      <p role="status" className="texte-aide">Les choix sont momentanément indisponibles.</p>
      <button type="button" className="bouton" onClick={reessayer}>Réessayer</button>
    </div>
  );

  const publiees = valeursFiltre(options, rubrique);
  const cochees = casesCochees(etat, rubrique, publiees);
  const valeurs = [...new Set([...cochees, ...publiees])].sort((a, b) =>
    comparerLibellesFiltres(libelleOptionFiltre(rubrique, a), libelleOptionFiltre(rubrique, b)),
  );
  const visibles = valeurs.filter((valeur) =>
    correspondFiltreListe(libelleOptionFiltre(rubrique, valeur), valeur, recherche),
  );

  return (
    <>
      {valeurs.length > 8 && (
        <input
          type="search" className="champ" placeholder="Chercher dans la liste…"
          aria-label="Chercher dans la liste" value={recherche}
          onChange={(event) => setRecherche(event.target.value)}
        />
      )}
      <fieldset className="panneau-filtres__choix">
        <legend className="sr-only">{libelleRubrique(rubrique, etat.famille)}</legend>
        {visibles.length === 0 && <p className="texte-aide">{valeurs.length ? "Aucun choix trouvé." : "Aucun choix disponible."}</p>}
        {visibles.map((valeur) => (
          <label className="panneau-filtres__option" key={valeur}>
            <span>{libelleOptionFiltre(rubrique, valeur)}</span>
            <input
              type="checkbox"
              checked={cochees.includes(valeur)}
              onChange={(event) => {
                const selection = cochees.filter((item) => item !== valeur);
                if (event.target.checked) selection.push(valeur);
                actualiser(validerPanneau(etat, rubrique, selection));
              }}
            />
          </label>
        ))}
      </fieldset>
    </>
  );
}

export function PanneauFiltres({
  etat,
  options,
  familles,
  entree,
  nombre,
  fermer,
  appliquer,
}: {
  etat: EtatFiltres;
  options: OptionsFiltres;
  familles: readonly Famille[];
  entree: RubriqueFiltre | null;
  nombre: number | null;
  fermer: () => void;
  appliquer: (etat: EtatFiltres) => void;
}) {
  const dialogue = useRef<HTMLDialogElement>(null);
  const titre = useRef<HTMLHeadingElement>(null);
  const idTitre = useId();
  const [brouillon, setBrouillon] = useState(etat);
  const [rubrique, setRubrique] = useState<RubriqueFiltre | null>(entree);
  const [essai, setEssai] = useState(0);
  const cle = cleFacettes(brouillon, rubrique);
  const cleInitiale = cleFacettes(etat, "matiere");
  const [facettes, setFacettes] = useState<{ cle: string; options: OptionsFiltres | null }>();
  const enLigne = cle === cleInitiale ? options : facettes?.cle === cle ? facettes.options : undefined;
  const optionsActives = enLigne && optionsPourFamille(enLigne, brouillon.famille);
  const adresse = hrefFiltres(brouillon);
  const adresseInitiale = hrefFiltres(etat);
  const [mesure, setMesure] = useState<{ adresse: string; nombre: number | null }>();
  const total = adresse === adresseInitiale && nombre !== null
    ? nombre
    : mesure?.adresse === adresse ? mesure.nombre : null;

  useEffect(() => {
    const element = dialogue.current;
    element?.showModal();
    return () => element?.close();
  }, []);

  useEffect(() => {
    titre.current?.focus();
  }, [rubrique]);

  useEffect(() => {
    if (cle === cleInitiale || (rubrique !== "concours" && rubrique !== "filiere" && rubrique !== "matiere")) return;
    const abandon = new AbortController();
    const [concours, filieres] = JSON.parse(cle) as [string[], string[]];
    lireFacettes(concours, filieres, abandon.signal)
      .then((reponse) => {
        if (!abandon.signal.aborted) setFacettes({ cle, options: optionsDepuisFacettes(reponse) });
      })
      .catch(() => {
        if (!abandon.signal.aborted) setFacettes({ cle, options: null });
      });
    return () => abandon.abort();
  }, [cle, cleInitiale, essai, rubrique]);

  useEffect(() => {
    if (adresse === adresseInitiale && nombre !== null) return;
    const abandon = new AbortController();
    const attente = window.setTimeout(() => {
      compterEpreuves(brouillon, abandon.signal).then((compte) => {
        if (!abandon.signal.aborted) setMesure({ adresse, nombre: compte });
      }).catch(() => {
        if (!abandon.signal.aborted) setMesure({ adresse, nombre: null });
      });
    }, 180);
    return () => {
      window.clearTimeout(attente);
      abandon.abort();
    };
  }, [adresse, adresseInitiale, brouillon, nombre]);

  const tags = tagsActifs(brouillon, options.annees).filter((tag) => tag.cle !== "q");
  const titreRubrique = rubrique ? libelleRubrique(rubrique, brouillon.famille) : "Filtres";
  const libelleBouton = total === null ? "Afficher les épreuves"
    : total === 1 ? "Afficher 1 épreuve" : `Afficher ${total.toLocaleString("fr-FR")} épreuves`;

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
        {rubrique === "famille" && (
          <fieldset className="panneau-filtres__choix">
            <legend className="sr-only">Catégorie</legend>
            {[undefined, ...[...familles].sort((a, b) => comparerLibellesFiltres(libelleFamille(a), libelleFamille(b)))].map((famille) => (
              <label className="panneau-filtres__option" key={famille ?? "toutes"}>
                <span>{famille ? libelleFamille(famille) : "Toutes les catégories"}</span>
                <input type="radio" name="categorie" checked={brouillon.famille === famille}
                  onChange={() => setBrouillon(etatFamille(brouillon, famille))} />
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
          <DetailFiltre rubrique={rubrique} options={rubrique === "annee" ? options : optionsActives}
            etat={brouillon} actualiser={setBrouillon}
            reessayer={() => { setFacettes(undefined); setEssai((valeur) => valeur + 1); }} />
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
