import Link from "next/link";

import type { EpreuveList } from "@/lib/types";

const LIEN =
  "underline decoration-[#e0e0e0] underline-offset-2 hover:decoration-[#0a0a0a]";

/** Passe à l'épreuve précédente ou suivante de la même famille. */
export function VoisinesEpreuve({
  precedente,
  suivante,
}: {
  precedente: EpreuveList | null;
  suivante: EpreuveList | null;
}) {
  if (!precedente && !suivante) return null;
  return (
    <nav
      className="mt-3 flex items-baseline justify-between gap-4 text-[13px]"
      aria-label="Épreuves de la même famille"
    >
      {precedente ? (
        <Link href={`/epreuves/${precedente.slug}`} className={LIEN}>
          ← {precedente.matiere} {precedente.annee}
        </Link>
      ) : (
        <span />
      )}
      {suivante ? (
        <Link href={`/epreuves/${suivante.slug}`} className={`${LIEN} text-right`}>
          {suivante.matiere} {suivante.annee} →
        </Link>
      ) : (
        <span />
      )}
    </nav>
  );
}
