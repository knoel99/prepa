// Icônes SVG du site (trait `currentColor`, viewBox 24×24), chaînes pures sans React.
import type { ChoixTheme } from "../lib/theme.ts";

function icone(taille: number, contenu: string, epaisseur = 1.8, className?: string): string {
  const cls = className ? ` class="${className}"` : "";
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${taille}" height="${taille}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${epaisseur}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"${cls}>${contenu}</svg>`;
}

export function iconeFleche(className?: string): string {
  return icone(20, `<path d="M5 12h13"/><path d="M13 7l5 5-5 5"/>`, 1.8, className);
}

export function iconeLoupe(taille = 15, className?: string): string {
  return icone(taille, `<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>`, 1.8, className);
}

export function iconeMenu(ouvert = false, taille = 18): string {
  return icone(taille, ouvert ? `<path d="M6 6 18 18M18 6 6 18"/>` : `<path d="M4 7h16M4 12h16M4 17h16"/>`);
}

export function iconeAjout(): string {
  return icone(20, `<rect x="3.5" y="3.5" width="17" height="17" rx="4"/><path d="M12 8v8M8 12h8"/>`);
}

export function iconeLivre(): string {
  return icone(
    20,
    `<path d="M12 6.5C10 5 7 4.5 3.5 5v13c3.5-.5 6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5V5C17 4.5 14 5 12 6.5Z"/><path d="M12 6.5v13"/>`,
  );
}

export function iconeCoeur(taille = 13): string {
  return `<svg width="${taille}" height="${taille}" viewBox="0 0 24 24" fill="#ef4f6b" aria-hidden="true" focusable="false"><path d="M12 21s-7.5-4.6-9.6-9.3C.9 8.3 3 4.5 6.7 4.5c2.2 0 3.7 1.2 5.3 3 1.6-1.8 3.1-3 5.3-3 3.7 0 5.8 3.8 4.3 7.2C19.5 16.4 12 21 12 21Z"/></svg>`;
}

export function iconeStatistiques(): string {
  return icone(20, `<path d="M4 20h16"/><path d="M7 16v-5M12 16V6M17 16v-8"/>`);
}

export function iconeDon(): string {
  return icone(
    20,
    `<circle cx="15" cy="6.5" r="3"/><path d="M3 14h3l4.5 1.5h3a1.5 1.5 0 0 1 0 3H10"/><path d="M13.5 18.5 19 16a1.6 1.6 0 0 1 1.6 2.6L15 21.5H6.5L3 20"/>`,
  );
}

export function iconeFiltres(): string {
  return icone(16, `<path d="M3 6h5m4 0h9M3 12h11m4 0h3M3 18h4m4 0h10M8 3v6m6 0v6m-7 0v6"/>`, 1.7);
}

export function iconeChevron(className?: string): string {
  return icone(12, `<path d="m6 9 6 6 6-6"/>`, 1.8, className);
}

export function iconeTheme(choix: ChoixTheme): string {
  if (choix === "clair") {
    return icone(
      15,
      `<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>`,
    );
  }
  if (choix === "sombre") {
    return icone(15, `<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z"/>`);
  }
  return icone(15, `<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>`);
}
