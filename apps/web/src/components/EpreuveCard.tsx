import Link from "next/link";
import type { EpreuveList } from "@/lib/types";

// Une « pièce » du dossier : énoncé, rapport ou corrigé.
// Disponible → lien ; absente → libellé grisé, inerte.
function Piece({
  label,
  href,
  fleche,
  accent,
  disponible,
  externe,
}: {
  label: string;
  href: string;
  fleche: "↗" | "→";
  accent?: boolean;
  disponible: boolean;
  externe?: boolean;
}) {
  const classe = accent ? "text-marge" : "text-ink-2";
  if (!disponible) {
    return (
      <span className="mono text-xs text-ink-2/40" aria-disabled>
        {label} —
      </span>
    );
  }
  if (externe) {
    return (
      <a href={href} target="_blank" rel="noopener" className={`mono text-xs ${classe} transition hover:opacity-70`}>
        {label} {fleche}
      </a>
    );
  }
  return (
    <Link href={href} className={`mono text-xs ${classe} transition hover:opacity-70`}>
      {label} {fleche}
    </Link>
  );
}

export function EpreuveCard({ ep }: { ep: EpreuveList }) {
  const aCopie = ep.nb_copies > 0;
  const labelCopie = ep.has_corrige ? "Corrigé" : "Copie IA";

  return (
    <div className="paper rounded-[3px] px-4 py-3.5">
      <Link href={`/epreuves/${ep.slug}`} className="group flex items-center gap-4">
        <span className="mono shrink-0 text-2xl font-semibold tabular-nums text-encre">
          {ep.annee}
        </span>
        <span className="h-9 w-px bg-rule" aria-hidden />
        <div className="min-w-0 flex-1">
          <p className="eyebrow eyebrow--muted truncate">
            {ep.concours} · {ep.filiere}
          </p>
          <p className="mt-0.5 truncate font-serif text-lg font-semibold text-ink group-hover:text-encre">
            {ep.matiere}
          </p>
        </div>
        {ep.has_corrige ? (
          <span className="stamp !text-[0.6rem]">✓ Corrigé — vu jury</span>
        ) : aCopie ? (
          <span className="chip !text-[0.62rem]">Copie IA</span>
        ) : (
          <span className="chip !text-[0.62rem] opacity-60">À venir</span>
        )}
      </Link>

      {/* Les pièces du dossier. Ligne légale : l'énoncé n'est pas servi par
          notre API — la page épreuve renvoie au PDF officiel de la banque. */}
      <div className="mt-3 flex flex-wrap items-center gap-x-4 gap-y-1.5 border-t border-rule pt-3">
        <Piece
          label="Énoncé"
          href={`/epreuves/${ep.slug}`}
          fleche="→"
          disponible={ep.has_sujet}
        />
        <Piece
          label="Rapport"
          href={`/api/catalog/epreuves/${ep.slug}/rapport`}
          fleche="↗"
          disponible={ep.has_rapport}
          externe
        />
        <Piece
          label={labelCopie}
          href={`/epreuves/${ep.slug}`}
          fleche="→"
          accent={ep.has_corrige}
          disponible={aCopie}
        />
      </div>
    </div>
  );
}
