"use client";

import Link from "next/link";
import { useId, useState } from "react";

import { etiquetteCopieCommentee } from "@/lib/copiesAffichage";
import { libelleFiliere } from "@/lib/filieres";
import {
  familleOuverte,
  grouperParFamille,
  organiserAnnuaireEntier,
} from "@/lib/groupesCatalogue";
import type { EpreuveList } from "@/lib/types";

/**
 * Filière reste à gauche. Matière se fige aussi quand les deux colonnes
 * tiennent dans le cadre (voir le conteneur `.catalogue`) ; sinon elle
 * défile avec le reste. Année, Sujet, Rapport et Copie commentée gardent
 * leur largeur.
 */
const COLONNES = [
  { id: "filiere", label: "Filière", classe: "catalogue__filiere", figee: true },
  { id: "matiere", label: "Matière", classe: "catalogue__matiere", figee: false },
  { id: "annee", label: "Année", classe: "catalogue__annee", figee: false },
  { id: "sujet", label: "Sujet", classe: "catalogue__sujet", figee: false },
  { id: "rapport", label: "Rapport", classe: "catalogue__rapport", figee: false },
  { id: "copie", label: "Copie commentée", classe: "catalogue__copie", figee: false },
] as const;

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
  const filiere = libelleFiliere(ep.filiere);
  return (
    <tr className="catalogue__ligne">
      <td className="catalogue__fige catalogue__filiere" title={filiere}>
        {filiere}
      </td>
      <td className="catalogue__matiere">
        <Link
          href={`/epreuves/${ep.slug}`}
          className="catalogue__matiere-lien font-medium text-[#0a0a0a] hover:underline"
          title={ep.matiere}
        >
          {ep.matiere}
        </Link>
      </td>
      <td className="catalogue__annee">{ep.annee}</td>
      <td className="catalogue__sujet">
        {sujetPresent(ep) ? <LienPiece href={`/epreuves/${ep.slug}?doc=sujet`} label="Sujet" /> : <Tiret />}
      </td>
      <td className="catalogue__rapport">
        {rapportPresent(ep) ? (
          <LienPiece href={`/epreuves/${ep.slug}?doc=rapport`} label="Rapport" />
        ) : (
          <Tiret />
        )}
      </td>
      <td className="catalogue__copie">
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
      <tr className={surbrillance ? "catalogue__groupe catalogue__groupe--vive" : "catalogue__groupe"}>
        <th colSpan={COLONNES.length} scope="rowgroup" className="catalogue__groupe-cellule">
          <button
            type="button"
            className={`flex w-full text-left text-[13px] font-medium ${
              surbrillance ? "text-[#168a49]" : "text-[#0a0a0a]"
            }`}
            aria-expanded={ouvert}
            aria-controls={corps}
            onClick={() => setOuvert((valeur) => !valeur)}
          >
            <span className="catalogue__groupe-label">
              <Chevron ouvert={ouvert} />
              <span>{famille}</span>
              <span className="font-mono text-[11px] font-normal text-[#8a8a8a] tabular-nums">{nombre}</span>
              <span className="sr-only">{nombre === 1 ? "épreuve" : "épreuves"}</span>
            </span>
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

type Bloc = {
  cle: string;
  famille: string;
  epreuves: EpreuveList[];
  ouvertParDefaut: boolean;
  surbrillance?: boolean;
};

function CadreCatalogue({ blocs }: { blocs: Bloc[] }) {
  return (
    <div className="catalogue h-full w-full max-w-full overflow-auto border border-[#ededed] bg-white sm:rounded-lg">
      <table className="catalogue__table" aria-label="Catalogue">
        <colgroup>
          {COLONNES.map((colonne) => (
            <col key={colonne.id} className={colonne.classe} />
          ))}
        </colgroup>
        <thead>
          <tr>
            {COLONNES.map((colonne) => (
              <th
                key={colonne.id}
                scope="col"
                className={
                  colonne.figee
                    ? `catalogue__entete catalogue__fige ${colonne.classe}`
                    : `catalogue__entete ${colonne.classe}`
                }
              >
                {colonne.label}
              </th>
            ))}
          </tr>
        </thead>
        {blocs.map((bloc) => (
          <GroupeFamille
            key={bloc.cle}
            famille={bloc.famille}
            epreuves={bloc.epreuves}
            ouvertParDefaut={bloc.ouvertParDefaut}
            surbrillance={bloc.surbrillance}
          />
        ))}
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
 * Le tableau est le même au téléphone et au bureau. Filière reste visible.
 * Matière se fige à côté quand les deux tiennent dans le cadre. Année, sujet,
 * rapport et copie commentée gardent leur largeur et se rejoignent en
 * défilant. L'en-tête de colonnes reste visible au défilement vertical.
 * L'accueil (année 2026) ouvre une famille qui a une copie commentée.
 * L'annuaire entier pose les surbrillances puis replie les concours.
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
