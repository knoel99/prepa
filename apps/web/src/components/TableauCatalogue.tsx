"use client";

import Link from "next/link";
import { useId, useState } from "react";

import { DENSITE_CATALOGUE } from "@/lib/arbitrages";
import { etiquetteCopieCommentee } from "@/lib/copiesAffichage";
import { hrefDiscussions, libelleNbFils, nbFils as lireNbFils } from "@/lib/discussions";
import { libelleFiliere } from "@/lib/filieres";
import { ANNEE_DEFAUT } from "@/lib/filtres";
import {
  familleOuverte,
  grouperParFamille,
  organiserAnnuaireEntier,
} from "@/lib/groupesCatalogue";
import { libelleMatiere } from "@/lib/libelleMatiere";
import { formaterVues } from "@/lib/vues";
import type { CompteursDiscussions, EpreuveList } from "@/lib/types";

import { Pastille } from "./Pastille";

/**
 * Filière, Matière, Année, Sujet, Corrigé IA, Rapport du jury, Discussions.
 * Aucune colonne n'est figée : le tableau, en-têtes compris, défile
 * horizontalement d'un bloc. Filière serre le sigle. Matière serre le nom,
 * avec un plafond : le slug modelisation-de-systemes-physiques-ou-chimiques
 * est coupé, les noms courants restent entiers.
 */
const COLONNES = [
  { id: "filiere", label: "Filière", classe: "catalogue__filiere" },
  { id: "matiere", label: "Matière", classe: "catalogue__matiere" },
  { id: "annee", label: "Année", classe: "catalogue__annee" },
  { id: "sujet", label: "Sujet", classe: "catalogue__sujet" },
  { id: "copie", label: "Corrigé IA", classe: "catalogue__copie" },
  { id: "rapport", label: "Rapport du jury", classe: "catalogue__rapport" },
  { id: "discussions", label: "Discussions", classe: "catalogue__discussions" },
] as const;

function sujetPresent(ep: EpreuveList): boolean {
  return Boolean(ep.sujet_url || ep.has_sujet || ep.has_sujet_markdown || ep.has_sujet_pdf);
}

function rapportPresent(ep: EpreuveList): boolean {
  return Boolean(ep.rapport_url || ep.has_rapport || ep.has_rapport_markdown || ep.has_rapport_pdf);
}

function Tiret() {
  return (
    <span className="catalogue__vide">
      <span aria-hidden="true">—</span>
      <span className="sr-only">non disponible</span>
    </span>
  );
}

function LienPiece({ href, label }: { href: string; label: string }) {
  return (
    <Link href={href} prefetch={false} className="lien">
      {label}
    </Link>
  );
}

function CelluleCopie({ ep }: { ep: EpreuveList }) {
  const label = etiquetteCopieCommentee(ep);
  if (!label) return <Tiret />;
  return (
    <Link href={`/epreuves/${ep.slug}`} prefetch={false} className="pastille pastille--accent">
      {label}
    </Link>
  );
}

/** Rapport absent : la session en cours l'attend encore, les autres n'en auront pas. */
function RapportAbsent({ annee }: { annee: number }) {
  if (String(annee) === ANNEE_DEFAUT) return <Pastille>À paraître</Pastille>;
  return <Tiret />;
}

/** Nombre de fils de l'épreuve (`GET compteurs/`), lien vers l'onglet Discussions. */
function CelluleDiscussions({ slug, nombre }: { slug: string; nombre: number }) {
  if (nombre === 0) return <Tiret />;
  return (
    <Link
      href={hrefDiscussions(slug)}
      prefetch={false}
      className="lien tabular-nums"
      title={libelleNbFils(nombre)}
    >
      {nombre}
      <span className="sr-only"> {nombre === 1 ? "fil de discussion" : "fils de discussion"}</span>
    </Link>
  );
}

function Chevron() {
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
      className="catalogue__groupe-chevron"
    >
      <path d="m6 9 6 6 6-6" />
    </svg>
  );
}

/** Glyphe des groupes mis en avant : une coche, dessinée ici. */
function Coche() {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width="12"
      height="12"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2.2"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
    >
      <path d="M5 12.5 10 17.5 19 7" />
    </svg>
  );
}

function LigneEpreuve({
  ep,
  nbFils,
  repliee = false,
}: {
  ep: EpreuveList;
  nbFils: number;
  repliee?: boolean;
}) {
  const filiere = libelleFiliere(ep.filiere);
  const matiere = libelleMatiere(ep.matiere);
  const vues = formaterVues(ep.nb_vues);
  return (
    <tr className={repliee ? "catalogue__ligne catalogue__ligne--repliee" : "catalogue__ligne"}>
      <td className="catalogue__filiere" title={filiere}>
        {filiere}
      </td>
      <td className="catalogue__matiere">
        <Link
          href={`/epreuves/${ep.slug}`}
          prefetch={false}
          className="catalogue__matiere-lien font-medium text-encre hover:underline"
          title={matiere}
        >
          <span className="catalogue__prefixe">{filiere} · </span>
          {matiere}
        </Link>
        {vues ? <span className="catalogue__vues">{vues}</span> : null}
      </td>
      <td className="catalogue__annee">{ep.annee}</td>
      <td className="catalogue__sujet">
        {sujetPresent(ep) ? <LienPiece href={`/epreuves/${ep.slug}?doc=sujet`} label="Sujet" /> : <Tiret />}
      </td>
      <td className="catalogue__copie">
        <CelluleCopie ep={ep} />
      </td>
      <td className="catalogue__rapport">
        {rapportPresent(ep) ? (
          <LienPiece href={`/epreuves/${ep.slug}?doc=rapport`} label="Rapport du jury" />
        ) : (
          <RapportAbsent annee={ep.annee} />
        )}
      </td>
      <td className="catalogue__discussions">
        <CelluleDiscussions slug={ep.slug} nombre={nbFils} />
      </td>
    </tr>
  );
}

function GroupeFamille({
  famille,
  epreuves,
  ouvertParDefaut,
  surbrillance = false,
  compteurs,
}: {
  famille: string;
  epreuves: EpreuveList[];
  ouvertParDefaut: boolean;
  surbrillance?: boolean;
  compteurs: CompteursDiscussions;
}) {
  const [ouvert, setOuvert] = useState(ouvertParDefaut);
  const corps = useId();
  const nombre = epreuves.length;
  return (
    <tbody id={corps}>
      <tr className={surbrillance ? "catalogue__groupe catalogue__groupe--vedette" : "catalogue__groupe"}>
        <th colSpan={COLONNES.length} scope="rowgroup" className="catalogue__groupe-cellule">
          <button
            type="button"
            className="catalogue__groupe-bouton"
            aria-expanded={ouvert}
            aria-controls={corps}
            onClick={() => setOuvert((valeur) => !valeur)}
          >
            <span className="catalogue__groupe-label">
              <Chevron />
              {surbrillance ? <Coche /> : null}
              <span>{famille}</span>
              <span className="catalogue__groupe-nombre">{nombre}</span>
              <span className="sr-only">{nombre === 1 ? "épreuve" : "épreuves"}</span>
            </span>
          </button>
        </th>
      </tr>
      {/* Lignes toujours dans le HTML : une famille repliée les masque en CSS, et
          <noscript> (CadreCatalogue) les rend visibles quand le bouton ne peut pas s'ouvrir. */}
      {epreuves.map((ep) => (
        <LigneEpreuve
          key={ep.slug}
          ep={ep}
          nbFils={lireNbFils(compteurs, ep.slug)}
          repliee={!ouvert}
        />
      ))}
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

function CadreCatalogue({
  blocs,
  compteurs,
}: {
  blocs: Bloc[];
  compteurs: CompteursDiscussions;
}) {
  return (
    <div
      className="catalogue h-full w-full max-w-full overflow-auto rounded-lg border border-filet bg-surface"
      data-densite={DENSITE_CATALOGUE}
    >
      {/* Sans JavaScript, une famille repliée ne peut pas s'ouvrir : tout est déplié. */}
      <noscript>
        <style>{".catalogue__ligne--repliee{display:table-row}"}</style>
      </noscript>
      <table className="catalogue__table" aria-label="Annales corrigées">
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
                className={`catalogue__entete ${colonne.classe}`}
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
            compteurs={compteurs}
          />
        ))}
      </table>
    </div>
  );
}

/**
 * Annuaire sans filtre d'année : deux blocs ouverts (corrigés,
 * puis les autres épreuves de l'année la plus récente), ensuite chaque
 * concours replié. Une épreuve en surbrillance figure aussi dans son concours.
 */
function blocsAnnuaire(epreuves: EpreuveList[]): Bloc[] {
  const { avecCopie, recentes, familles } = organiserAnnuaireEntier(epreuves);
  const blocs: Bloc[] = [];
  if (avecCopie.length > 0) {
    blocs.push({
      cle: cleGroupe("copie", avecCopie, true),
      famille: "Corrigés",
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
 * Le tableau est le même au téléphone et au bureau : pas de liste empilée,
 * pas de colonne figée. Filière serre le sigle ; Matière serre le nom jusqu'à
 * un plafond. Le reste du tableau, en-têtes compris, défile avec elles.
 * L'en-tête de colonnes reste visible au défilement vertical. L'accueil
 * (année 2026) ouvre une famille qui a un corrigé. L'annuaire entier pose
 * les surbrillances puis replie les concours.
 */
export function TableauCatalogue({
  epreuves,
  nbFils = {},
  annuaireEntier = false,
}: {
  epreuves: EpreuveList[];
  /** Fils visibles par slug ; une épreuve absente n'en a aucun. */
  nbFils?: CompteursDiscussions;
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
  return <CadreCatalogue blocs={blocs} compteurs={nbFils} />;
}
