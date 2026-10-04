"use client";

import Link from "next/link";
import { useId, useState } from "react";

import { libelleBanque } from "@/lib/banques";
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

function LienPiece({ href, label, classe = "" }: { href: string; label: string; classe?: string }) {
  return (
    <Link
      href={href}
      className={`underline decoration-[#e0e0e0] underline-offset-2 hover:decoration-[#0a0a0a] ${classe}`}
    >
      {label}
    </Link>
  );
}

const LIEN_TOUCHE = "inline-flex min-h-8 items-center";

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
            {libelleBanque(ep.concours)} · {ep.filiere}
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

function LigneTelephone({ ep }: { ep: EpreuveList }) {
  return (
    <li className="border-b border-[#ededed] bg-white px-4 py-2 last:border-b-0">
      <Link href={`/epreuves/${ep.slug}`} className="break-words hover:underline">
        <span className="font-medium text-[#0a0a0a]">{ep.matiere}</span>
      </Link>
      <p className="mt-0.5 break-words text-[#737373]">
        {libelleBanque(ep.concours)} · {ep.filiere} ·{" "}
        <span className="text-[#0a0a0a] tabular-nums">{ep.annee}</span>
      </p>
      <div className="mt-1 flex flex-wrap items-center gap-x-4 gap-y-1">
        {sujetPresent(ep) ? (
          <LienPiece href={`/epreuves/${ep.slug}?doc=sujet`} label="Sujet" classe={LIEN_TOUCHE} />
        ) : (
          <Tiret />
        )}
        {rapportPresent(ep) ? (
          <LienPiece
            href={`/epreuves/${ep.slug}?doc=rapport`}
            label="Rapport"
            classe={LIEN_TOUCHE}
          />
        ) : (
          <Tiret />
        )}
        <CelluleCopie ep={ep} />
      </div>
    </li>
  );
}

function GroupeTelephone({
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
    <section className="border-b border-[#ededed] last:border-b-0">
      <h2 className="m-0">
        <button
          type="button"
          className={`flex w-full items-center gap-2 px-4 py-2 text-left text-[13px] font-medium ${
            surbrillance ? "bg-[#eafaf0] text-[#168a49]" : "bg-[#fafafa] text-[#0a0a0a]"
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
      </h2>
      {ouvert ? (
        <ul id={corps}>
          {epreuves.map((ep) => (
            <LigneTelephone key={ep.slug} ep={ep} />
          ))}
        </ul>
      ) : null}
    </section>
  );
}

function cleGroupe(famille: string, epreuves: EpreuveList[], ouvert: boolean): string {
  return `${famille}:${ouvert ? "1" : "0"}:${epreuves.map((ep) => ep.slug).join("|")}`;
}

type Bloc = {
  cle: string;
  famille: string;
  epreuves: EpreuveList[];
  ouvertParDefaut: boolean;
  surbrillance?: boolean;
};

function CadreCatalogue({ blocs }: { blocs: Bloc[] }) {
  const groupes = (telephone: boolean) =>
    blocs.map((bloc) =>
      telephone ? (
        <GroupeTelephone
          key={bloc.cle}
          famille={bloc.famille}
          epreuves={bloc.epreuves}
          ouvertParDefaut={bloc.ouvertParDefaut}
          surbrillance={bloc.surbrillance}
        />
      ) : (
        <GroupeFamille
          key={bloc.cle}
          famille={bloc.famille}
          epreuves={bloc.epreuves}
          ouvertParDefaut={bloc.ouvertParDefaut}
          surbrillance={bloc.surbrillance}
        />
      ),
    );
  return (
    <div className="h-full overflow-auto rounded-lg border border-[#ededed] bg-white">
      <div className="sm:hidden" role="region" aria-label="Catalogue">
        {groupes(true)}
      </div>
      <table
        className="hidden w-full min-w-[46rem] border-collapse text-[13px] leading-tight sm:table"
        aria-label="Catalogue"
      >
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
        {groupes(false)}
      </table>
    </div>
  );
}

/**
 * Annuaire sans filtre d'année : deux blocs ouverts (copie commentée,
 * puis les autres épreuves de l'année la plus récente), ensuite chaque
 * concours replié. Une épreuve en surbrillance figure aussi dans son concours.
 */
function blocsAnnuaire(epreuves: EpreuveList[]): Bloc[] {
  const { avecCopie, recentes, familles } = organiserAnnuaireEntier(epreuves);
  const blocs: Bloc[] = [];
  if (avecCopie.length > 0) {
    blocs.push({
      cle: cleGroupe("copie", avecCopie, true),
      famille: "Copie commentée",
      epreuves: avecCopie,
      ouvertParDefaut: true,
      surbrillance: true,
    });
  }
  if (recentes.length > 0) {
    blocs.push({
      cle: cleGroupe("recentes", recentes, true),
      famille: "Récentes",
      epreuves: recentes,
      ouvertParDefaut: true,
      surbrillance: true,
    });
  }
  for (const groupe of familles) {
    blocs.push({
      cle: cleGroupe(`concours:${groupe.famille}`, groupe.epreuves, false),
      famille: groupe.famille,
      epreuves: groupe.epreuves,
      ouvertParDefaut: false,
    });
  }
  return blocs;
}

/**
 * Annuaire groupé par banque affichée.
 * Au bureau, le tableau défile dans sa zone et l'en-tête de colonnes y reste.
 * Sur un téléphone, chaque ligne empile le nom, la banque, l'année, puis
 * Sujet, Rapport et Copie commentée : rien ne demande un défilement horizontal.
 * L'accueil (année 2026) ouvre une famille qui a une copie commentée.
 * L'annuaire entier, toutes les années écrites dans l'adresse, pose les
 * surbrillances puis replie les concours.
 */
export function TableauCatalogue({
  epreuves,
  annuaireEntier = false,
}: {
  epreuves: EpreuveList[];
  annuaireEntier?: boolean;
}) {
  const blocs = annuaireEntier
    ? blocsAnnuaire(epreuves)
    : grouperParFamille(epreuves).map((groupe) => {
        const ouvert = familleOuverte(groupe.epreuves);
        return {
          cle: cleGroupe(groupe.famille, groupe.epreuves, ouvert),
          famille: groupe.famille,
          epreuves: groupe.epreuves,
          ouvertParDefaut: ouvert,
        };
      });
  return <CadreCatalogue blocs={blocs} />;
}
