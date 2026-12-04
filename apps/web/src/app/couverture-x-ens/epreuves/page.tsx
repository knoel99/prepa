import type { Metadata } from "next";
import Link from "next/link";

import { metaPage } from "@/lib/seo";
import { hrefDocument } from "@/lib/api";
import { campagne, lireBilan } from "../bilan";
import { chargerEpreuves, chercherEpreuves, controleFichiers, duGroupe, groupeDemande, sourcesEpreuve, type Epreuve } from "./registre";

const chemin = "/couverture-x-ens/epreuves";
const taille = 30;
const dateParis = new Intl.DateTimeFormat("fr-FR", { dateStyle: "short", timeStyle: "short", timeZone: "Europe/Paris" });
export const metadata: Metadata = metaPage({
  titre: "Couverture par épreuve de Polytechnique et des ENS",
  description: "Retrouvez le sujet, la signature des corrigés, leur version GitHub et la date de leur vérification sur le site.",
  canonical: chemin,
});

function lienFiche(e: Epreuve) {
  const url = e["fiche du site"];
  return url.startsWith("https://sujet-corriges.ai/epreuves/") ? url.slice("https://sujet-corriges.ai".length) : undefined;
}

export default async function Epreuves({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const params = await searchParams;
  const groupe = groupeDemande(params);
  const recherche = typeof params.q === "string" ? params.q.trim().slice(0, 160) : "";
  const pageDemandee = typeof params.page === "string" ? Number(params.page) : 1;
  const bilan = await lireBilan();
  const lignes = bilan && await chargerEpreuves(bilan.fichier, bilan.blob_tableau);
  const epreuves = (lignes ?? []).filter((e) => duGroupe(e, groupe));
  const resultats = chercherEpreuves(epreuves, recherche);
  const pages = Math.max(1, Math.ceil(resultats.length / taille));
  const page = Number.isSafeInteger(pageDemandee) ? Math.min(pages, Math.max(1, pageDemandee)) : 1;
  const debut = (page - 1) * taille;
  function lienPage(n: number) {
    const args = new URLSearchParams({ ...groupe, page: String(n) });
    if (recherche) args.set("q", recherche);
    return `${chemin}?${args}`;
  }
  return (
    <div className="cadre mx-auto max-w-6xl">
      <Link href="/couverture-x-ens" className="lien text-sm">Bilan de Polytechnique et des ENS</Link>
      <h1 className="titre-page mt-3">Couverture par épreuve</h1>
      {!lignes || !bilan ? <p className="mt-4">Le tableau est temporairement indisponible. <a className="lien" href={`${campagne}/bilans`}>Consulter le relevé sur GitHub</a>.</p> : <>
        {bilan.blob_tableau && <p className="mt-3 text-sm">Relevé du <time dateTime={bilan.date}>{dateParis.format(new Date(bilan.date))}</time> (Paris).</p>}
        {Object.keys(groupe).length > 0 && <p className="mt-3 text-sm">
          <strong>{Object.values(groupe).join(" · ")}</strong>{" · "}
          <Link className="lien" prefetch={false} href={chemin}>Voir toutes les épreuves</Link>
        </p>}
        <form action={chemin} method="get" className="my-5 flex flex-wrap items-end gap-3" role="search">
          {Object.entries(groupe).map(([nom, valeur]) => <input type="hidden" key={nom} name={nom} value={valeur} />)}
          <label className="flex flex-col gap-1 text-sm">Rechercher par épreuve, matière, session ou statut
            <input type="search" name="q" defaultValue={recherche} maxLength={160} className="min-w-64 rounded border px-3 py-2" />
          </label>
          <button type="submit" className="rounded border px-4 py-2 text-sm font-medium">Rechercher</button>
        </form>
        {resultats.length === 0 ? <p>Aucune épreuve ne correspond à cette recherche.</p> : <>
          <p className="text-sm">Épreuves {debut + 1} à {Math.min(debut + taille, resultats.length)} sur {resultats.length}.</p>
          <div className="mt-3 overflow-x-auto" role="region" aria-label="Résultats par épreuve" tabIndex={0}>
            <table className="w-full min-w-[51rem] border-collapse text-sm">
              <thead><tr className="border-b text-left text-gris">
                {["Épreuve", "Corrigés signés", "Intervention", "Vérification sur le site", "Sources"].map((t) =>
                  <th scope="col" key={t} className="px-2 py-3">{t}</th>)}
              </tr></thead>
              <tbody>{resultats.slice(debut, debut + taille).map((e) => {
                const fiche = lienFiche(e);
                const titre = e.épreuve || e.identifiant;
                const git = e["dossier GitHub"], verifie = e["contrôle positif UTC"];
                const fichiers = controleFichiers(e);
                return <tr key={e.identifiant} className="border-b align-top">
                  <th scope="row" className="px-2 py-3 text-left font-normal">
                    {fiche ? <a className="lien font-medium" href={fiche}>{titre}</a> : <span className="font-medium">{titre}</span>}
                    <div className="mt-1 text-gris">{[e["concours ou banque"], e.filière, e.session, e.modalité].filter(Boolean).join(" · ")}</div>
                  </th>
                  <td className="px-2 py-3">{e["couverture GitHub"]}</td>
                  <td className="px-2 py-3">{e.modèle ? <>
                    <span className="font-medium">{e.modèle} {e.effort}</span><br />
                    {e.intervention} · {e.vitesse === "Non renseignée" ? "vitesse non renseignée" : e.vitesse}
                    {e["sessions IA"] && <div className="mt-1 text-gris">Session IA · {e["sessions IA"]}</div>}
                    {e["historique éditorial"] && <details className="my-1">
                      <summary className="cursor-pointer">Signatures par intervention</summary>
                      <ol className="mt-2 list-decimal space-y-2 pl-5">
                        {e["historique éditorial"].split("\n").map((signature, i) =>
                          <li key={i}>{signature}</li>)}
                      </ol>
                    </details>}
                    {git.startsWith("https://github.com/knoel99/corriges-concours/tree/") && <a className="lien block" href={git.replace("/tree/", "/blob/") + "/meta.json"}>Journal des interventions</a>}
                  </> : "—"}</td>
                  <td className="px-2 py-3">{e.site}
                    {verifie && Number.isFinite(Date.parse(verifie)) && <div className="text-gris"><time dateTime={verifie}>{dateParis.format(new Date(verifie))}</time> (Paris)</div>}
                    {fichiers && <div className="mt-2">
                      <div>Fichiers vérifiés le <time dateTime={fichiers}>{dateParis.format(new Date(fichiers))}</time> (Paris)</div>
                      {(["brut", "guide"] as const).map((mode) => {
                        const base = `corriges/${e.identifiant}/${mode}`;
                        const edition = mode === "brut" ? "Brut" : "Guidé";
                        return <div key={mode}>{edition} · <a className="lien" href={hrefDocument(base + ".pdf")} aria-label={`PDF du corrigé ${edition.toLowerCase()}`}>PDF</a>
                          {" · "}<a className="lien" href={hrefDocument(base + ".md")} aria-label={`Markdown du corrigé ${edition.toLowerCase()}`}>Markdown</a>
                        </div>;
                      })}
                    </div>}
                  </td>
                  <td className="px-2 py-3"><div className="flex flex-col items-start gap-1">
                    {sourcesEpreuve(e).map(({ url, libelle }) => <a key={libelle} className="lien" href={url}>{libelle}</a>)}
                    {git.startsWith("https://github.com/knoel99/corriges-concours/tree/") && <a className="lien" href={git}>Dossier GitHub</a>}
                  </div></td>
                </tr>;
              })}</tbody>
            </table>
          </div>
          {pages > 1 && <nav aria-label="Pages des résultats" className="my-5 flex items-center gap-5 text-sm">
            {page > 1 && <Link prefetch={false} className="lien" href={lienPage(page - 1)}>Précédente</Link>}
            <span>Page {page} sur {pages}</span>
            {page < pages && <Link prefetch={false} className="lien" href={lienPage(page + 1)}>Suivante</Link>}
          </nav>}
        </>}
      </>}
    </div>
  );
}
