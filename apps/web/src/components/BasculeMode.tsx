import Link from "next/link";

import { LIBELLES_MODE, MODES_CORRIGE, type ModeCorrige } from "@/lib/corriges";

/**
 * Bascule segmentée Brut | Guidé, en liens (`aria-current`), suivie de sa phrase
 * d'usage. Avec `presents`, un mode non publié reste affiché, désactivé.
 */
export function BasculeMode({
  libelle,
  mode,
  hrefDe,
  usage,
  presents,
}: {
  libelle: string;
  mode: ModeCorrige;
  hrefDe: (mode: ModeCorrige) => string;
  usage: string;
  presents?: Record<ModeCorrige, unknown>;
}) {
  return (
    <div className="bascule-corrige">
      <div className="selecteur" role="group" aria-label={libelle}>
        {MODES_CORRIGE.map((m) =>
          !presents || presents[m] ? (
            <Link
              key={m}
              href={hrefDe(m)}
              aria-current={m === mode ? "page" : undefined}
              className="selecteur__option"
            >
              {LIBELLES_MODE[m]}
            </Link>
          ) : (
            <span
              key={m}
              aria-disabled="true"
              className="selecteur__option selecteur__option--absent"
              title="Pas encore publié pour cette épreuve"
            >
              {LIBELLES_MODE[m]}
            </span>
          ),
        )}
      </div>
      <p className="bascule-corrige__usage">{usage}</p>
    </div>
  );
}
