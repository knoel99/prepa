// Icônes de l'accueil, dessinées à la main (composant serveur, trait `currentColor`).

type Props = { className?: string };

const TRAIT = {
  fill: "none",
  stroke: "currentColor",
  strokeLinecap: "round",
  strokeLinejoin: "round",
} as const;

/** Coche des repères de l'accroche (14 px). */
export function IconeCoche({ className }: Props) {
  return (
    <svg
      className={className}
      viewBox="0 0 16 16"
      width="14"
      height="14"
      aria-hidden="true"
      focusable="false"
      strokeWidth="2"
      {...TRAIT}
    >
      <path d="M3.5 8.5l3 3 6-7" />
    </svg>
  );
}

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

/** Usages du compte : crayon (contribuer), bulle (discussions). */
export function IconeUsage({ id, className }: Props & { id: "contribuer" | "discussions" }) {
  return (
    <svg
      className={className}
      viewBox="0 0 24 24"
      width="20"
      height="20"
      aria-hidden="true"
      focusable="false"
      strokeWidth="1.6"
      {...TRAIT}
    >
      {id === "contribuer" ? (
        <>
          <path d="M4 20h4L19 9l-4-4L4 16v4z" />
          <path d="M13.5 6.5l4 4" />
        </>
      ) : (
        <>
          <path d="M5 5h14a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1h-8l-4 3v-3H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z" />
          <path d="M8 9.5h8M8 12.5h5" />
        </>
      )}
    </svg>
  );
}
