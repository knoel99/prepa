export type TonPastille = "accent" | "neutre" | "pleine" | "jury" | "ia";

/**
 * Étiquette en pilule. `pleine` est réservée à un seul usage à la fois ;
 * `jury` (sanguine) marque le rapport du jury, `ia` (tirets) ce que rédige l'IA.
 */
export function Pastille({
  ton = "neutre",
  className,
  children,
}: {
  ton?: TonPastille;
  className?: string;
  children: React.ReactNode;
}) {
  const classes = `pastille pastille--${ton}${className ? ` ${className}` : ""}`;
  return <span className={classes}>{children}</span>;
}
