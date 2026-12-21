"use client";

import Link from "next/link";
import { usePathname, useSearchParams } from "next/navigation";
import { Suspense, useId, useRef } from "react";

import {
  HREF_CATALOGUE,
  HREF_CONTRIBUER,
  HREF_METHODE,
  HREF_SOUTENIR,
  HREF_STATISTIQUES,
  IDS_RECHERCHE_BANDEAU,
  LIBELLE_CONTRIBUER,
  LIBELLE_DON,
  LIBELLE_SOUTENIR,
  LIENS_NAV,
  PLACEHOLDER_RECHERCHE,
  TITRE_CATEGORIES,
} from "@/lib/accueil";
import type { Famille } from "@/lib/banques";
import { hrefFiltres, toutSupprimer } from "@/lib/filtres";
import { MARQUE } from "@/lib/marque";
import { ariaCourant, type SectionRail } from "@/lib/sectionRail";

import { IconeAjout, IconeCoeur, IconeDon, IconeLivre, IconeLoupe, IconeMenu, IconeStatistiques } from "./Icones";
import { SelecteurTheme } from "./SelecteurTheme";

type ProprietesRecherche = { id: string; idChamp: string };

/**
 * Sur le catalogue, la recherche du bandeau est la seule de la page : préremplie avec `q`.
 * Les filtres posés partent avec elle par des champs cachés que la page rattache au
 * formulaire (attribut `form`), ce qui marche aussi sans JavaScript.
 */
function RechercheCatalogue(props: ProprietesRecherche) {
  const sp = useSearchParams();
  const q = usePathname() === HREF_CATALOGUE ? (sp.get("q") ?? "") : "";
  return <FormulaireRecherche {...props} q={q} />;
}

function RechercheBandeau(props: ProprietesRecherche) {
  // `useSearchParams` sur une page prérendue : le champ vide sert d'attente
  // (sans JavaScript, c'est lui qui reste affiché).
  return (
    <Suspense fallback={<FormulaireRecherche {...props} q="" />}>
      <RechercheCatalogue {...props} />
    </Suspense>
  );
}

/** Formulaire GET vers le catalogue (`?q=`) : fonctionne sans JavaScript (`form-action 'self'`). */
function FormulaireRecherche({ id, idChamp, q }: ProprietesRecherche & { q: string }) {
  return (
    <form id={id} role="search" aria-label="Rechercher une épreuve" action={HREF_CATALOGUE} method="get"
      className="entete__recherche">
      <label htmlFor={idChamp} className="sr-only">
        Rechercher une épreuve
      </label>
      <input
        id={idChamp}
        type="search"
        name="q"
        key={q}
        defaultValue={q}
        placeholder={PLACEHOLDER_RECHERCHE}
        className="entete__recherche-champ"
        autoComplete="off"
        enterKeyHint="search"
      />
      <button type="submit" className="entete__recherche-bouton">
        <IconeLoupe taille={18} />
        <span className="sr-only">Rechercher</span>
      </button>
    </form>
  );
}

function LienBarre({
  href,
  section,
  chemin,
  className,
  children,
}: {
  href: string;
  section: SectionRail;
  chemin: string;
  className: string;
  children: React.ReactNode;
}) {
  return (
    <Link href={href} className={className} aria-current={ariaCourant(chemin, href, section)}>
      {children}
    </Link>
  );
}

export type FamilleMenu = { id: Famille; libelle: string };

/** Libellés courts de la ligne des catégories du bureau : les onze tiennent sur une ligne. */
const COURTS: Partial<Record<Famille, string>> = {
  lettres: "Lettres",
  "post-bac": "Post-bac",
  "examens-scolaires": "Bac, brevet",
  "diplomes-professionnels": "Diplômes pro",
  "arts-culture": "Arts",
  "competitions-scolaires": "Compétitions",
};

/**
 * Bandeau du haut. Au téléphone, deux lignes dans un seul `<header>` collant à `top`
 * négatif : la ligne de la marque défile et sort de l'écran, la ligne ☰ + recherche
 * reste collée en haut (CSS seul, aucun écouteur de défilement).
 * Au bureau (≥ 1024 px), à la façon d'un site d'annonces : une seule ligne collée,
 * centrée sur la largeur du contenu (marque, Contribuer, recherche, liens, ☰), puis
 * la ligne des catégories, qui défile avec la page.
 *
 * ☰ ouvre le menu latéral, un `<dialog>` modal (Échap, focus piégé, voile cliquable) ;
 * sans JavaScript, c'est un simple lien vers le catalogue.
 * `soutenir` : un lien de don est configuré (`lib/don.ts`).
 */
export function BarreNavigation({ soutenir, familles }: { soutenir: boolean; familles: readonly FamilleMenu[] }) {
  const chemin = usePathname() ?? "";
  const dialogue = useRef<HTMLDialogElement>(null);
  const menuId = useId();
  const rechercheId = useId();
  const fermer = () => dialogue.current?.close();

  return (
    <>
    <header className="entete">
      <div className="entete__ligne">
      <div className="entete__haut">
        <Link href="/" className="entete__marque">
          {MARQUE}
        </Link>
        <nav className="entete__liens" aria-label="Navigation principale">
          {LIENS_NAV.map((lien) => (
            <LienBarre key={lien.href} href={lien.href} section={lien.section} chemin={chemin} className="entete__lien">
              {lien.libelle}
            </LienBarre>
          ))}
        </nav>
        <LienBarre href={HREF_SOUTENIR} section="soutenir" chemin={chemin} className="capsule entete__cta">
          {LIBELLE_DON}
          <IconeCoeur />
        </LienBarre>
      </div>
      <div className="entete__barre">
        <Link
          href={HREF_CATALOGUE}
          className="entete__icone"
          role="button"
          aria-haspopup="dialog"
          aria-controls={menuId}
          onClick={(event) => {
            event.preventDefault();
            dialogue.current?.showModal();
          }}
          onKeyDown={(event) => {
            // Rôle bouton : Espace l'active aussi (Entrée passe déjà par le clic).
            if (event.key !== " ") return;
            event.preventDefault();
            dialogue.current?.showModal();
          }}
        >
          <IconeMenu taille={24} />
          <span className="sr-only">Ouvrir le menu</span>
        </Link>
        <RechercheBandeau id={IDS_RECHERCHE_BANDEAU[0]} idChamp={`${rechercheId}-champ`} />
      </div>
      </div>

      {/* Un clic sur le voile vise le <dialog> lui-même ; un lien suivi referme le menu. */}
      <dialog
        ref={dialogue}
        id={menuId}
        className="menu-lateral"
        aria-label="Menu"
        onClick={(event) => {
          const cible = event.target;
          if (cible === event.currentTarget || (cible instanceof Element && cible.closest("a"))) fermer();
        }}
      >
        <div className="menu-lateral__contenu">
          <div className="menu-lateral__tete">
            <Link href="/" className="menu-lateral__marque">
              {MARQUE}
            </Link>
            <form method="dialog">
              <button type="submit" className="entete__icone">
                <IconeMenu ouvert taille={22} />
                <span className="sr-only">Fermer le menu</span>
              </button>
            </form>
          </div>
          <nav aria-label="Menu" className="menu-lateral__nav">
            <ul role="list">
              <li>
                <LienBarre href={HREF_CONTRIBUER} section="contribuer" chemin={chemin} className="menu-lateral__ligne">
                  <IconeAjout />
                  {LIBELLE_CONTRIBUER}
                </LienBarre>
              </li>
              <li>
                <LienBarre href={HREF_CATALOGUE} section="catalogue" chemin={chemin} className="menu-lateral__ligne">
                  <IconeLoupe taille={20} />
                  Rechercher
                </LienBarre>
              </li>
            </ul>
            <hr />
            <ul role="list">
              <li>
                <LienBarre href={HREF_METHODE} section="methode" chemin={chemin} className="menu-lateral__ligne">
                  <IconeLivre />
                  Méthode
                </LienBarre>
              </li>
              <li>
                <LienBarre href={HREF_STATISTIQUES} section="statistiques" chemin={chemin} className="menu-lateral__ligne">
                  <IconeStatistiques />
                  Statistiques
                </LienBarre>
              </li>
              {soutenir ? (
                <li>
                  <LienBarre href={HREF_SOUTENIR} section="soutenir" chemin={chemin} className="menu-lateral__ligne">
                    <IconeDon />
                    {LIBELLE_SOUTENIR}
                  </LienBarre>
                </li>
              ) : null}
            </ul>
          </nav>
          <hr />
          <div className="menu-lateral__reglage">
            <span>Thème</span>
            <SelecteurTheme />
          </div>
          <hr />
          {familles.length > 0 ? (
            <nav aria-labelledby={`${menuId}-categories`} className="menu-lateral__categories">
              <h2 id={`${menuId}-categories`} className="menu-lateral__intertitre">
                {TITRE_CATEGORIES}
              </h2>
              <ul role="list">
                {familles.map((famille) => (
                  <li key={famille.id}>
                    <Link href={hrefFiltres({ ...toutSupprimer(), famille: famille.id })} className="menu-lateral__categorie"
                      prefetch={false}>
                      {famille.libelle}
                    </Link>
                  </li>
                ))}
              </ul>
            </nav>
          ) : null}
        </div>
      </dialog>
    </header>
    {familles.length > 0 ? (
      <nav className="entete__categories" aria-label="Catégories de concours">
        <ul role="list">
          {familles.map((famille) => (
            <li key={famille.id}>
              <Link href={hrefFiltres({ ...toutSupprimer(), famille: famille.id })} prefetch={false}
                title={COURTS[famille.id] ? famille.libelle : undefined}>
                {COURTS[famille.id] ?? famille.libelle}
              </Link>
            </li>
          ))}
        </ul>
      </nav>
    ) : null}
    </>
  );
}
