import type { Metadata } from "next";

import { DEPOT_CORRIGES_URL, MARQUE } from "@/lib/marque";
import { metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Corrigés de Polytechnique et des ENS",
  titrePartage: `Corrigés de Polytechnique et des ENS · ${MARQUE}`,
  description: "Suivi des épreuves, des corrigés signés GPT-6.2 Astra Ultra et de leur vérification sur le site, par session, matière et banque.",
  canonical: "/couverture-x-ens",
});

export const revalidate = 300;
const campagne = `${DEPOT_CORRIGES_URL}/tree/master/campagnes/x-ens`;
const source = "https://raw.githubusercontent.com/knoel99/corriges-concours/master/campagnes/x-ens/bilans/dernier.json";
const colonnes = [
  ["recenses", "Recensés"], ["paires", "Deux éditions sur GitHub"],
  ["complets", "Complets signés"], ["production", "Complets vérifiés sur le site"],
  ["partiels", "Partiels signés"], ["partiels_production", "Partiels vérifiés sur le site"],
  ["schemas", "Schémas des complets"],
] as const;
type Colonne = typeof colonnes[number][0];
type Ligne = { nom: string; partiels_production?: number } & Record<Exclude<Colonne, "partiels_production">, number>;
type Bilan = { date: string; fichier: string; perimetres: Ligne[]; matieres: Ligne[]; banques: Ligne[] };

function lignesValides(lignes: unknown): lignes is Ligne[] {
  return Array.isArray(lignes) && lignes.length > 0 && lignes.every((l) =>
    l && typeof l.nom === "string" && colonnes.every(([cle]) =>
      (cle === "partiels_production" && l[cle] === undefined) || (Number.isSafeInteger(l[cle]) && l[cle] >= 0),
    ),
  );
}

async function lireBilan(): Promise<Bilan | null> {
  try {
    const reponse = await fetch(source, { next: { revalidate }, signal: AbortSignal.timeout(5000) });
    if (!reponse.ok) return null;
    const d = await reponse.json();
    if (!d || typeof d.date !== "string" || !Number.isFinite(Date.parse(d.date)) ||
        typeof d.fichier !== "string" || !/^\d{4}-\d{2}-\d{2}\.tsv$/.test(d.fichier) ||
        ![d.perimetres, d.matieres, d.banques].every(lignesValides)) return null;
    return d;
  } catch {
    return null;
  }
}

function Tableau({ titre, premiereColonne, lignes }: { titre: string; premiereColonne: string; lignes: Ligne[] }) {
  return (
    <section className="mt-8">
      <h2 className="titre-section">{titre}</h2>
      <div className="mt-3 overflow-x-auto" role="region" aria-label={titre} tabIndex={0}>
        <table className="w-full min-w-[52rem] border-collapse text-sm tabular-nums">
          <thead><tr className="border-b text-gris">
            <th scope="col" className="px-2 py-3 text-left">{premiereColonne}</th>
            {colonnes.map(([cle, nom]) => <th scope="col" className="max-w-24 px-2 py-3 text-right align-bottom font-medium" key={cle}>{nom}</th>)}
          </tr></thead>
          <tbody>{lignes.map((l) => <tr key={l.nom} className="border-b">
            <th scope="row" className="px-2 py-2 text-left font-medium">{l.nom}</th>
            {colonnes.map(([cle]) => <td className="px-2 py-2 text-right" key={cle}>{l[cle] ?? "—"}</td>)}
          </tr>)}</tbody>
        </table>
      </div>
    </section>
  );
}

export default async function CouvertureXEns() {
  const bilan = await lireBilan();
  return (
    <div className="cadre mx-auto max-w-5xl">
      <h1 className="titre-page">Corrigés de Polytechnique et des ENS</h1>
      {bilan ? <>
        <p className="mt-4 max-w-3xl text-sm leading-relaxed">Relevé du <time dateTime={bilan.date}>{new Intl.DateTimeFormat("fr-FR", { dateStyle: "long", timeStyle: "short", timeZone: "Europe/Paris" }).format(new Date(bilan.date))}</time> (Paris).
          {" "}La signature GPT-6.2 Astra Ultra atteste la rédaction ou la révision du corrigé brut et du corrigé guidé. La vérification sur le site porte sur les deux textes et leurs deux PDF.</p>
        <p className="mt-3 flex flex-wrap gap-x-5 gap-y-2 text-sm">
          <a className="lien" href={`${DEPOT_CORRIGES_URL}/blob/master/campagnes/x-ens/bilans/${bilan.fichier}`}>Tableau par épreuve sur GitHub</a>
          <a className="lien" href={`${DEPOT_CORRIGES_URL}/blob/master/campagnes/x-ens/documents-manquants.tsv`}>Documents à retrouver</a>
        </p>
        <Tableau titre="Ensemble des épreuves" premiereColonne="Périmètre" lignes={bilan.perimetres} />
        <p className="mt-2 text-sm text-gris">Une épreuve commune compte une fois. Un fascicule oral peut regrouper plusieurs planches.</p>
        <Tableau titre="Écrits par matière" premiereColonne="Matière" lignes={bilan.matieres} />
        <Tableau titre="Écrits par concours ou banque" premiereColonne="Concours ou banque" lignes={bilan.banques} />
      </> : <p className="mt-4">Le relevé est temporairement indisponible sur cette page. <a className="lien" href={`${campagne}/bilans`}>Consulter les bilans sur GitHub</a>.</p>}
    </div>
  );
}
