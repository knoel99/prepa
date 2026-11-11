"use client";

import { useEffect } from "react";

import {
  attributTheme,
  CHOIX_THEME,
  cookieTheme,
  couleursTheme,
  LIBELLES_THEME,
  schemaCouleurs,
  type ChoixTheme,
} from "@/lib/theme";

function Icone({ choix }: { choix: ChoixTheme }) {
  const commun = {
    xmlns: "http://www.w3.org/2000/svg",
    width: 15,
    height: 15,
    viewBox: "0 0 24 24",
    fill: "none",
    stroke: "currentColor",
    strokeWidth: 1.8,
    strokeLinecap: "round" as const,
    strokeLinejoin: "round" as const,
    "aria-hidden": true,
  };
  if (choix === "clair") {
    return (
      <svg {...commun}>
        <circle cx="12" cy="12" r="4" />
        <path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
      </svg>
    );
  }
  if (choix === "sombre") {
    return (
      <svg {...commun}>
        <path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z" />
      </svg>
    );
  }
  return (
    <svg {...commun}>
      <rect x="3" y="4" width="18" height="12" rx="2" />
      <path d="M8 20h8M12 16v4" />
    </svg>
  );
}

/** Événement émis à chaque choix : le pied de page et le menu restent d'accord. */
const EVENEMENT_THEME = "bellecopie:theme";

/** Suit les choix faits par un autre sélecteur de la page. */
export function useChoixThemePartage(surChoix: (choix: ChoixTheme) => void) {
  useEffect(() => {
    function ecouter(event: Event) {
      surChoix((event as CustomEvent<ChoixTheme>).detail);
    }
    window.addEventListener(EVENEMENT_THEME, ecouter);
    return () => window.removeEventListener(EVENEMENT_THEME, ecouter);
  }, [surChoix]);
}

/** Pose le thème sur `<html>` sans recharger, mémorise le cookie, met à jour les méta. */
export function appliquerTheme(choix: ChoixTheme) {
  const racine = document.documentElement;
  const attribut = attributTheme(choix);
  if (attribut) racine.dataset.theme = attribut;
  else delete racine.dataset.theme;
  document.cookie = cookieTheme(choix, window.location.protocol === "https:");

  document.querySelector('meta[name="color-scheme"]')?.setAttribute("content", schemaCouleurs(choix));
  document.querySelectorAll('meta[name="theme-color"]').forEach((meta) => meta.remove());
  for (const { media, color } of couleursTheme(choix)) {
    const meta = document.createElement("meta");
    meta.name = "theme-color";
    meta.content = color;
    if (media) meta.media = media;
    document.head.appendChild(meta);
  }
  window.dispatchEvent(new CustomEvent(EVENEMENT_THEME, { detail: choix }));
}

/**
 * Trois boutons à bascule (`aria-pressed`) dans un groupe nommé : Système,
 * Clair, Sombre. Contrôlé : le pied de page et le menu téléphone gardent
 * chacun le choix (initialisé depuis le cookie lu par le layout serveur),
 * accordés par `useChoixThemePartage`.
 */
export function SelecteurTheme({
  choix,
  onChoix,
  className,
}: {
  choix: ChoixTheme;
  onChoix: (choix: ChoixTheme) => void;
  className?: string;
}) {
  return (
    <div role="group" aria-label="Thème d'affichage" className={`selecteur-theme ${className ?? ""}`.trim()}>
      {CHOIX_THEME.map((option) => (
        <button
          key={option}
          type="button"
          className="selecteur-theme__option"
          aria-pressed={choix === option}
          title={`Thème : ${LIBELLES_THEME[option]}`}
          onClick={() => {
            appliquerTheme(option);
            onChoix(option);
          }}
        >
          <Icone choix={option} />
          <span className="selecteur-theme__libelle">{LIBELLES_THEME[option]}</span>
        </button>
      ))}
    </div>
  );
}
