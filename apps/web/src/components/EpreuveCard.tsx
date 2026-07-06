import Link from "next/link";
import type { EpreuveList } from "@/lib/types";

export function EpreuveCard({ ep }: { ep: EpreuveList }) {
  const corrige = ep.has_rapport && ep.nb_copies > 0;
  return (
    <Link
      href={`/epreuves/${ep.slug}`}
      className="paper group flex items-center gap-4 rounded-lg px-4 py-3.5 transition hover:-translate-y-0.5"
    >
      <span className="mono shrink-0 text-2xl font-semibold tabular-nums text-ink">
        {ep.annee}
      </span>
      <span className="h-9 w-px bg-rule" aria-hidden />
      <div className="min-w-0 flex-1">
        <p className="eyebrow truncate">
          {ep.concours} · {ep.filiere}
        </p>
        <p className="mt-0.5 truncate font-serif text-lg font-medium text-ink">
          {ep.matiere}
        </p>
      </div>
      <div className="flex shrink-0 flex-col items-end gap-1.5">
        {corrige ? (
          <span className="stamp !text-[0.6rem]">✓ Corrigé</span>
        ) : ep.nb_copies > 0 ? (
          <span className="chip !text-[0.62rem]">Copie IA</span>
        ) : (
          <span className="chip !text-[0.62rem] opacity-60">À venir</span>
        )}
        <span className="mono text-[0.65rem] text-ink-2">
          {ep.nb_copies} copie{ep.nb_copies > 1 ? "s" : ""}
        </span>
      </div>
    </Link>
  );
}
