export type TonPastille = "accent" | "neutre" | "jury" | "ia";

/** Étiquette en pilule. `jury` (sanguine) marque le rapport du jury, `ia` (tirets) ce que rédige l'IA. */
export function Pastille({ ton = "neutre", children }: { ton?: TonPastille; children: React.ReactNode }) {
  return <span className={`pastille pastille--${ton}`}>{children}</span>;
}
