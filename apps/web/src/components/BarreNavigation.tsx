"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useId, useRef, useState } from "react";

import {
  HREF_CATALOGUE,
  HREF_CONTRIBUER,
  HREF_SOUTENIR,
  LIBELLE_CONTRIBUER,
  LIBELLE_SOUTENIR,
  LIENS_NAV,
  PLACEHOLDER_RECHERCHE,
} from "@/lib/accueil";
import { MARQUE } from "@/lib/marque";
import { ariaCourant, type SectionRail } from "@/lib/sectionRail";

import { IconeLoupe, IconeMenu, IconePlus } from "./Icones";

/**
 * Formulaire GET vers le catalogue, avec le paramètre `q` qu'il lit déjà :
 * fonctionne sans JavaScript (la CSP autorise `form-action 'self'`).
 */
function FormulaireRecherche({
  className,
  idChamp,
  champ,
}: {
  className: string;
  idChamp: string;
  champ?: React.Ref<HTMLInputElement>;
}) {
  return (
    <form role="search" aria-label="Rechercher une épreuve" action={HREF_CATALOGUE} method="get" className={className}>
      <label htmlFor={idChamp} className="sr-only">
        Rechercher une épreuve
      </label>
      <span className="entete__recherche-loupe">
        <IconeLoupe />
      </span>
      <input
        ref={champ}
        id={idChamp}
        type="search"
        name="q"
        placeholder={PLACEHOLDER_RECHERCHE}
        className="entete__recherche-champ"
        autoComplete="off"
        enterKeyHint="search"
      />
      <button type="submit" className="sr-only">
        Rechercher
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

type Panneau = "menu" | "recherche" | null;

/**
 * Barre collante du haut (`position: sticky`, la page défile dans le document).
 * `soutenir` : un lien de don est configuré (`lib/don.ts`) ; sinon, pas de lien Soutenir.
 */
export function BarreNavigation({ soutenir }: { soutenir: boolean }) {
  const chemin = usePathname() ?? "";
  const [panneau, setPanneau] = useState<Panneau>(null);
  const racine = useRef<HTMLElement>(null);
  const burger = useRef<HTMLButtonElement>(null);
  const loupe = useRef<HTMLAnchorElement>(null);
  const champMobile = useRef<HTMLInputElement>(null);
  const menuId = useId();
  const rechercheId = useId();
  const [cheminPanneau, setCheminPanneau] = useState(chemin);
  if (chemin !== cheminPanneau) {
    setCheminPanneau(chemin);
    setPanneau(null);
  }

  useEffect(() => {
    if (panneau === "recherche") champMobile.current?.focus();
  }, [panneau]);

  useEffect(() => {
    if (panneau === null) return;
    function surCle(event: KeyboardEvent) {
      if (event.key !== "Escape") return;
      const retour = panneau === "menu" ? burger.current : loupe.current;
      setPanneau(null);
      retour?.focus();
    }
    function surPointer(event: PointerEvent) {
      const cible = event.target;
      if (cible instanceof Node && racine.current && !racine.current.contains(cible)) {
        setPanneau(null);
      }
    }
    document.addEventListener("keydown", surCle);
    document.addEventListener("pointerdown", surPointer);
    return () => {
      document.removeEventListener("keydown", surCle);
      document.removeEventListener("pointerdown", surPointer);
    };
  }, [panneau]);

  return (
    <header className="entete" ref={racine}>
      {panneau ? (
        <button
          type="button"
          className="entete__voile"
          aria-label={panneau === "menu" ? "Fermer le menu" : "Fermer la recherche"}
          tabIndex={-1}
          onClick={() => setPanneau(null)}
        />
      ) : null}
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
      <FormulaireRecherche className="entete__recherche" idChamp={`${rechercheId}-bureau`} />
      <div className="entete__actions">
        <LienBarre href={HREF_CATALOGUE} section="catalogue" chemin={chemin} className="entete__lien entete__mobile">
          Annales
        </LienBarre>
        <LienBarre href={HREF_CONTRIBUER} section="contribuer" chemin={chemin} className="capsule entete__cta entete__bureau">
          <IconePlus />
          {LIBELLE_CONTRIBUER}
        </LienBarre>
        {/* Téléphone : un lien vers le catalogue sans JavaScript, le champ sous la barre avec. */}
        <Link
          ref={loupe}
          href={HREF_CATALOGUE}
          className="entete__icone entete__mobile"
          role="button"
          aria-expanded={panneau === "recherche"}
          aria-controls={rechercheId}
          onClick={(event) => {
            event.preventDefault();
            setPanneau((p) => (p === "recherche" ? null : "recherche"));
          }}
          onKeyDown={(event) => {
            // Rôle bouton : Espace l'active aussi (Entrée passe déjà par le clic).
            if (event.key !== " ") return;
            event.preventDefault();
            setPanneau((p) => (p === "recherche" ? null : "recherche"));
          }}
        >
          <IconeLoupe taille={18} />
          <span className="sr-only">{panneau === "recherche" ? "Fermer la recherche" : "Rechercher une épreuve"}</span>
        </Link>
        <button
          ref={burger}
          type="button"
          className="entete__icone entete__mobile"
          aria-expanded={panneau === "menu"}
          aria-controls={menuId}
          onClick={() => setPanneau((p) => (p === "menu" ? null : "menu"))}
        >
          <IconeMenu ouvert={panneau === "menu"} />
          <span className="sr-only">{panneau === "menu" ? "Fermer le menu" : "Ouvrir le menu"}</span>
        </button>
      </div>
      {panneau === "recherche" ? (
        <div id={rechercheId} className="entete__panneau">
          <FormulaireRecherche
            className="entete__recherche entete__recherche--panneau"
            idChamp={`${rechercheId}-mobile`}
            champ={champMobile}
          />
        </div>
      ) : null}
      {panneau === "menu" ? (
        <nav id={menuId} className="entete__panneau entete__menu" aria-label="Menu">
          {LIENS_NAV.filter((lien) => lien.section !== "catalogue").map((lien) => (
            <LienBarre
              key={lien.href}
              href={lien.href}
              section={lien.section}
              chemin={chemin}
              className="entete__lien"
            >
              {lien.libelle}
            </LienBarre>
          ))}
          <LienBarre href={HREF_CONTRIBUER} section="contribuer" chemin={chemin} className="entete__lien">
            {LIBELLE_CONTRIBUER}
          </LienBarre>
          {soutenir ? (
            <LienBarre href={HREF_SOUTENIR} section="soutenir" chemin={chemin} className="entete__lien">
              {LIBELLE_SOUTENIR}
            </LienBarre>
          ) : null}
        </nav>
      ) : null}
    </header>
  );
}
