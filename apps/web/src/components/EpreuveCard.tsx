import Link from "next/link";
import type { EpreuveList } from "@/lib/types";

// Une « pièce » du dossier : sujet, rapport ou corrigé.
// Disponible → lien ; absente → libellé grisé, inerte.
function Piece({
  label,
  href,
  fleche,
  accent,
  disponible,
}: {
  label: string;
  href: string;
  fleche: "↗" | "→";
  accent?: boolean;
  disponible: boolean;
}) {
  const classe = accent ? "text-marge" : "text-ink-2";
  if (!disponible) {
    return (
      <span className="mono text-xs text-ink-2/40" aria-disabled>
        {label} —
      </span>
    );
  }
  const externe = fleche === "↗";
  return (
    <a
      href={href}
      {...(externe ? { target: "_blank", rel: "noopener" } : {})}
      className={`mono text-xs ${classe} transition hover:opacity-70`}
    >
      {label} {fleche}
    </a>
  );
}

export function EpreuveCard({ ep }: { ep: EpreuveList }) {
  const aCopie = ep.nb_copies > 0;
  const labelCopie = ep.has_corrige ? "Corrigé" : "Copie IA";

  return (
    <div className="paper rounded-lg px-4 py-3.5">
      <Link
        href={`/epreuves/${ep.slug}`}
        className="group flex items-center gap-4"
      >
        <span className="mono shrink-0 text-2xl font-semibold tabular-nums text-ink">
          {ep.annee}
        </span>
        <span className="h-9 w-px bg-rule" aria-hidden />
        <div className="min-w-0 flex-1">
          <p className="eyebrow truncate">
            {ep.concours} · {ep.filiere}
          </p>
          <p className="mt-0.5 truncate font-serif text-lg font-medium text-ink group-hover:text-marge">
            {ep.matiere}
          </p>
        </div>
        {ep.has_corrige ? (
          <span className="stamp !text-[0.6rem]">✓ Corrigé vérifié</span>
        ) : aCopie ? (
          <span className="chip !text-[0.62rem]">Copie IA</span>
        ) : (
          <span className="chip !text-[0.62rem] opacity-60">À venir</span>
        )}
      </Link>

      {/* Les trois pièces du dossier, dans l'ordre où elles entrent dans un corrigé. */}
      <div className="mt-3 flex flex-wrap items-center gap-x-4 gap-y-1.5 border-t border-rule pt-3">
        <Piece
          label="Sujet"
          href={`/api/catalog/epreuves/${ep.slug}/sujet`}
          fleche="↗"
          disponible={ep.has_sujet}
        />
        <Piece
          label="Rapport"
          href={`/api/catalog/epreuves/${ep.slug}/rapport`}
          fleche="↗"
          disponible={ep.has_rapport}
        />
        <Piece
          label={labelCopie}
          href={`/epreuves/${ep.slug}#corrige`}
          fleche="→"
          accent={ep.has_corrige}
          disponible={aCopie}
        />
      </div>
    </div>
  );
}
