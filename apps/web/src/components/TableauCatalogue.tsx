"use client";

import Link from "next/link";
import { useId, useState } from "react";

import { etiquetteCopieCommentee } from "@/lib/copiesAffichage";
import { familleOuverte, grouperParFamille } from "@/lib/groupesCatalogue";
import type { EpreuveList } from "@/lib/types";

const COLONNES = ["Épreuve", "Année", "Sujet", "Rapport", "Copie commentée"] as const;

function sujetPresent(ep: EpreuveList): boolean {
  return Boolean(ep.sujet_url || ep.has_sujet || ep.has_sujet_markdown || ep.has_sujet_pdf);
}

function rapportPresent(ep: EpreuveList): boolean {
  return Boolean(ep.rapport_url || ep.has_rapport || ep.has_rapport_markdown || ep.has_rapport_pdf);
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

function CelluleCopie({ ep }: { ep: EpreuveList }) {
  const label = etiquetteCopieCommentee(ep);
  if (!label) return <Tiret />;
  return (
    <Link href={`/epreuves/${ep.slug}`} className="capsule">
      {label}
    </Link>
  );
}

function Chevron({ ouvert }: { ouvert: boolean }) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width="12"
      height="12"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      className={ouvert ? "rotate-0" : "-rotate-90"}
    >
      <path d="m6 9 6 6 6-6" />
    </svg>
  );
}

function LigneEpreuve({ ep }: { ep: EpreuveList }) {
  return (
    <tr className="border-b border-[#ededed] bg-white last:border-b-0 hover:bg-[#efefef]">
      <td className="px-3 py-2 pl-4 align-middle">
        <Link href={`/epreuves/${ep.slug}`} className="hover:underline">
          <span className="font-medium text-[#0a0a0a]">{ep.matiere}</span>
          <span className="ml-2 text-[#737373]">
            {ep.concours} · {ep.filiere}
          </span>
        </Link>
      </td>
      <td className="px-3 py-2 align-middle whitespace-nowrap text-[#0a0a0a] tabular-nums">{ep.annee}</td>
      <td className="px-3 py-2 align-middle whitespace-nowrap">
        {sujetPresent(ep) ? <LienPiece href={`/epreuves/${ep.slug}?doc=sujet`} label="Sujet" /> : <Tiret />}
      </td>
      <td className="px-3 py-2 align-middle whitespace-nowrap">
        {rapportPresent(ep) ? (
          <LienPiece href={`/epreuves/${ep.slug}?doc=rapport`} label="Rapport" />
        ) : (
          <Tiret />
        )}
      </td>
      <td className="px-3 py-2 pr-4 align-middle whitespace-nowrap">
        <CelluleCopie ep={ep} />
      </td>
    </tr>
  );
}

function GroupeFamille({ famille, epreuves }: { famille: string; epreuves: EpreuveList[] }) {
  const [ouvert, setOuvert] = useState(() => familleOuverte(epreuves));
  const corps = useId();
  const nombre = epreuves.length;
  return (
    <tbody id={corps}>
      <tr className="border-b border-[#ededed] bg-[#fafafa]">
        <th colSpan={COLONNES.length} scope="rowgroup" className="p-0 text-left font-normal">
          <button
            type="button"
            className="flex w-full items-center gap-2 px-4 py-2 text-left text-[13px] font-medium text-[#0a0a0a]"
            aria-expanded={ouvert}
            aria-controls={corps}
            onClick={() => setOuvert((valeur) => !valeur)}
          >
            <Chevron ouvert={ouvert} />
            <span>{famille}</span>
            <span className="font-mono text-[11px] font-normal text-[#8a8a8a] tabular-nums">{nombre}</span>
            <span className="sr-only">{nombre === 1 ? "épreuve" : "épreuves"}</span>
          </button>
        </th>
      </tr>
      {ouvert ? epreuves.map((ep) => <LigneEpreuve key={ep.slug} ep={ep} />) : null}
    </tbody>
  );
}

/**
 * Annuaire dense, groupé par concours. Le tableau défile dans sa zone ;
 * l'en-tête de colonnes y reste visible. Une famille avec une copie
 * commentée est ouverte ; les autres ne montrent que leur nom et leur effectif.
 */
export function TableauCatalogue({ epreuves }: { epreuves: EpreuveList[] }) {
  const groupes = grouperParFamille(epreuves);
  return (
    <div className="h-full overflow-auto rounded-lg border border-[#ededed] bg-white">
      <table className="w-full min-w-[46rem] border-collapse text-[13px] leading-tight" aria-label="Catalogue">
        <thead className="sticky top-0 z-10 bg-white shadow-[0_1px_0_#ededed]">
          <tr>
            {COLONNES.map((colonne) => (
              <th
                key={colonne}
                scope="col"
                className="px-3 py-2 text-left font-mono text-[10px] font-medium tracking-[0.12em] text-[#8a8a8a] uppercase first:pl-4 last:pr-4"
              >
                {colonne}
              </th>
            ))}
          </tr>
        </thead>
        {groupes.map((groupe) => (
          <GroupeFamille
            key={`${groupe.famille}:${familleOuverte(groupe.epreuves) ? "1" : "0"}:${groupe.epreuves.map((ep) => ep.slug).join("|")}`}
            famille={groupe.famille}
            epreuves={groupe.epreuves}
          />
        ))}
      </table>
    </div>
  );
}
