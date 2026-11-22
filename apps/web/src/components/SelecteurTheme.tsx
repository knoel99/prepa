"use client";

import { useLayoutEffect, useState, useSyncExternalStore } from "react";

import {
  attributTheme,
  CHOIX_THEME,
  CHOIX_THEME_DEFAUT,
  CLE_THEME,
  COULEUR_FOND_CLAIR,
  COULEUR_FOND_SOMBRE,
  LIBELLES_THEME,
  lireChoixTheme,
  schemaCouleurs,
  type ChoixTheme,
} from "@/lib/theme";

import { IconeTheme } from "./Icones";

function choixMemorise(): ChoixTheme {
  try {
    return lireChoixTheme(localStorage.getItem(CLE_THEME));
  } catch {
    return CHOIX_THEME_DEFAUT;
  }
}

function sansAbonnement() {
  return () => {};
}

/**
 * Pose le thème sur `<html>` et accorde les méta `color-scheme` et `theme-color`.
 * Les méta appartiennent à React (métadonnées du layout) : on change leur contenu,
 * jamais les nœuds. Un choix forcé donne la même couleur aux deux `theme-color`.
 */
function appliquerTheme(choix: ChoixTheme) {
  const racine = document.documentElement;
  const attribut = attributTheme(choix);
  if (attribut) racine.dataset.theme = attribut;
  else delete racine.dataset.theme;
  document.querySelector('meta[name="color-scheme"]')?.setAttribute("content", schemaCouleurs(choix));
  for (const meta of document.querySelectorAll<HTMLMetaElement>('meta[name="theme-color"]')) {
    const sombre = choix === "sombre" || (choix === "systeme" && meta.media.includes("dark"));
    meta.content = sombre ? COULEUR_FOND_SOMBRE : COULEUR_FOND_CLAIR;
  }
}

/**
 * Trois boutons à bascule (`aria-pressed`) dans un groupe nommé : Système, Clair,
 * Sombre. Le choix vit dans `localStorage` ; le script du layout l'applique avant
 * la peinture, ce composant le relit après l'hydratation (le serveur ne le connaît pas).
 */
export function SelecteurTheme({ className }: { className?: string }) {
  const memorise = useSyncExternalStore(sansAbonnement, choixMemorise, () => CHOIX_THEME_DEFAUT);
  const [clique, setClique] = useState<ChoixTheme | null>(null);
  const choix = clique ?? memorise;

  // Méta `theme-color` d'un choix forcé, et `data-theme` effacé par le remontage
  // de développement (Strict Mode) : sans effet visible en production.
  useLayoutEffect(() => {
    appliquerTheme(choixMemorise());
  }, []);

  function choisir(option: ChoixTheme) {
    try {
      localStorage.setItem(CLE_THEME, option);
    } catch {
      // Stockage refusé : le choix vaut pour la page affichée.
    }
    appliquerTheme(option);
    setClique(option);
  }

  return (
    <div role="group" aria-label="Thème d'affichage" className={`selecteur-theme ${className ?? ""}`.trim()}>
      {CHOIX_THEME.map((option) => (
        <button
          key={option}
          type="button"
          className="selecteur-theme__option"
          aria-pressed={choix === option}
          title={`Thème : ${LIBELLES_THEME[option]}`}
          onClick={() => choisir(option)}
        >
          <IconeTheme choix={option} />
          <span className="sr-only">{LIBELLES_THEME[option]}</span>
        </button>
      ))}
    </div>
  );
}
