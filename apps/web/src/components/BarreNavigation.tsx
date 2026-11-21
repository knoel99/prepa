"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useId, useRef, useState } from "react";

import { deconnecter } from "@/app/compte/actions";
import {
  HREF_CATALOGUE,
  HREF_COMPTE,
  HREF_CONNEXION,
  HREF_SOUTENIR,
  LIBELLE_SOUTENIR,
  LIENS_NAV,
  PLACEHOLDER_RECHERCHE,
} from "@/lib/accueil";
import { ariaCourant, type SectionRail } from "@/lib/sectionRail";
import type { ChoixTheme } from "@/lib/theme";

import { SelecteurTheme, useChoixThemePartage } from "./SelecteurTheme";
import { MARQUE } from "@/lib/marque";

function IconeMenu({ ouvert }: { ouvert: boolean }) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width="18"
      height="18"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      aria-hidden="true"
    >
      {ouvert ? (
        <>
          <path d="M6 6 18 18" />
          <path d="M18 6 6 18" />
        </>
      ) : (
        <>
          <path d="M4 7h16" />
          <path d="M4 12h16" />
          <path d="M4 17h16" />
        </>
      )}
    </svg>
  );
}

function Loupe({ taille = 15 }: { taille?: number }) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width={taille}
      height={taille}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      aria-hidden="true"
    >
      <circle cx="11" cy="11" r="6.5" />
      <path d="m16 16 4.5 4.5" />
    </svg>
  );
}

function Coeur() {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width="13"
      height="13"
      viewBox="0 0 24 24"
      fill="currentColor"
      aria-hidden="true"
    >
      <path d="M12 20.5s-7.5-4.6-9.3-9.1C1.4 8 3.6 4.5 7.1 4.5c2 0 3.5 1.1 4.9 2.8 1.4-1.7 2.9-2.8 4.9-2.8 3.5 0 5.7 3.5 4.4 6.9-1.8 4.5-9.3 9.1-9.3 9.1Z" />
    </svg>
  );
}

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
        <Loupe />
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

export function BarreNavigation({ connecte, theme }: { connecte: boolean; theme: ChoixTheme }) {
  const chemin = usePathname() ?? "";
  const [panneau, setPanneau] = useState<Panneau>(null);
  const [masquee, setMasquee] = useState(false);
  const [choixTheme, setChoixTheme] = useState<ChoixTheme>(theme);
  useChoixThemePartage(setChoixTheme);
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
    setMasquee(false);
  }

  useEffect(() => {
    const contenu = document.getElementById("contenu");
    const barre = racine.current;
    if (!contenu || !barre) return;

    let repere = contenu.scrollTop;
    const suivreDefilement = () => {
      const position = contenu.scrollTop;
      if (position <= barre.offsetHeight) {
        setMasquee(false);
      } else if (Math.abs(position - repere) >= 8) {
        setMasquee(position > repere);
      } else {
        return;
      }
      repere = position;
    };
    contenu.addEventListener("scroll", suivreDefilement, { passive: true });
    return () => contenu.removeEventListener("scroll", suivreDefilement);
  }, [chemin]);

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

  const lienCompte = connecte ? (
    <LienBarre href={HREF_COMPTE} section="compte" chemin={chemin} className="entete__texte">
      Compte
    </LienBarre>
  ) : (
    <LienBarre href={HREF_CONNEXION} section="connexion" chemin={chemin} className="entete__texte">
      Connexion
    </LienBarre>
  );

  return (
    <header className="entete" ref={racine} data-masquee={masquee && !panneau ? "true" : undefined}>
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
        <span className="entete__bureau">{lienCompte}</span>
        <LienBarre href={HREF_CATALOGUE} section="catalogue" chemin={chemin} className="entete__lien entete__mobile">
          Annales
        </LienBarre>
        <LienBarre href={HREF_SOUTENIR} section="soutenir" chemin={chemin} className="capsule entete__cta entete__bureau">
          <Coeur />
          {LIBELLE_SOUTENIR}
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
          <Loupe taille={18} />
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
          <LienBarre href={HREF_SOUTENIR} section="soutenir" chemin={chemin} className="entete__lien">
            {LIBELLE_SOUTENIR}
          </LienBarre>
          {connecte ? (
            <>
              <LienBarre href={HREF_COMPTE} section="compte" chemin={chemin} className="entete__lien">
                Compte
              </LienBarre>
              <form action={deconnecter}>
                <button type="submit" className="entete__sortie entete__sortie--menu">
                  Se déconnecter
                </button>
              </form>
            </>
          ) : (
            <LienBarre href={HREF_CONNEXION} section="connexion" chemin={chemin} className="entete__lien">
              Connexion
            </LienBarre>
          )}
          <SelecteurTheme choix={choixTheme} onChoix={setChoixTheme} className="entete__theme-menu" />
        </nav>
      ) : null}
    </header>
  );
}
