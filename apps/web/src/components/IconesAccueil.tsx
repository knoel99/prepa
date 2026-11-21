// Icônes de l'accueil, dessinées à la main (composant serveur, trait `currentColor`).

type Props = { className?: string };

const TRAIT = {
  fill: "none",
  stroke: "currentColor",
  strokeLinecap: "round",
  strokeLinejoin: "round",
} as const;

/** Flèche → : cartes d'épreuve, schéma de la méthode (tournée à 90° au téléphone). */
export function IconeFleche({ className }: Props) {
  return (
    <svg
      className={className}
      viewBox="0 0 24 24"
      width="20"
      height="20"
      aria-hidden="true"
      focusable="false"
      strokeWidth="1.8"
      {...TRAIT}
    >
      <path d="M5 12h13" />
      <path d="M13 7l5 5-5 5" />
    </svg>
  );
}
