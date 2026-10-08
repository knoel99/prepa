import type { Metadata } from "next";
import Link from "next/link";

import { dateDepot, hrefDepot, hrefNouveauDepot, libelleStatut, formatNote } from "@/lib/depots";

import { exigerJeton, listerDepots } from "./lecture";

export const metadata: Metadata = {
  title: "Mes dépôts",
  description: "Copies déposées et notation indicative.",
  robots: { index: false, follow: false },
};

export const dynamic = "force-dynamic";

export default async function PageDepots() {
  const access = await exigerJeton("/compte/depots");
  let depots;
  try {
    depots = await listerDepots(access);
  } catch {
    depots = null;
  }

  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Mes dépôts</h1>
      <p className="mt-4 max-w-xl text-gris">
        Une copie déposée sur une épreuve du catalogue, notée sur le barème 6+1. La voie IA est
        ouverte. La voie expert humain ne l&apos;est pas encore.
      </p>
      <p className="mt-6">
        <Link className="bouton inline-flex items-center" href={hrefNouveauDepot()}>
          Déposer une copie
        </Link>
      </p>
      {depots === null ? (
        <p className="mt-8 text-sm text-danger" role="alert">
          Les dépôts n&apos;ont pas pu être lus. Réessayez.
        </p>
      ) : depots.length === 0 ? (
        <p className="mt-8 max-w-xl text-sm text-gris">
          Aucune copie déposée. Ouvrez une épreuve du catalogue, puis « Déposer ma copie ».
        </p>
      ) : (
        <ul className="mt-8 divide-y divide-filet border-y border-filet">
          {depots.map((depot) => (
            <li key={depot.id} className="flex flex-wrap items-baseline justify-between gap-2 py-3">
              <div>
                <Link href={hrefDepot(depot.id)} className="lien">
                  {depot.epreuve_slug}
                </Link>
                <p className="text-sm text-gris">
                  {libelleStatut(depot.statut)} · {dateDepot(depot.cree_le)}
                </p>
              </div>
              {depot.statut === "note" ? (
                <p className="text-sm">{formatNote(depot.score_qualite_20)} / 20</p>
              ) : null}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
