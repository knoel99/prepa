"use client";

import Link from "next/link";
import { useId, useState } from "react";

import { etiquetteCopieCommentee } from "@/lib/copiesAffichage";
import {
  familleOuverte,
  grouperParFamille,
  organiserAnnuaireEntier,
} from "@/lib/groupesCatalogue";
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

function GroupeFamille({
  famille,
  epreuves,
  ouvertParDefaut,
  surbrillance = false,
}: {
  famille: string;
  epreuves: EpreuveList[];
  ouvertParDefaut: boolean;
  surbrillance?: boolean;
}) {
  const [ouvert, setOuvert] = useState(ouvertParDefaut);
  const corps = useId();
  const nombre = epreuves.length;
  return (
    <tbody id={corps}>
      <tr className={`border-b border-[#ededed] ${surbrillance ? "bg-[#eafaf0]" : "bg-[#fafafa]"}`}>
        <th colSpan={COLONNES.length} scope="rowgroup" className="p-0 text-left font-normal">
          <button
            type="button"
            className={`flex w-full items-center gap-2 px-4 py-2 text-left text-[13px] font-medium ${
              surbrillance ? "text-[#168a49]" : "text-[#0a0a0a]"
            }`}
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

function cleGroupe(famille: string, epreuves: EpreuveList[], ouvert: boolean): string {
  return `${famille}:${ouvert ? "1" : "0"}:${epreuves.map((ep) => ep.slug).join("|")}`;
}

function CadreTableau({ children }: { children: React.ReactNode }) {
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
        {children}
      </table>
    </div>
  );
}

/**
 * Annuaire sans filtre d'année : deux blocs ouverts (copie commentée,
 * puis les autres épreuves de l'année la plus récente), ensuite chaque
 * concours replié. Une épreuve en surbrillance figure aussi dans son concours.
 */
function AnnuaireEntier({ epreuves }: { epreuves: EpreuveList[] }) {
  const { avecCopie, recentes, familles } = organiserAnnuaireEntier(epreuves);
  return (
    <CadreTableau>
      {avecCopie.length > 0 ? (
        <GroupeFamille
          key={cleGroupe("copie", avecCopie, true)}
          famille="Copie commentée"
          epreuves={avecCopie}
          ouvertParDefaut
          surbrillance
        />
      ) : null}
      {recentes.length > 0 ? (
        <GroupeFamille
          key={cleGroupe("recentes", recentes, true)}
          famille="Récentes"
          epreuves={recentes}
          ouvertParDefaut
          surbrillance
        />
      ) : null}
      {familles.map((groupe) => (
        <GroupeFamille
          key={cleGroupe(`concours:${groupe.famille}`, groupe.epreuves, false)}
          famille={groupe.famille}
          epreuves={groupe.epreuves}
          ouvertParDefaut={false}
        />
      ))}
    </CadreTableau>
  );
}

/**
 * Annuaire dense, groupé par concours. Le tableau défile dans sa zone ;
 * l'en-tête de colonnes y reste visible. Sans filtre d'année, les
 * surbrillances précèdent des concours repliés. Une année choisie garde
 * l'ouverture d'une famille qui a une copie commentée.
 */
export function TableauCatalogue({
  epreuves,
  annuaireEntier = false,
}: {
  epreuves: EpreuveList[];
  annuaireEntier?: boolean;
}) {
  if (annuaireEntier) return <AnnuaireEntier epreuves={epreuves} />;
  const groupes = grouperParFamille(epreuves);
  return (
    <CadreTableau>
      {groupes.map((groupe) => {
        const ouvert = familleOuverte(groupe.epreuves);
        return (
          <GroupeFamille
            key={cleGroupe(groupe.famille, groupe.epreuves, ouvert)}
            famille={groupe.famille}
            epreuves={groupe.epreuves}
            ouvertParDefaut={ouvert}
          />
        );
      })}
    </CadreTableau>
  );
}
