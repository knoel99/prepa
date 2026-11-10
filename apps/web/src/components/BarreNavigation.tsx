"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useId, useRef, useState } from "react";

import { deconnecter } from "@/app/compte/actions";
import {
  HREF_COMPTE,
  HREF_CONNEXION,
  HREF_INSCRIPTION,
  LIBELLE_CTA,
  LIENS_NAV,
} from "@/lib/accueil";
import { ariaCourant, type SectionRail } from "@/lib/sectionRail";
import type { ChoixTheme } from "@/lib/theme";

import { SelecteurTheme } from "./SelecteurTheme";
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

export function BarreNavigation({ connecte, theme }: { connecte: boolean; theme: ChoixTheme }) {
  const chemin = usePathname() ?? "";
  const [ouvert, setOuvert] = useState(false);
  const [choixTheme, setChoixTheme] = useState<ChoixTheme>(theme);
  const racine = useRef<HTMLElement>(null);
  const burger = useRef<HTMLButtonElement>(null);
  const menuId = useId();
  const [cheminMenu, setCheminMenu] = useState(chemin);
  if (chemin !== cheminMenu) {
    setCheminMenu(chemin);
    setOuvert(false);
  }

  useEffect(() => {
    if (!ouvert) return;
    function surCle(event: KeyboardEvent) {
      if (event.key !== "Escape") return;
      setOuvert(false);
      burger.current?.focus();
    }
    function surPointer(event: PointerEvent) {
      const cible = event.target;
      if (cible instanceof Node && racine.current && !racine.current.contains(cible)) {
        setOuvert(false);
      }
    }
    document.addEventListener("keydown", surCle);
    document.addEventListener("pointerdown", surPointer);
    return () => {
      document.removeEventListener("keydown", surCle);
      document.removeEventListener("pointerdown", surPointer);
    };
  }, [ouvert]);

  return (
    <header className="entete" ref={racine}>
      {ouvert ? (
        <button
          type="button"
          className="entete__voile"
          aria-label="Fermer le menu"
          tabIndex={-1}
          onClick={() => setOuvert(false)}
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
      <div className="entete__actions">
        <SelecteurTheme choix={choixTheme} onChoix={setChoixTheme} className="selecteur-theme--compact entete__theme" />
        {connecte ? (
          <LienBarre href={HREF_COMPTE} section="compte" chemin={chemin} className="entete__texte">
            Compte
          </LienBarre>
        ) : (
          <LienBarre
            href={HREF_CONNEXION}
            section="connexion"
            chemin={chemin}
            className="entete__texte entete__connexion"
          >
            Connexion
          </LienBarre>
        )}
        {connecte ? (
          <form action={deconnecter} className="entete__session">
            <button type="submit" className="entete__sortie">
              Se déconnecter
            </button>
          </form>
        ) : (
          <LienBarre
            href={HREF_INSCRIPTION}
            section="inscription"
            chemin={chemin}
            className="capsule entete__cta"
          >
            {LIBELLE_CTA}
          </LienBarre>
        )}
        <button
          ref={burger}
          type="button"
          className="entete__burger"
          aria-expanded={ouvert}
          aria-controls={menuId}
          onClick={() => setOuvert((valeur) => !valeur)}
        >
          <IconeMenu ouvert={ouvert} />
          <span className="sr-only">{ouvert ? "Fermer le menu" : "Ouvrir le menu"}</span>
        </button>
      </div>
      {ouvert ? (
        <nav id={menuId} className="entete__menu" aria-label="Menu">
          {LIENS_NAV.map((lien) => (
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
          {connecte ? (
            <form action={deconnecter}>
              <button type="submit" className="entete__sortie entete__sortie--menu">
                Se déconnecter
              </button>
            </form>
          ) : (
            <LienBarre
              href={HREF_CONNEXION}
              section="connexion"
              chemin={chemin}
              className="entete__lien"
            >
              Connexion
            </LienBarre>
          )}
          <SelecteurTheme choix={choixTheme} onChoix={setChoixTheme} className="entete__theme-menu" />
        </nav>
      ) : null}
    </header>
  );
}
