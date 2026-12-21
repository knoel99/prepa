import type { Metadata } from "next";

import { BarresEmpilees, Courbes, Partage } from "@/components/GraphiquesAudience";
import { lireJson } from "@/lib/api";
import { MARQUE } from "@/lib/marque";
import { metaPage } from "@/lib/seo";
import { repartitionRequetes, requetesIa, syntheseAudience, type Classement, type JourAudience, type TableauAudience } from "@/lib/statistiques";

export const metadata: Metadata = metaPage({
  titre: "Statistiques",
  titrePartage: `Statistiques · ${MARQUE}`,
  description: "Fréquentation du site, jour par jour : visiteurs, pages lues, robots d'IA et appels MCP, sans cookie ni traceur.",
  canonical: "/statistiques",
  noindex: true,
});

// Le tableau ne change qu'une fois par nuit (workflow audience.yml).
export const revalidate = 600;

const nombre = new Intl.NumberFormat("fr-FR");
const dateLongue = new Intl.DateTimeFormat("fr-FR", { dateStyle: "full", timeZone: "UTC" });
const dateCourte = new Intl.DateTimeFormat("fr-FR", { day: "numeric", month: "short", timeZone: "UTC" });
const enDate = (jour: string) => new Date(`${jour}T00:00:00Z`);

const somme = (jours: JourAudience[], depuis: string, cle: string) =>
  jours.filter((j) => j.jour >= depuis).reduce((t, j) => t + (Number(j[cle]) || 0), 0);

async function lireTableau(): Promise<TableauAudience | null> {
  try {
    return await lireJson<TableauAudience>("audience/");
  } catch {
    return null; // pas encore de tableau, ou API indisponible : la page le dit
  }
}

function Tuile({ titre, valeur, detail }: { titre: string; valeur: string; detail?: string }) {
  return (
    <div className="rounded-lg border p-4">
      <p className="text-sm text-gris">{titre}</p>
      <p className="mt-1 text-2xl font-semibold tabular-nums">{valeur}</p>
      {detail ? <p className="mt-1 text-xs text-gris">{detail}</p> : null}
    </div>
  );
}

function TableClassement({ titre, colonne, lignes, unite }: {
  titre: string; colonne: string; lignes: Classement; unite: string;
}) {
  return (
    <section className="mt-8">
      <h2 className="titre-section">{titre}</h2>
      {lignes.length === 0 ? <p className="mt-2 text-sm text-gris">Rien sur la période.</p> : (
        <div className="mt-3 overflow-x-auto" role="region" aria-label={titre} tabIndex={0}>
          <table className="w-full border-collapse text-sm tabular-nums">
            <thead><tr className="border-b text-gris">
              <th scope="col" className="px-2 py-2 text-left">{colonne}</th>
              <th scope="col" className="px-2 py-2 text-right">{unite}</th>
            </tr></thead>
            <tbody>{lignes.map((l) => (
              <tr key={l.nom} className="border-b">
                <th scope="row" className="break-all px-2 py-2 text-left font-normal">
                  {l.nom.includes("|") ? l.nom.split("|")[1] : l.nom}
                  {l.libelle ? <span className="ml-2 text-xs text-gris">{l.libelle}</span> : null}
                </th>
                <td className="px-2 py-2 text-right">{nombre.format(l.total)}</td>
              </tr>
            ))}</tbody>
          </table>
        </div>
      )}
    </section>
  );
}

export default async function Statistiques() {
  const tableau = await lireTableau();
  const s = tableau ? syntheseAudience(tableau) : null;
  const d = s?.dernier;
  return (
    <div className="cadre mx-auto max-w-5xl">
      <h1 className="titre-page">Statistiques du site</h1>
      <p className="mt-4 max-w-3xl text-sm leading-relaxed">
        Comptées chaque nuit à partir des journaux de l&apos;hébergeur, sans cookie ni traceur.
        Les adresses IP ne sont ni conservées ni publiées. Jours en temps universel.
      </p>
      {!s || !d ? (
        <p className="mt-6 texte-info">Les statistiques ne sont pas encore disponibles.</p>
      ) : (
        <>
          <p className="mt-2 text-sm text-gris">Dernier jour compté : {dateLongue.format(enDate(d.jour))}.</p>
          <div className="mt-6 grid grid-cols-2 gap-3 sm:grid-cols-3">
            <Tuile titre="Visiteurs" valeur={nombre.format(d.visiteurs)}
              detail={s.veille ? `${nombre.format(s.veille.visiteurs)} la veille` : undefined} />
            <Tuile titre="Pages lues" valeur={nombre.format(d.pages_chargees)}
              detail={`Au plus ${nombre.format(d.visiteurs_plafond)} navigateurs`} />
            <Tuile titre="Téléchargements" valeur={nombre.format(d.telechargements)} detail="PDF et LaTeX" />
            <Tuile titre="Requêtes de robots d'IA" valeur={nombre.format(requetesIa(d))}
              detail={`Sur ${nombre.format(d.requetes)} requêtes en tout`} />
            <Tuile titre="Appels au serveur MCP" valeur={nombre.format(d.mcp)}
              detail={`${nombre.format(d.mcp_outils_appeles)} outils appelés`} />
            <Tuile titre="Temps de réponse (95 %)" valeur={d.temps_p95_ms == null ? "—" : `${nombre.format(d.temps_p95_ms)} ms`}
              detail={`${nombre.format(d.http_5xx)} erreurs serveur`} />
          </div>
          <Courbes titre="Visiteurs par jour" jours={s.jours} series={[
            { libelle: "Visiteurs", couleur: "var(--serie-1)", valeur: (j) => j.visiteurs },
          ]} />
          <Courbes titre="Pages lues par jour" jours={s.jours} series={[
            { libelle: "Pages lues", couleur: "var(--serie-1)", valeur: (j) => j.pages_chargees },
          ]} />
          <BarresEmpilees titre="Requêtes par type de visiteur" jours={s.jours} segments={repartitionRequetes} />
          <Partage titre={`Appareils des visiteurs, depuis le ${dateCourte.format(enDate(s.depuis))}`} parts={[
            { libelle: "Ordinateur", valeur: somme(s.jours, s.depuis, "ordinateur") },
            { libelle: "Mobile", valeur: somme(s.jours, s.depuis, "mobile") },
          ]} />
          <Courbes titre="Temps de réponse du site (ms)" unite="ms" jours={s.jours} series={[
            { libelle: "Médiane", couleur: "var(--serie-1)", valeur: (j) => (j.temps_p50_ms as number | null) ?? null },
            { libelle: "95 % des requêtes", couleur: "var(--serie-2)", valeur: (j) => j.temps_p95_ms },
          ]} />
          <section className="mt-8">
            <h2 className="titre-section">Jour par jour</h2>
            <div className="mt-3 overflow-x-auto" role="region" aria-label="Jour par jour" tabIndex={0}>
              <table className="w-full min-w-[44rem] border-collapse text-sm tabular-nums">
                <thead><tr className="border-b text-gris">
                  {["Jour", "Visiteurs", "Pages lues", "Téléch.", "Requêtes", "Robots d'IA", "MCP", "Erreurs 5xx"].map((c, i) => (
                    <th key={c} scope="col" className={`px-2 py-2 ${i ? "text-right" : "text-left"}`}>{c}</th>
                  ))}
                </tr></thead>
                <tbody>{[...s.jours].reverse().map((j) => (
                  <tr key={j.jour} className="border-b">
                    <th scope="row" className="px-2 py-2 text-left font-normal">{dateCourte.format(enDate(j.jour))}</th>
                    {[j.visiteurs, j.pages_chargees, j.telechargements, j.requetes, requetesIa(j), j.mcp, j.http_5xx].map((v, i) => (
                      <td key={i} className="px-2 py-2 text-right">{nombre.format(v)}</td>
                    ))}
                  </tr>
                ))}</tbody>
              </table>
            </div>
          </section>
          <p className="mt-8 text-sm text-gris">Classements du {dateCourte.format(enDate(s.depuis))} au {dateCourte.format(enDate(d.jour))}</p>
          <TableClassement titre="Pages les plus lues" colonne="Page" lignes={s.pages} unite="Vues" />
          <TableClassement titre="Robots d'IA" colonne="Robot" lignes={s.agentsIa} unite="Requêtes" />
          <TableClassement titre="Pages lues par les robots d'IA" colonne="Page" lignes={s.pagesIa} unite="Requêtes" />
          <TableClassement titre="Serveur MCP" colonne="Outil ou client" lignes={s.mcp} unite="Appels" />
          <details className="mt-8 text-sm leading-relaxed">
            <summary className="lien cursor-pointer">Comment ces nombres sont comptés</summary>
            <ul className="mt-3 flex max-w-3xl list-disc flex-col gap-2 pl-5">
              <li>Un visiteur est un navigateur (adresse et logiciel) qui charge une page et exécute ses scripts.
                Les robots qui se font passer pour un navigateur ne chargent que le HTML : ils ne comptent que
                dans le plafond « au plus N navigateurs ».</li>
              <li>Les robots d&apos;IA sont reconnus à leur nom déclaré, puis aux plages d&apos;adresses que
                publient OpenAI, Perplexity et Google.</li>
              <li>Les appels MCP sont les requêtes reçues par le serveur MCP public du site (/mcp).</li>
            </ul>
          </details>
        </>
      )}
    </div>
  );
}
