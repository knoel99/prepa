import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { CopieViewer } from "@/components/CopieViewer";
import {
  dateDepot,
  formatNote,
  libelleStatut,
  libelleVoie,
  type DepotDetail,
} from "@/lib/depots";

import { exigerJeton, lireDepot } from "../lecture";

export const metadata: Metadata = {
  title: "Dépôt",
  robots: { index: false, follow: false },
};

export const dynamic = "force-dynamic";

export default async function PageDepot({ params }: { params: Promise<{ id: string }> }) {
  const { id: brut } = await params;
  if (!/^[1-9]\d{0,11}$/.test(brut)) notFound();
  const id = Number(brut);
  const access = await exigerJeton(`/compte/depots/${id}`);
  let depot: DepotDetail | null;
  try {
    depot = await lireDepot(access, id);
  } catch {
    return (
      <div className="mx-auto max-w-3xl px-6 py-12">
        <h1 className="font-serif text-3xl tracking-tight">Dépôt</h1>
        <p className="mt-4 text-sm text-[#6b2d2d]" role="alert">
          Ce dépôt n&apos;a pas pu être lu. Réessayez.
        </p>
      </div>
    );
  }
  if (!depot) notFound();
  const verdict = depot.verdict;

  return (
    <div className="mx-auto max-w-3xl px-6 py-12">
      <p>
        <Link
          href="/compte/depots"
          className="text-neutral-500 underline decoration-neutral-300 underline-offset-2"
        >
          ← Mes dépôts
        </Link>
      </p>
      <h1 className="mt-4 font-serif text-3xl tracking-tight">Dépôt</h1>
      <p className="mt-4 text-neutral-600">
        <Link
          href={`/epreuves/${depot.epreuve_slug}`}
          className="underline decoration-neutral-300 underline-offset-2"
        >
          {depot.epreuve_slug}
        </Link>
        {" · "}
        {libelleVoie(depot.voie)} · {libelleStatut(depot.statut)} · {dateDepot(depot.cree_le)}
      </p>

      {depot.statut === "en_file" || depot.statut === "en_cours" ? (
        <div className="mt-8 max-w-xl border border-neutral-300 px-4 py-3 text-sm">
          <p>{libelleStatut(depot.statut)}. La notation n&apos;est pas encore disponible.</p>
          <p className="mt-2">
            <Link href={`/compte/depots/${depot.id}`} className="underline">
              Actualiser
            </Link>
          </p>
        </div>
      ) : null}

      {depot.statut === "echec" ? (
        <p className="mt-8 max-w-xl text-sm text-[#6b2d2d]" role="alert">
          {depot.erreur || "La notation n'a pas abouti."}
        </p>
      ) : null}

      {depot.statut === "note" && verdict ? (
        <section className="mt-8">
          {verdict.indicatif ? (
            <p className="max-w-xl border border-neutral-300 px-4 py-3 text-sm">
              Notation indicative. Le moteur placeholder ne juge pas le fond : il structure le
              barème 6+1 en attendant un correcteur modèle.
            </p>
          ) : null}
          <p className="mt-6 text-lg">
            Score qualité : {formatNote(verdict.score_qualite_20)} / 20
          </p>
          <p className="mt-2 text-sm text-neutral-600">
            Note jury :{" "}
            {verdict.note_jury == null
              ? "non estimée (correcteur modèle non branché)."
              : `${formatNote(verdict.note_jury, 0)} / 20`}
          </p>
          <p className="mt-1 text-sm text-neutral-600">
            Fidélité au rapport :{" "}
            {verdict.fidelite == null
              ? "— (le rapport du jury n'est pas injecté dans cette passe)."
              : `${verdict.fidelite} / 10`}
          </p>
          <table className="mt-6 w-full border-collapse text-sm">
            <thead>
              <tr className="border-b border-neutral-300 text-left">
                <th className="py-2 pr-3 font-medium">Critère</th>
                <th className="py-2 pr-3 font-medium">Poids</th>
                <th className="py-2 font-medium">Note /10</th>
              </tr>
            </thead>
            <tbody>
              {verdict.criteres.map((critere) => (
                <tr key={critere.nom} className="border-b border-neutral-200 align-top">
                  <td className="py-2 pr-3">
                    <div>{critere.nom}</div>
                    {critere.commentaire ? (
                      <div className="mt-1 text-neutral-500">{critere.commentaire}</div>
                    ) : null}
                  </td>
                  <td className="py-2 pr-3">{critere.poids} %</td>
                  <td className="py-2">{critere.note}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {verdict.synthese ? <p className="mt-6 max-w-xl text-sm">{verdict.synthese}</p> : null}
        </section>
      ) : null}

      <section className="mt-10">
        <h2 className="font-serif text-xl">Copie déposée</h2>
        <div className="mt-4">
          <CopieViewer contenu={depot.contenu} />
        </div>
      </section>
    </div>
  );
}
