"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";

import { libelleFamille, type Famille } from "@/lib/banques";
import {
  banqueSeule,
  comparerLibellesFiltres,
  etatBanque,
  etatFamille,
  hrefFiltres,
  hrefPage,
  retirerTag,
  serialiserFiltres,
  tagsActifs,
  type EtatFiltres,
  type OptionsFiltres,
} from "@/lib/filtres";

import { PanneauFiltres, type RubriqueFiltre } from "./PanneauFiltres";

type Props = {
  options: OptionsFiltres;
  familles: readonly Famille[];
  etat: EtatFiltres;
  nombre: number;
  page: number;
};

function Loupe() {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width="16"
      height="16"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      className="recherche-zone__loupe"
    >
      <circle cx="11" cy="11" r="7" />
      <path d="m20 20-3.5-3.5" />
    </svg>
  );
}

function IconeFiltres() {
  return (
    <svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"
      fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round">
      <path d="M3 6h5m4 0h9M3 12h11m4 0h3M3 18h4m4 0h10M8 3v6m6 0v6m-7 0v6" />
    </svg>
  );
}

export function FiltresCatalogue({ options, familles, etat, nombre, page }: Props) {
  const router = useRouter();
  const [recherche, setRecherche] = useState(etat.q);
  const [qVu, setQVu] = useState(etat.q);
  if (etat.q !== qVu) {
    setQVu(etat.q);
    setRecherche(etat.q);
  }

  const etatRef = useRef(etat);
  const demande = useRef<string | null>(null);
  const minuterie = useRef<ReturnType<typeof setTimeout> | null>(null);
  useEffect(() => {
    const enAvance = demande.current !== null && demande.current !== hrefFiltres(etat);
    demande.current = null;
    if (!enAvance) etatRef.current = etat;
  }, [etat]);
  useEffect(() => () => { if (minuterie.current) clearTimeout(minuterie.current); }, []);

  const [panneau, setPanneau] = useState<{ etat: EtatFiltres; entree: RubriqueFiltre | null } | null>(null);
  function naviguer(suivant: EtatFiltres, delai = 0, historique = false) {
    etatRef.current = suivant;
    const adresse = hrefFiltres(suivant);
    demande.current = adresse;
    if (minuterie.current) clearTimeout(minuterie.current);
    const partir = () => {
      if (historique) router.push(adresse);
      else router.replace(adresse, { scroll: false });
    };
    if (delai) minuterie.current = setTimeout(partir, delai);
    else partir();
  }

  function poursuivreNavigation(event: { preventDefault(): void }, modifier: (etat: EtatFiltres) => EtatFiltres) {
    if (!demande.current) return;
    event.preventDefault();
    naviguer(modifier(etatRef.current));
  }

  function ouvrir(entree: RubriqueFiltre | null) {
    setPanneau({ etat: etatRef.current, entree });
  }

  const tags = tagsActifs(etat, options.annees).filter((tag) => tag.cle !== "q");
  const nombreFiltres = tags.length + Number(Boolean(etat.famille));
  const parametresRecherche = new URLSearchParams(serialiserFiltres({ ...etat, q: "" }));
  const banque = banqueSeule(etat);

  return (
    <div className="barre">
      <form className="barre__recherche" role="search" aria-label="Filtrer le catalogue"
        action="/epreuves" method="get"
        onSubmit={(event) => {
          event.preventDefault();
          naviguer({ ...etatRef.current, q: recherche.trim() });
        }}>
        {Array.from(parametresRecherche.entries(), ([nom, valeur], index) => (
          <input key={index} type="hidden" name={nom} value={valeur} />
        ))}
        <label className="recherche-zone">
          <Loupe />
          <input type="search" name="q" placeholder="Rechercher…" enterKeyHint="search"
            className="recherche" value={recherche} aria-label="Recherche"
            onChange={(event) => {
              const valeur = event.target.value;
              setRecherche(valeur);
              naviguer({ ...etatRef.current, q: valeur.trim() }, 300);
            }} />
        </label>
      </form>

      <div className="pastilles-filtres" role="group" aria-label="Raccourcis de filtrage">
        <button type="button" className="pastille-filtre pastille-filtre--principale" aria-haspopup="dialog"
          onClick={() => ouvrir(null)}>
          <IconeFiltres /> Filtres
          {nombreFiltres > 0 && <span className="pastille-filtre__compte">{nombreFiltres}</span>}
        </button>
        <span className={`pastille-filtre pastille-filtre--composee${etat.famille ? " pastille-filtre--active" : ""}`}>
          <button type="button" aria-haspopup="dialog" onClick={() => ouvrir("famille")}>
            {etat.famille ? libelleFamille(etat.famille) : "Catégorie"}
            {!etat.famille && <span aria-hidden="true">⌄</span>}
          </button>
          {etat.famille && (
            <Link href={hrefFiltres(etatFamille(etat, undefined))} scroll={false}
              aria-label="Retirer le filtre Catégorie"
              onNavigate={(event) => poursuivreNavigation(event, (courant) => etatFamille(courant, undefined))}>
              <span aria-hidden="true">×</span>
            </Link>
          )}
        </span>
        {tags.map((tag) => (
          <Link key={`${tag.cle}:${tag.valeur}`} href={hrefFiltres(retirerTag(etat, tag))}
            className="pastille-filtre pastille-filtre--active" scroll={false}
            aria-label={`Retirer le filtre ${tag.libelle}`}
            onNavigate={(event) => poursuivreNavigation(event, (courant) => retirerTag(courant, tag))}>
            {tag.libelle} <span aria-hidden="true">×</span>
          </Link>
        ))}
        <button type="button" className="pastille-filtre" aria-haspopup="dialog" onClick={() => ouvrir("annee")}>
          Session <span aria-hidden="true">⌄</span>
        </button>
        <button type="button" className="pastille-filtre" aria-haspopup="dialog" onClick={() => ouvrir("documents")}>
          Documents <span aria-hidden="true">⌄</span>
        </button>
      </div>

      <noscript>
        <style>{".pastilles-filtres button,.pastille-filtre--composee{display:none}"}</style>
        <nav className="selecteur barre__familles" aria-label="Famille de concours">
          <Link href={hrefFiltres(etatFamille(etat, undefined))} className="selecteur__option"
            aria-current={etat.famille ? undefined : "page"}>Tous les concours</Link>
          {[...familles].sort((a, b) => comparerLibellesFiltres(libelleFamille(a), libelleFamille(b))).map((famille) => (
            <Link key={famille} href={hrefFiltres(etatFamille(etat, famille))} className="selecteur__option"
              aria-current={etat.famille === famille ? "page" : undefined}>{libelleFamille(famille)}</Link>
          ))}
        </nav>
        {options.concours.length > 0 && (
          <details className="barre__banques" open={Boolean(etat.famille || etat.concours.length)}>
            <summary>Banques de concours</summary>
            <nav aria-label="Banque de concours">
              <ul className="badges-banques" role="list">
                {[...options.concours].sort(comparerLibellesFiltres).map((concours) => (
                  <li key={concours}>
                    <Link href={hrefFiltres(etatBanque(etat, concours))} className="badge-banque"
                      aria-current={banque === concours ? "page" : undefined} data-concours={concours}>
                      <span className="badge-banque__nom">{concours}</span>
                    </Link>
                  </li>
                ))}
              </ul>
            </nav>
          </details>
        )}
      </noscript>

      <div className="resultats-catalogue">
        <h2 className="resultats-catalogue__nombre">
          <span role="status">{nombre.toLocaleString("fr-FR")} {nombre === 1 ? "épreuve" : "épreuves"}</span>
        </h2>
        <nav className="selecteur" aria-label="Affichage des résultats">
          <Link href={hrefPage({ ...etat, affichage: undefined }, page)} scroll={false} className="selecteur__option"
            aria-current={!etat.affichage ? "page" : undefined}
            onNavigate={(event) => poursuivreNavigation(event, (courant) => ({ ...courant, affichage: undefined }))}>
            Liste
          </Link>
          <Link href={hrefPage({ ...etat, affichage: "galerie" }, page)} scroll={false} className="selecteur__option"
            aria-current={etat.affichage ? "page" : undefined}
            onNavigate={(event) => poursuivreNavigation(event, (courant) => ({ ...courant, affichage: "galerie" }))}>
            Galerie
          </Link>
        </nav>
      </div>

      {panneau && (
        <PanneauFiltres etat={panneau.etat} options={options} familles={familles} entree={panneau.entree}
          nombre={hrefFiltres(panneau.etat) === hrefFiltres(etat) ? nombre : null}
          fermer={() => setPanneau(null)}
          appliquer={(suivant) => {
            setPanneau(null);
            naviguer(suivant, 0, true);
          }} />
      )}
    </div>
  );
}
