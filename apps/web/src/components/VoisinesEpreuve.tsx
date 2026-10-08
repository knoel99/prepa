import Link from "next/link";

import { libelleMatiere } from "@/lib/libelleMatiere";
import type { EpreuveList } from "@/lib/types";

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
    <nav className="voisines" aria-label="Épreuves de la même famille">
      {precedente ? (
        <Link href={`/epreuves/${precedente.slug}`} className="bouton" rel="prev">
          <span aria-hidden="true">←</span> {libelleMatiere(precedente.matiere)} {precedente.annee}
        </Link>
      ) : null}
      {suivante ? (
        <Link href={`/epreuves/${suivante.slug}`} className="bouton" rel="next">
          {libelleMatiere(suivante.matiere)} {suivante.annee} <span aria-hidden="true">→</span>
        </Link>
      ) : null}
    </nav>
  );
}
