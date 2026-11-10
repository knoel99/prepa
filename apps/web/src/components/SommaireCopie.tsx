"use client";

import {
  useEffect,
  useId,
  useRef,
  useState,
  useSyncExternalStore,
  type MouseEvent,
  type RefObject,
} from "react";
import { createPortal } from "react-dom";

import {
  arborescence,
  hrefAncre,
  type EntreeSommaire,
  type NoeudSommaire,
} from "@/lib/sommaireCopie";

/**
 * Volet des parties et questions (issue #157).
 *
 * Le contenu du sommaire ne dépend pas de la largeur : les mêmes ancres
 * à 390 px et à 1280 px. Seul le chrome change. En dessous de 1280 px,
 * le volet est un tiroir fermé par défaut (la copie reste visible), ancré
 * au bord du rail. Au-dessus, il passe dans la colonne de marge que la
 * fiche réserve (`#fiche-marge`) et y reste collant.
 *
 * Il vit hors de l'article : un clic ici ne sélectionne pas un bloc et
 * ne passe pas au-dessus de la barre `QuestionBlocs`.
 */

const REQUETE_LARGE = "(min-width: 1280px)";

function abonnerLarge(cb: () => void) {
  const media = window.matchMedia(REQUETE_LARGE);
  media.addEventListener("change", cb);
  return () => media.removeEventListener("change", cb);
}

function largeActuel() {
  return window.matchMedia(REQUETE_LARGE).matches;
}

const ID_MARGE = "fiche-marge";

function sansAbonnement() {
  return () => {};
}

function margeActuelle() {
  return document.getElementById(ID_MARGE);
}

function Liste({
  noeuds,
  courant,
  onAller,
}: {
  noeuds: readonly NoeudSommaire[];
  courant: string | null;
  onAller: (event: MouseEvent<HTMLAnchorElement>, id: string) => void;
}) {
  return (
    <ol className="sommaire__liste">
      {noeuds.map((noeud) => (
        <li key={noeud.cle} className={`sommaire__item sommaire__item--h${noeud.niveau}`}>
          <a
            href={hrefAncre(noeud.id)}
            className="sommaire__lien"
            data-sommaire-id={noeud.id}
            aria-current={courant === noeud.id ? "location" : undefined}
            onClick={(event) => onAller(event, noeud.id)}
            title={noeud.titre}
            aria-label={noeud.titreHtml ? noeud.titre : undefined}
          >
            {noeud.titreHtml ? (
              // HTML produit par KaTeX et texte échappé (`sommaireCopie.ts`), comme l'article.
              <span className="sommaire__libelle" dangerouslySetInnerHTML={{ __html: noeud.titreHtml }} />
            ) : (
              noeud.titre
            )}
          </a>
          {noeud.enfants.length > 0 ? <Liste noeuds={noeud.enfants} courant={courant} onAller={onAller} /> : null}
        </li>
      ))}
    </ol>
  );
}

export function SommaireCopie({
  entrees,
  articleRef,
}: {
  entrees: readonly EntreeSommaire[];
  articleRef: RefObject<HTMLElement | null>;
}) {
  const large = useSyncExternalStore(abonnerLarge, largeActuel, () => false);
  const marge = useSyncExternalStore(sansAbonnement, margeActuelle, () => null);
  const enMarge = large && marge !== null;
  const [ouvert, setOuvert] = useState(false);
  const [courant, setCourant] = useState<string | null>(null);
  const panneauId = useId();
  const boutonRef = useRef<HTMLButtonElement>(null);
  const panneauRef = useRef<HTMLElement>(null);
  const corpsRef = useRef<HTMLDivElement>(null);
  const tiroir = ouvert && !enMarge;
  const montrer = enMarge || tiroir;
  const arbre = arborescence(entrees);

  useEffect(() => {
    const article = articleRef.current;
    if (!article || entrees.length === 0) return;
    const scroller = article.closest("main");
    const cibles = () => {
      const vus = new Set<string>();
      const liste: HTMLElement[] = [];
      for (const entree of entrees) {
        if (vus.has(entree.id)) continue;
        vus.add(entree.id);
        const el = document.getElementById(entree.id);
        // Titre dans un `<details>` replié (« Solution » du corrigé guidé) :
        // pas de boîte, il ne doit pas devenir le titre courant.
        if (el && el.getClientRects().length > 0) liste.push(el);
      }
      return liste;
    };
    const mesurer = () => {
      const liste = cibles();
      if (liste.length === 0) return;
      const racine = scroller instanceof HTMLElement ? scroller.getBoundingClientRect().top : 0;
      // Sous le `scroll-mt-24` des titres : le dernier titre passé cette ligne.
      const ligne = racine + 96;
      let choisi = liste[0]!.id;
      for (const el of liste) {
        if (el.getBoundingClientRect().top <= ligne) choisi = el.id;
        else break;
      }
      setCourant((prev) => (prev === choisi ? prev : choisi));
    };
    mesurer();
    const cibleScroll: HTMLElement | Window = scroller instanceof HTMLElement ? scroller : window;
    cibleScroll.addEventListener("scroll", mesurer, { passive: true });
    window.addEventListener("resize", mesurer);
    return () => {
      cibleScroll.removeEventListener("scroll", mesurer);
      window.removeEventListener("resize", mesurer);
    };
  }, [articleRef, entrees]);

  useEffect(() => {
    if (!courant) return;
    const corps = corpsRef.current;
    if (!corps) return;
    const lien = corps.querySelector<HTMLElement>(`[data-sommaire-id="${CSS.escape(courant)}"]`);
    if (!lien) return;
    const lienRect = lien.getBoundingClientRect();
    const corpsRect = corps.getBoundingClientRect();
    if (lienRect.top < corpsRect.top) corps.scrollTop -= corpsRect.top - lienRect.top;
    else if (lienRect.bottom > corpsRect.bottom) corps.scrollTop += lienRect.bottom - corpsRect.bottom;
  }, [courant, montrer]);

  useEffect(() => {
    if (!tiroir) return;
    panneauRef.current?.focus({ preventScroll: true });
  }, [tiroir]);

  if (entrees.length === 0) return null;

  function fermer() {
    setOuvert(false);
    boutonRef.current?.focus();
  }

  function onAller(event: MouseEvent<HTMLAnchorElement>, id: string) {
    const cible = document.getElementById(id);
    if (cible) {
      // Corrigé guidé : la solution visée est repliée, on ouvre ses `<details>`.
      for (let p = cible.closest("details"); p; p = p.parentElement?.closest("details") ?? null) p.open = true;
      cible.scrollIntoView({ block: "start" });
      if (!cible.hasAttribute("tabindex")) cible.setAttribute("tabindex", "-1");
      cible.focus({ preventScroll: true });
    } else {
      event.preventDefault();
    }
    if (!enMarge) setOuvert(false);
  }

  const panneau = (
    <nav
      ref={panneauRef}
      id={panneauId}
      className={enMarge ? "sommaire sommaire--marge" : "sommaire"}
      data-ouvert={tiroir ? "true" : "false"}
      tabIndex={-1}
      aria-label="Sommaire de la copie"
      aria-hidden={montrer ? undefined : true}
      inert={!montrer}
      onKeyDown={(event) => {
        if (event.key !== "Escape" || !tiroir) return;
        event.preventDefault();
        event.stopPropagation();
        fermer();
      }}
    >
      <div className="sommaire__entete">
        <p className="sommaire__titre">Sommaire</p>
        {!enMarge ? (
          <button type="button" className="sommaire__fermer" data-fermer onClick={fermer}>
            Fermer
          </button>
        ) : null}
      </div>
      <div ref={corpsRef} className="sommaire__corps">
        <Liste noeuds={arbre} courant={courant} onAller={onAller} />
      </div>
    </nav>
  );

  if (enMarge) return createPortal(panneau, marge);

  return (
    <>
      <div className="sommaire-barre">
        <button
          ref={boutonRef}
          type="button"
          className="bouton"
          aria-expanded={tiroir}
          aria-controls={panneauId}
          aria-label={tiroir ? "Fermer le sommaire" : "Ouvrir le sommaire"}
          onClick={() => setOuvert((v) => !v)}
        >
          Sommaire
        </button>
      </div>
      {tiroir ? (
        <button type="button" className="sommaire-fond" aria-label="Fermer le sommaire" onClick={fermer} />
      ) : null}
      {panneau}
    </>
  );
}
