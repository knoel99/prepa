// Icônes du site, dessinées à la main (trait `currentColor`, viewBox 24×24).

import type { ReactNode } from "react";

import type { ChoixTheme } from "@/lib/theme";

function Icone({
  taille,
  epaisseur = 1.8,
  className,
  children,
}: {
  taille: number;
  epaisseur?: number;
  className?: string;
  children: ReactNode;
}) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width={taille}
      height={taille}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth={epaisseur}
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      focusable="false"
      className={className}
    >
      {children}
    </svg>
  );
}

/** Flèche → : cartes d'épreuve, schéma de la méthode (tournée à 90° au téléphone). */
export function IconeFleche({ className }: { className?: string }) {
  return (
    <Icone taille={20} className={className}>
      <path d="M5 12h13" />
      <path d="M13 7l5 5-5 5" />
    </Icone>
  );
}

export function IconeLoupe({ taille = 15, className }: { taille?: number; className?: string }) {
  return (
    <Icone taille={taille} className={className}>
      <circle cx="11" cy="11" r="6.5" />
      <path d="m16 16 4.5 4.5" />
    </Icone>
  );
}

export function IconeMenu({ ouvert }: { ouvert: boolean }) {
  return (
    <Icone taille={18}>
      {ouvert ? (
        <path d="M6 6 18 18M18 6 6 18" />
      ) : (
        <path d="M4 7h16M4 12h16M4 17h16" />
      )}
    </Icone>
  );
}

export function IconePlus() {
  return (
    <Icone taille={13} epaisseur={2.4}>
      <path d="M12 5v14M5 12h14" />
    </Icone>
  );
}

export function IconeFiltres() {
  return (
    <Icone taille={16} epaisseur={1.7}>
      <path d="M3 6h5m4 0h9M3 12h11m4 0h3M3 18h4m4 0h10M8 3v6m6 0v6m-7 0v6" />
    </Icone>
  );
}

export function IconeChevron({ className }: { className?: string }) {
  return (
    <Icone taille={12} className={className}>
      <path d="m6 9 6 6 6-6" />
    </Icone>
  );
}

/** Glyphe des groupes mis en avant du catalogue. */
export function IconeCoche() {
  return (
    <Icone taille={12} epaisseur={2.2}>
      <path d="M5 12.5 10 17.5 19 7" />
    </Icone>
  );
}

export function IconeTheme({ choix }: { choix: ChoixTheme }) {
  if (choix === "clair") {
    return (
      <Icone taille={15}>
        <circle cx="12" cy="12" r="4" />
        <path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
      </Icone>
    );
  }
  if (choix === "sombre") {
    return (
      <Icone taille={15}>
        <path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z" />
      </Icone>
    );
  }
  return (
    <Icone taille={15}>
      <rect x="3" y="4" width="18" height="12" rx="2" />
      <path d="M8 20h8M12 16v4" />
    </Icone>
  );
}
