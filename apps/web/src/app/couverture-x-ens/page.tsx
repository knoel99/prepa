import type { Metadata } from "next";
import Link from "next/link";

import { campagne, colonnes, lireBilan, type Ligne } from "./bilan";

import { DEPOT_CORRIGES_URL, MARQUE } from "@/lib/marque";
import { metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Corrigés de Polytechnique et des ENS",
  titrePartage: `Corrigés de Polytechnique et des ENS · ${MARQUE}`,
  description: "Suivi des épreuves, des corrigés signés GPT-6.2 Astra Ultra et de leur vérification sur le site, par session, matière et banque.",
  canonical: "/couverture-x-ens",
});

export const revalidate = 300;
function Tableau({ titre, premiereColonne, lignes, groupe, ecrits }: {
  titre: string;
  premiereColonne: string;
  lignes: Ligne[];
  groupe?: "matiere" | "banque";
  ecrits?: boolean;
}) {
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
            <th scope="row" className="px-2 py-2 text-left font-medium">
              {groupe ? <Link className="lien" prefetch={false} href={{
                pathname: "/couverture-x-ens/epreuves",
                query: { [groupe]: l.nom, ...(ecrits ? { modalite: "écrit" } : {}) },
              }}>{l.nom}</Link> : l.nom}
            </th>
            {colonnes.map(([cle]) => <td className="px-2 py-2 text-right" key={cle}>{l[cle] ?? "—"}</td>)}
          </tr>)}</tbody>
        </table>
      </div>
    </section>
  );
}

function TableauxEcrits({ matieres, banques }: { matieres: Ligne[]; banques: Ligne[] }) {
  return <>
    <Tableau titre="Écrits par matière" premiereColonne="Matière" lignes={matieres} groupe="matiere" ecrits />
    <Tableau titre="Écrits par concours ou banque" premiereColonne="Concours ou banque" lignes={banques} groupe="banque" ecrits />
  </>;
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
          {typeof bilan.sha256_classeur === "string" && /^[a-f0-9]{64}$/.test(bilan.sha256_classeur) && (
            <a className="lien" href={`${DEPOT_CORRIGES_URL}/raw/refs/heads/master/campagnes/x-ens/bilans/classeurs/bilan-${bilan.sha256_classeur}.xlsx`}>Télécharger le tableau Excel</a>
          )}
          <Link className="lien" href="/couverture-x-ens/epreuves" prefetch={false}>Rechercher une épreuve et sa signature</Link>
          <a className="lien" href={`${DEPOT_CORRIGES_URL}/blob/master/campagnes/x-ens/bilans/${bilan.fichier}`}>Tableau sur GitHub</a>
          <a className="lien" href={`${DEPOT_CORRIGES_URL}/blob/master/campagnes/x-ens/documents-manquants.tsv`}>Documents à retrouver</a>
        </p>
        <Tableau titre="Ensemble des épreuves" premiereColonne="Périmètre" lignes={bilan.perimetres} />
        <p className="mt-2 text-sm text-gris">Une épreuve commune compte une fois. Un fascicule oral peut regrouper plusieurs planches.</p>
        {bilan.toutes_modalites ? <>
          <Tableau titre="Toutes les épreuves par matière" premiereColonne="Matière" lignes={bilan.toutes_modalites.matieres} groupe="matiere" />
          <Tableau titre="Toutes les épreuves par concours ou banque" premiereColonne="Concours ou banque" lignes={bilan.toutes_modalites.banques} groupe="banque" />
          <details className="mt-8">
            <summary className="lien cursor-pointer">Voir le détail des écrits</summary>
            <TableauxEcrits matieres={bilan.matieres} banques={bilan.banques} />
          </details>
        </> : <TableauxEcrits matieres={bilan.matieres} banques={bilan.banques} />}
      </> : <p className="mt-4">Le relevé est temporairement indisponible sur cette page. <a className="lien" href={`${campagne}/bilans`}>Consulter les bilans sur GitHub</a>.</p>}
    </div>
  );
}
