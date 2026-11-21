"use client";

import { useEffect, useId, useRef, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";

import { libelleBanque, libelleFamille, type Famille } from "@/lib/banques";
import {
  alignerMatieres,
  banqueSeule,
  etatBanque,
  etatFamille,
  casesDuPanneau,
  compteAffiche,
  compteFiltre,
  correspondFiltreListe,
  effacerFiltres,
  hrefFiltres,
  hrefPage,
  libelleOptionFiltre,
  retirerTag,
  serialiserFiltres,
  tagsActifs,
  validerPanneau,
  type CleFiltre,
  type EtatFiltres,
  type OptionsFiltres,
} from "@/lib/filtres";

import { LogoBanque } from "./LogoBanque";

type Props = {
  options: OptionsFiltres;
  /** Familles qui ont au moins une épreuve publiée (`famillesPresentes`). */
  familles: readonly Famille[];
  etat: EtatFiltres;
  nombre: number;
  page: number;
};

/** Regroupe les cases cochées d'affilée en une seule navigation. */
const DELAI_CASES = 250;
const DELAI_RECHERCHE = 300;

/**
 * Concours et filière parlent en libellés.
 * La matière ramène l'alias d'adresse (« Maths A ») sur le slug publié (« maths-a »).
 */
function valeursAffichees(
  cle: CleFiltre,
  valeurs: readonly string[],
  publiees: readonly string[],
): string[] {
  if (cle === "matiere") return alignerMatieres(valeurs, publiees);
  if (cle !== "concours" && cle !== "filiere") return [...valeurs];
  const vus = new Set<string>();
  const sortie: string[] = [];
  for (const valeur of valeurs) {
    const libelle = libelleOptionFiltre(cle, valeur);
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

function Chevron() {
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
      className="filtre__chevron"
    >
      <path d="m6 9 6 6 6-6" />
    </svg>
  );
}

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

/** Recherche, catégories et filtres. Chaque filtre s'applique dès la sélection. */
export function FiltresCatalogue({ options, familles, etat, nombre, page }: Props) {
  const router = useRouter();
  const idPastilles = useId();
  const idMenu = useId();
  const pastilles = useRef<Partial<Record<CleFiltre, HTMLButtonElement | null>>>({});

  const [recherche, setRecherche] = useState(etat.q);
  // Recolle le champ à l'URL quand `q` change (retour arrière, croix, Effacer).
  const [qVu, setQVu] = useState(etat.q);
  if (etat.q !== qVu) {
    setQVu(etat.q);
    setRecherche(etat.q);
  }

  // État d'URL connu, avancé tout de suite à chaque geste : deux cases cochées
  // d'affilée, ou une case puis la recherche, ne s'écrasent pas.
  const etatRef = useRef(etat);
  // Adresse demandée et pas encore rendue : des props plus anciennes qu'elle
  // ne ramènent pas etatRef en arrière (une fois ; la suivante resynchronise).
  const demande = useRef<string | null>(null);
  useEffect(() => {
    const enAvance = demande.current !== null && demande.current !== hrefFiltres(etat);
    demande.current = null;
    if (!enAvance) etatRef.current = etat;
  }, [etat]);

  const minuterie = useRef<ReturnType<typeof setTimeout> | null>(null);
  useEffect(
    () => () => {
      if (minuterie.current) clearTimeout(minuterie.current);
    },
    [],
  );

  const [menu, setMenu] = useState<CleFiltre | null>(null);
  const [liste, setListe] = useState<string[]>([]);
  const [cochees, setCochees] = useState<string[]>([]);
  const [filtreListe, setFiltreListe] = useState("");
  const [replies, setReplies] = useState(true);

  useEffect(() => {
    if (!menu) return;
    const ouvert = menu;
    function surCle(event: KeyboardEvent) {
      if (event.key !== "Escape") return;
      setMenu(null);
      pastilles.current[ouvert]?.focus();
    }
    function surClic(event: MouseEvent) {
      const cible = event.target as Node;
      const zone = pastilles.current[ouvert]?.parentElement;
      if (zone && !zone.contains(cible)) setMenu(null);
    }
    document.addEventListener("keydown", surCle);
    document.addEventListener("click", surClic);
    return () => {
      document.removeEventListener("keydown", surCle);
      document.removeEventListener("click", surClic);
    };
  }, [menu]);

  function naviguer(suivant: EtatFiltres, delai: number) {
    etatRef.current = suivant;
    const href = hrefFiltres(suivant);
    demande.current = href;
    if (minuterie.current) clearTimeout(minuterie.current);
    const partir = () => router.replace(href, { scroll: false });
    if (delai === 0) partir();
    else minuterie.current = setTimeout(partir, delai);
  }

  function poursuivreNavigation(event: { preventDefault(): void }, modifier: (etat: EtatFiltres) => EtatFiltres) {
    if (!demande.current) return;
    event.preventDefault();
    naviguer(modifier(etatRef.current), 0);
  }

  function publieesDe(cle: CleFiltre): string[] {
    if (cle === "concours") return options.concours;
    if (cle === "filiere") return options.filieres;
    if (cle === "matiere") return options.matieres;
    return options.annees.map(String);
  }

  function ouvrir(cle: CleFiltre) {
    if (menu === cle) {
      setMenu(null);
      return;
    }
    const publiees = publieesDe(cle);
    const deja = new Set(publiees);
    const courant = cle === "annee" ? etatRef.current.annees : etatRef.current[cle];
    const courantAffiche = valeursAffichees(cle, courant, publiees);
    setListe([...courantAffiche.filter((valeur) => !deja.has(valeur)), ...publiees]);
    setCochees(valeursAffichees(cle, casesDuPanneau(etatRef.current, cle, options.annees), publiees));
    setFiltreListe("");
    setMenu(cle);
  }

  function appliquer(cle: CleFiltre, nouvelles: string[]) {
    const suivant = validerPanneau(etatRef.current, cle, nouvelles, options.annees);
    setCochees(
      valeursAffichees(cle, casesDuPanneau(suivant, cle, options.annees), publieesDe(cle)),
    );
    naviguer(suivant, DELAI_CASES);
  }

  function basculer(cle: CleFiltre, valeur: string, coche: boolean) {
    const base = cochees.filter((item) => item !== valeur);
    appliquer(cle, coche ? [...base, valeur] : base);
  }

  function majRecherche(valeur: string) {
    setRecherche(valeur);
    naviguer({ ...etatRef.current, q: valeur.trim() }, DELAI_RECHERCHE);
  }

  function effacer() {
    setMenu(null);
    naviguer(effacerFiltres(etatRef.current), 0);
  }

  const requeteListe = filtreListe.trim();
  const listeVisible =
    requeteListe && menu
      ? liste.filter((valeur) =>
          correspondFiltreListe(libelleOptionFiltre(menu, valeur), valeur, requeteListe),
        )
      : liste;

  function selectionnerTout(cle: CleFiltre) {
    if (!requeteListe) {
      appliquer(cle, liste);
      return;
    }
    const ensemble = new Set(cochees);
    for (const valeur of listeVisible) ensemble.add(valeur);
    appliquer(cle, [...ensemble]);
  }

  function deselectionnerTout(cle: CleFiltre) {
    if (!requeteListe) {
      appliquer(cle, []);
      return;
    }
    const retirees = new Set(listeVisible);
    appliquer(
      cle,
      cochees.filter((valeur) => !retirees.has(valeur)),
    );
  }

  const tags = tagsActifs(etat, options.annees);
  const tagsVisibles = tags.filter((tag) => tag.cle !== "q" && tag.cle !== "corrige");
  const nbActifs = tags.filter((tag) => tag.cle !== "q").length;
  // Compteur de « Filtres » (téléphone) : compte aussi l'année 2026 par défaut.
  const nbSignales = nbActifs + (compteAffiche(tags, etat, "annee") - compteFiltre(tags, "annee"));
  const montrerCorrige = options.avecCorrige || etat.corrige;
  const parametresRecherche = new URLSearchParams(serialiserFiltres({ ...etat, q: "" }));

  // Une seule famille publiée : le choix n'apporte rien, la rangée reste cachée,
  // sauf si l'adresse en impose une (il faut pouvoir revenir à tous les concours).
  const montrerFamilles = familles.length > 1 || Boolean(etat.famille);
  // Deuxième niveau : les banques de la famille, en badges avec logo (liens GET).
  const choisie = banqueSeule(etat);
  const montrerBanques = options.concours.length > 1 || etat.concours.length > 0;

  return (
    <div className="barre" data-filtres={replies ? "replies" : "ouverts"}>
      <form
        className="barre__recherche"
        role="search"
        aria-label="Filtrer le catalogue"
        action="/epreuves"
        method="get"
        onSubmit={(event) => {
          event.preventDefault();
          naviguer({ ...etatRef.current, q: recherche.trim() }, 0);
        }}
      >
        {Array.from(parametresRecherche.entries(), ([nom, valeur], index) => (
          <input key={index} type="hidden" name={nom} value={valeur} />
        ))}
        <label className="recherche-zone">
          <Loupe />
          <input
            type="search"
            name="q"
            placeholder="Rechercher…"
            enterKeyHint="search"
            className="recherche"
            value={recherche}
            onChange={(event) => majRecherche(event.target.value)}
            aria-label="Recherche"
          />
        </label>
        <button
          type="button"
          className={`filtre barre__bascule${nbSignales > 0 ? " filtre--actif" : ""}`}
          aria-expanded={!replies}
          aria-controls={idPastilles}
          onClick={() => {
            setMenu(null);
            setReplies((valeur) => !valeur);
          }}
        >
          Filtres
          {nbSignales > 0 ? <span className="filtre__compte">{nbSignales}</span> : null}
          <Chevron />
        </button>
      </form>
      {montrerFamilles && (
        // Des liens, pas des boutons : le choix de famille marche sans JavaScript.
        <nav className="selecteur barre__familles" aria-label="Famille de concours">
          <Link
            href={hrefFiltres(etatFamille(etat, undefined))}
            className="selecteur__option"
            aria-current={etat.famille ? undefined : "page"}
            scroll={false}
            onNavigate={(event) => poursuivreNavigation(event, (courant) => etatFamille(courant, undefined))}
          >
            Tous les concours
          </Link>
          {familles.map((famille) => (
            <Link
              key={famille}
              href={hrefFiltres(etatFamille(etat, famille))}
              className="selecteur__option"
              aria-current={etat.famille === famille ? "page" : undefined}
              scroll={false}
              onNavigate={(event) => poursuivreNavigation(event, (courant) => etatFamille(courant, famille))}
            >
              {libelleFamille(famille)}
            </Link>
          ))}
        </nav>
      )}
      {(montrerBanques || montrerCorrige) && (
        <div className="barre__raccourcis">
          {montrerBanques && (
            <details className="barre__banques" open={Boolean(etat.famille || etat.concours.length)}>
              <summary>Banques de concours</summary>
              <nav aria-label="Banque de concours">
                <ul className="badges-banques" role="list">
                  {options.concours.map((valeur) => {
                    const libelle = libelleBanque(valeur);
                    const actif = choisie === libelle;
                    return (
                      <li key={valeur}>
                        <Link
                          href={hrefFiltres(etatBanque(etat, valeur))}
                          className="badge-banque"
                          aria-current={actif ? "page" : undefined}
                          data-concours={libelle}
                          scroll={false}
                          onNavigate={(event) => poursuivreNavigation(event, (courant) => etatBanque(courant, valeur))}
                        >
                          <LogoBanque concours={valeur} taille="petit" />
                          <span className="badge-banque__nom">{libelle}</span>
                        </Link>
                      </li>
                    );
                  })}
                </ul>
              </nav>
            </details>
          )}
          {montrerCorrige && (
            <button
              type="button"
              className={`filtre${etat.corrige ? " filtre--actif" : ""}`}
              aria-pressed={etat.corrige}
              onClick={() => naviguer({ ...etatRef.current, corrige: !etatRef.current.corrige }, 0)}
            >
              Avec corrigé
            </button>
          )}
        </div>
      )}
      <div id={idPastilles} className="barre__filtres">
        {ZONES.map(({ cle, label }) => {
          const publiees = publieesDe(cle);
          const courant = cle === "annee" ? etat.annees : etat[cle];
          if (publiees.length === 0 && courant.length === 0) return null;
          const ouvert = menu === cle;
          const actifs = compteAffiche(tags, etat, cle);
          const idPastille = `${idMenu}-${cle}`;
          return (
            <div key={cle} className="filtre-zone">
              <button
                id={idPastille}
                ref={(noeud) => {
                  pastilles.current[cle] = noeud;
                }}
                type="button"
                className={`filtre${actifs > 0 ? " filtre--actif" : ""}`}
                aria-expanded={ouvert}
                aria-haspopup="dialog"
                aria-controls={ouvert ? `${idPastille}-menu` : undefined}
                onClick={() => ouvrir(cle)}
              >
                {label}
                {actifs > 0 ? (
                  <span className="filtre__compte">
                    {actifs}
                    <span className="sr-only"> actif{actifs === 1 ? "" : "s"}</span>
                  </span>
                ) : null}
                <Chevron />
              </button>
              {ouvert && (
                <div
                  id={`${idPastille}-menu`}
                  role="dialog"
                  aria-modal="false"
                  aria-labelledby={idPastille}
                  className="popover-filtre"
                >
                  {liste.length > 8 && (
                    <label className="popover-filtre__recherche">
                      <span className="sr-only">Filtrer la liste {label}</span>
                      <input
                        type="search"
                        value={filtreListe}
                        placeholder="Filtrer la liste…"
                        autoComplete="off"
                        onChange={(event) => setFiltreListe(event.target.value)}
                      />
                    </label>
                  )}
                  {liste.length === 0 ? (
                    <p className="popover-filtre__vide">Aucune valeur publiée.</p>
                  ) : listeVisible.length === 0 ? (
                    <p className="popover-filtre__vide">Aucune correspondance.</p>
                  ) : (
                    <fieldset className="popover-filtre__liste">
                      <legend className="sr-only">{label}</legend>
                      <div className="popover-filtre__defilement">
                        {listeVisible.map((valeur) => (
                          <label key={valeur} className="popover-filtre__option">
                            <input
                              type="checkbox"
                              checked={cochees.includes(valeur)}
                              onChange={(event) => basculer(cle, valeur, event.target.checked)}
                            />
                            {libelleOptionFiltre(cle, valeur)}
                          </label>
                        ))}
                      </div>
                    </fieldset>
                  )}
                  {liste.length > 1 && (
                    <div className="popover-filtre__pied">
                      <button type="button" onClick={() => selectionnerTout(cle)}>
                        Tout sélectionner
                      </button>
                      <button type="button" onClick={() => deselectionnerTout(cle)}>
                        Tout désélectionner
                      </button>
                    </div>
                  )}
                </div>
              )}
            </div>
          );
        })}
        {nbActifs > 0 && (
          <button type="button" className="barre__effacer" onClick={effacer}>
            <span aria-hidden="true">×</span> Effacer
          </button>
        )}
      </div>
      {tagsVisibles.length > 0 && (
        <ul className="barre__tags" aria-label="Filtres actifs" role="list">
          {tagsVisibles.map((tag) => (
            <li key={`${tag.cle}:${tag.valeur}`}>
              <Link
                href={hrefFiltres(retirerTag(etat, tag))}
                scroll={false}
                className="filtre filtre--actif"
                aria-label={`Retirer le filtre ${tag.libelle}`}
                onNavigate={(event) => poursuivreNavigation(event, (courant) => retirerTag(courant, tag))}
              >
                {tag.libelle} <span aria-hidden="true">×</span>
              </Link>
            </li>
          ))}
        </ul>
      )}
      <div className="resultats-catalogue">
        <h2 className="resultats-catalogue__nombre">
          <span role="status">{nombre.toLocaleString("fr-FR")} {nombre === 1 ? "épreuve" : "épreuves"}</span>
        </h2>
        <nav className="selecteur" aria-label="Affichage des résultats">
          <Link
            href={hrefPage({ ...etat, affichage: undefined }, page)}
            scroll={false}
            className="selecteur__option"
            aria-current={!etat.affichage ? "page" : undefined}
            onNavigate={(event) => poursuivreNavigation(event, (courant) => ({ ...courant, affichage: undefined }))}
          >
            Liste
          </Link>
          <Link
            href={hrefPage({ ...etat, affichage: "galerie" }, page)}
            scroll={false}
            className="selecteur__option"
            aria-current={etat.affichage ? "page" : undefined}
            onNavigate={(event) => poursuivreNavigation(event, (courant) => ({ ...courant, affichage: "galerie" }))}
          >
            Galerie
          </Link>
        </nav>
      </div>
    </div>
  );
}
