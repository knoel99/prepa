import Link from "next/link";
import type { EpreuveList } from "@/lib/types";

const COLONNES = ["Épreuve", "Année", "Sujet", "Rapport", "Copie commentée"] as const;

function sujetPresent(ep: EpreuveList): boolean {
  return Boolean(ep.sujet_url || ep.has_sujet || ep.has_sujet_markdown || ep.has_sujet_pdf);
}

function rapportPresent(ep: EpreuveList): boolean {
  return Boolean(ep.rapport_url || ep.has_rapport || ep.has_rapport_markdown || ep.has_rapport_pdf);
}

function copiePresente(ep: EpreuveList): boolean {
  return ep.has_corrige || ep.nb_copies > 0 || ep.has_copie_markdown || ep.has_copie_pdf;
}

function Tiret() {
  return <span className="text-[#c4c4c4]">—</span>;
}

function LienPiece({ href, label }: { href: string; label: string }) {
  return (
    <Link href={href} className="underline decoration-[#e0e0e0] underline-offset-2 hover:decoration-[#0a0a0a]">
      {label}
    </Link>
  );
}

/** Tableau dense du catalogue : une ligne par épreuve, filets fins, lignes blanches. */
export function TableauCatalogue({ epreuves }: { epreuves: EpreuveList[] }) {
  return (
    <div className="mt-3 overflow-x-auto rounded-lg border border-[#ededed] bg-white">
      <table className="w-full min-w-[46rem] border-collapse text-[13px] leading-tight" aria-label="Catalogue">
        <thead className="bg-white">
          <tr className="border-b border-[#ededed]">
            {COLONNES.map((colonne) => (
              <th
                key={colonne}
                scope="col"
                className="whitespace-nowrap px-3 py-2.5 text-left font-mono text-[10px] font-medium uppercase tracking-[0.12em] text-[#8a8a8a] first:pl-4 last:pr-4"
              >
                {colonne}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {epreuves.map((ep) => (
            <tr key={ep.slug} className="border-b border-[#ededed] bg-white last:border-b-0 hover:bg-[#efefef]">
              <td className="px-3 py-2.5 pl-4 align-middle">
                <Link href={`/epreuves/${ep.slug}`} className="hover:underline">
                  <span className="font-medium text-[#0a0a0a]">{ep.matiere}</span>
                  <span className="ml-2 text-[#737373]">
                    {ep.concours} · {ep.filiere}
                  </span>
                </Link>
              </td>
              <td className="whitespace-nowrap px-3 py-2.5 align-middle tabular-nums text-[#0a0a0a]">
                {ep.annee}
              </td>
              <td className="whitespace-nowrap px-3 py-2.5 align-middle">
                {sujetPresent(ep) ? (
                  <LienPiece href={`/epreuves/${ep.slug}?doc=sujet`} label="Sujet" />
                ) : (
                  <Tiret />
                )}
              </td>
              <td className="whitespace-nowrap px-3 py-2.5 align-middle">
                {rapportPresent(ep) ? (
                  <LienPiece href={`/epreuves/${ep.slug}?doc=rapport`} label="Rapport" />
                ) : (
                  <Tiret />
                )}
              </td>
              <td className="whitespace-nowrap px-3 py-2.5 pr-4 align-middle">
                {copiePresente(ep) ? (
                  <Link href={`/epreuves/${ep.slug}`} className="capsule">
                    Copie commentée
                  </Link>
                ) : (
                  <Tiret />
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
