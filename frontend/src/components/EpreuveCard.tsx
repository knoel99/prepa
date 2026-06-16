import Link from "next/link";
import type { EpreuveList } from "@/lib/types";

export function EpreuveCard({ ep }: { ep: EpreuveList }) {
  return (
    <Link
      href={`/epreuves/${ep.slug}`}
      className="block rounded-lg border border-stone-200 bg-white p-4 shadow-sm transition hover:border-stone-300 hover:shadow-md"
    >
      <div className="flex items-start justify-between gap-2">
        <div>
          <p className="text-xs font-medium uppercase tracking-wide text-stone-500">
            {ep.concours} · {ep.filiere}
          </p>
          <h2 className="mt-1 font-semibold text-stone-900">
            {ep.matiere} — {ep.annee}
          </h2>
        </div>
        <span className="shrink-0 rounded bg-stone-100 px-2 py-0.5 text-xs text-stone-600">
          {ep.nb_copies} copie{ep.nb_copies > 1 ? "s" : ""}
        </span>
      </div>
      <div className="mt-3 flex gap-2">
        {ep.has_sujet && (
          <span className="rounded-full bg-emerald-50 px-2 py-0.5 text-xs text-emerald-700">
            Sujet
          </span>
        )}
        {ep.has_rapport && (
          <span className="rounded-full bg-sky-50 px-2 py-0.5 text-xs text-sky-700">
            Rapport
          </span>
        )}
      </div>
    </Link>
  );
}