import type { Metadata } from "next";

import Link from "next/link";

import { BarresEmpilees, COULEURS, Evolution, Partage } from "@/components/GraphiquesAudience";
import { lireJson } from "@/lib/api";
import { MARQUE } from "@/lib/marque";
import { metaPage } from "@/lib/seo";
import {
  FILTRES_DEFAUT, hrefStatistiques, joursHebergement, lireFiltres, margeForfait, NOMS_SERVICE,
  PERIODES, PLAN_CPU, PLAN_RAM_MO, repartitionRequetes, requetesIa, syntheseAudience,
  type Classement, type FiltresAudience, type JourAudience, type JourHebergement, type Periode,
  type ServiceHebergement, type TableauAudience,
} from "@/lib/statistiques";

export const metadata: Metadata = metaPage({
  titre: "Statistiques",
  titrePartage: `Statistiques · ${MARQUE}`,
  description: "Fréquentation du site, jour par jour : visiteurs, pages lues, robots d'IA et appels MCP, sans cookie ni traceur.",
  canonical: "/statistiques",
  noindex: true,
});

// Le tableau ne change qu'une fois par nuit (workflow audience.yml) ; les filtres de
// l'adresse rendent la page à chaque requête, la lecture de l'API reste en cache.
type Props = { searchParams: Promise<Record<string, string | string[] | undefined>> };

const nombre = new Intl.NumberFormat("fr-FR");
const pourcent = new Intl.NumberFormat("fr-FR", { style: "percent", maximumFractionDigits: 0 });
const dateLongue = new Intl.DateTimeFormat("fr-FR", { dateStyle: "full", timeZone: "UTC" });
const dateCourte = new Intl.DateTimeFormat("fr-FR", { day: "numeric", month: "short", timeZone: "UTC" });
const enDate = (jour: string) => new Date(`${jour}T00:00:00Z`);

const somme = (jours: JourAudience[], cle: string) => jours.reduce((t, j) => t + (Number(j[cle]) || 0), 0);
const decimal = new Intl.NumberFormat("fr-FR", { maximumFractionDigits: 2 });
const ouTiret = (v: number | null | undefined, fmt = decimal) => (v == null ? "—" : fmt.format(v));

function dernierService(lignes: JourHebergement[], service: ServiceHebergement): JourHebergement | null {
  return joursHebergement(lignes, service).at(-1) ?? null;
}

function segmentsHttp(j: JourHebergement): { libelle: string; valeur: number }[] {
  return [
    { libelle: "2xx", valeur: j.http_2xx ?? 0 },
    { libelle: "3xx", valeur: j.http_3xx ?? 0 },
    { libelle: "4xx", valeur: j.http_4xx ?? 0 },
    { libelle: "5xx", valeur: j.http_5xx ?? 0 },
  ];
}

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

/** Période (liens et dates « du … au … ») et affichage : un formulaire GET, sans JavaScript. */
function Filtres({ f, bornes }: { f: FiltresAudience; bornes: { min: string; max: string } }) {
  return (
    <form method="get" action="/statistiques" className="mt-6 flex flex-col gap-3 rounded-lg border p-4 text-sm">
      <div className="flex flex-wrap items-center gap-x-4 gap-y-2">
        <span className="font-semibold">Période</span>
        <div className="selecteur" role="group" aria-label="Période">
          {(Object.keys(PERIODES) as Periode[]).map((p) => (
            <Link key={p} className="selecteur__option" scroll={false} href={hrefStatistiques({ ...f, periode: p })}
              aria-current={f.periode === p ? "page" : undefined}>
              {PERIODES[p]}
            </Link>
          ))}
        </div>
      </div>
      <div className="flex flex-wrap items-end gap-3">
        <label className="flex flex-col gap-1">
          <span className="text-gris">Du</span>
          <input type="date" name="du" min={bornes.min} max={bornes.max} defaultValue={f.du ?? ""}
            className="rounded border px-2 py-1" />
        </label>
        <label className="flex flex-col gap-1">
          <span className="text-gris">Au</span>
          <input type="date" name="au" min={bornes.min} max={bornes.max} defaultValue={f.au ?? ""}
            className="rounded border px-2 py-1" />
        </label>
        {f.affichage !== FILTRES_DEFAUT.affichage ? <input type="hidden" name="affichage" value={f.affichage} /> : null}
        <button type="submit" className="capsule">Appliquer les dates</button>
      </div>
      <div className="flex flex-wrap items-center gap-x-4 gap-y-2">
        <span className="font-semibold">Graphiques</span>
        <div className="selecteur" role="group" aria-label="Affichage des graphiques">
          {(["barres", "courbes"] as const).map((a) => (
            <Link key={a} className="selecteur__option" scroll={false} href={hrefStatistiques({ ...f, affichage: a })}
              aria-current={f.affichage === a ? "page" : undefined}>
              {a === "courbes" ? "Courbes" : "Barres"}
            </Link>
          ))}
        </div>
      </div>
    </form>
  );
}

export default async function Statistiques({ searchParams }: Props) {
  const f = lireFiltres(await searchParams);
  const tableau = await lireTableau();
  const s = tableau ? syntheseAudience(tableau, f) : null;
  const d = s?.dernier;
  const periode = s && d ? `du ${dateCourte.format(enDate(s.depuis))} au ${dateCourte.format(enDate(d.jour))}` : "";
  return (
    <div className="cadre mx-auto max-w-5xl">
      <h1 className="titre-page">Statistiques du site</h1>
      <p className="mt-4 max-w-3xl text-sm leading-relaxed">
        Comptées chaque nuit à partir des journaux de l&apos;hébergeur, sans cookie ni traceur.
        Les adresses IP ne sont ni conservées ni publiées. Jours en temps universel.
      </p>
      {!s ? (
        <p className="mt-6 texte-info">Les statistiques ne sont pas encore disponibles.</p>
      ) : (
        <>
          <Filtres f={f} bornes={s.bornes} />
          {!d ? (
            <p className="mt-6 texte-info">Aucun jour compté sur ces dates.</p>
          ) : (
            <>
              <p className="mt-4 text-sm text-gris">
                {s.jours.length} jour{s.jours.length > 1 ? "s" : ""} ({periode}). Chiffres du dernier jour, le {dateLongue.format(enDate(d.jour))} :
              </p>
              {s.pics.length > 0 ? (
                <section className="mt-4 rounded-lg border p-4 text-sm leading-relaxed" aria-labelledby="pics">
                  <h2 id="pics" className="font-semibold">Pics de fréquentation</h2>
                  <ul className="mt-2 flex flex-col gap-2">
                    {s.pics.map((p) => (
                      <li key={p.jour}>
                        <strong>{dateCourte.format(enDate(p.jour))}</strong> : {nombre.format(p.visiteurs)} visiteurs, contre{" "}
                        {nombre.format(p.mediane)} d&apos;ordinaire.
                        {p.reseaux.length > 0 ? ` ${p.reseaux.map((r) => `${pourcent.format(r.part)} viennent de ${r.reseau}${r.pays ? ` (${r.pays})` : ""}`).join(", ")}.` : " Réseaux d'origine non comptés ce jour-là."}
                        {p.unePage != null ? ` ${pourcent.format(p.unePage)} n'ont lu qu'une page.` : ""}
                      </li>
                    ))}
                  </ul>
                  <p className="mt-2 text-xs text-gris">
                    Un pic venu de quelques hébergeurs, où chaque visiteur ne lit qu&apos;une page, est le plus
                    souvent l&apos;œuvre de robots qui exécutent le JavaScript comme un navigateur.
                  </p>
                </section>
              ) : null}
              <div className="mt-3 grid grid-cols-2 gap-3 sm:grid-cols-3">
                <Tuile titre="Visiteurs" valeur={nombre.format(d.visiteurs)}
                  detail={[
                    s.veille ? `${nombre.format(s.veille.visiteurs)} la veille` : "",
                    typeof d.robots_hebergeurs === "number" ? `${nombre.format(d.robots_hebergeurs)} robots aspirateurs exclus` : "",
                  ].filter(Boolean).join(" · ") || undefined} />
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
              <p className="texte-aide mt-6 mb-0">Touchez ou cliquez un graphique pour afficher ses valeurs.</p>
              <Evolution titre="Visiteurs humains par jour" affichage={f.affichage} jours={s.jours} series={[
                { libelle: "Visiteurs", couleur: COULEURS[0], valeur: (j) => j.visiteurs },
              ]} />
              {/* À part, sur sa propre échelle : 500 robots écraseraient 40 humains. */}
              {s.jours.some((j) => typeof j.robots_hebergeurs === "number") ? (
                <Evolution titre="Robots aspirateurs par jour (exclus des visiteurs)" affichage={f.affichage} jours={s.jours} series={[{
                  libelle: "Robots aspirateurs", couleur: COULEURS[1],
                  valeur: (j) => (typeof j.robots_hebergeurs === "number" ? j.robots_hebergeurs : null),
                }]} />
              ) : null}
              <Evolution titre="Pages lues par jour" affichage={f.affichage} jours={s.jours} series={[
                { libelle: "Pages lues", couleur: COULEURS[0], valeur: (j) => j.pages_chargees },
              ]} />
              {f.affichage === "barres" ? (
                <BarresEmpilees titre="Requêtes par type de visiteur" jours={s.jours} segments={repartitionRequetes} />
              ) : (
                <Evolution titre="Requêtes par type de visiteur" affichage="courbes" jours={s.jours}
                  series={repartitionRequetes(d).map((r, i) => ({
                    libelle: r.libelle, couleur: COULEURS[i], valeur: (j: JourAudience) => repartitionRequetes(j)[i].valeur,
                  }))} />
              )}
              <Partage titre={`Appareils des visiteurs, ${periode}`} parts={[
                { libelle: "Ordinateur", valeur: somme(s.jours, "ordinateur") },
                { libelle: "Mobile", valeur: somme(s.jours, "mobile") },
              ]} />
              <TableClassement titre="Humains : réseaux des visiteurs" colonne="Fournisseur d'accès (pays)" lignes={s.reseaux} unite="Visiteurs" />
              <TableClassement titre="Robots aspirateurs : hébergeurs exclus des visiteurs" colonne="Hébergeur (pays)" lignes={s.hebergeurs} unite="Navigateurs" />
              <Evolution titre="Temps de réponse du site (ms)" unite="ms" affichage={f.affichage} jours={s.jours} series={[
                { libelle: "Médiane", couleur: COULEURS[0], valeur: (j) => (j.temps_p50_ms as number | null) ?? null },
                { libelle: "95 % des requêtes", couleur: COULEURS[1], valeur: (j) => j.temps_p95_ms },
              ]} />
              <Hebergement lignes={s.hebergement} affichage={f.affichage} periode={periode} />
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
              <p className="mt-8 text-sm text-gris">Classements {periode}</p>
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
                  <li>Les réseaux sont les opérateurs (fournisseur d&apos;accès, hébergeur) d&apos;où viennent les
                    visiteurs, retrouvés chaque nuit dans une base publique, sans envoyer ni publier d&apos;adresse.
                    Les navigateurs venus d&apos;hébergeurs (Huawei Cloud, Tencent, Alibaba, Amazon, Google Cloud,
                    OVH…) sont des robots, même s&apos;ils exécutent les scripts : ils sont retirés des visiteurs
                    depuis le 20 décembre 2026. Un pic est un jour où les visiteurs dépassent trois fois la médiane
                    des sept jours précédents.</li>
                  <li>L&apos;hébergement reprend les métriques Render des deux services (CPU, RAM, bande passante,
                    codes HTTP, latence, redémarrages). La ligne en pointillé d&apos;un graphique CPU ou RAM
                    est la limite du forfait.</li>
                </ul>
              </details>
            </>
          )}
        </>
      )}
    </div>
  );
}

function Hebergement({ lignes, affichage, periode }: {
  lignes: JourHebergement[]; affichage: FiltresAudience["affichage"]; periode: string;
}) {
  const front = joursHebergement(lignes, "front");
  const api = joursHebergement(lignes, "api");
  const dFront = dernierService(lignes, "front");
  const dApi = dernierService(lignes, "api");
  const bande = [...front, ...api].reduce((t, j) => t + (j.bande_passante_mo ?? 0), 0);
  const aBande = [...front, ...api].some((j) => j.bande_passante_mo != null);
  const redemarrages = [...front, ...api].reduce((t, j) => t + (j.redemarrages ?? 0), 0);
  const oom = [...front, ...api].reduce((t, j) => t + (j.oom ?? 0), 0);
  const aEvenements = [...front, ...api].some((j) => j.redemarrages != null || j.oom != null);
  return (
    <section className="mt-10" aria-labelledby="hebergement">
      <h2 id="hebergement" className="titre-section">Hébergement Render</h2>
      <p className="mt-2 max-w-3xl text-sm leading-relaxed">
        Forfait actuel : {decimal.format(PLAN_CPU)} vCPU / {PLAN_RAM_MO} Mo RAM par service
        ({NOMS_SERVICE.front} et {NOMS_SERVICE.api}).
      </p>
      {lignes.length === 0 ? (
        <p className="mt-4 texte-info">Les métriques d&apos;hébergement ne sont pas encore disponibles.</p>
      ) : (
        <>
          <div className="mt-3 grid grid-cols-2 gap-3 sm:grid-cols-3">
            <Tuile titre="CPU pic front"
              valeur={`${ouTiret(dFront?.cpu_pic)} / ${decimal.format(dFront?.cpu_limite ?? PLAN_CPU)} vCPU`}
              detail={margeForfait(dFront?.cpu_pic ?? null, dFront?.cpu_limite ?? PLAN_CPU) == null ? undefined
                : `${pourcent.format(margeForfait(dFront?.cpu_pic ?? null, dFront?.cpu_limite ?? PLAN_CPU)!)} du forfait`} />
            <Tuile titre="CPU pic API"
              valeur={`${ouTiret(dApi?.cpu_pic)} / ${decimal.format(dApi?.cpu_limite ?? PLAN_CPU)} vCPU`}
              detail={margeForfait(dApi?.cpu_pic ?? null, dApi?.cpu_limite ?? PLAN_CPU) == null ? undefined
                : `${pourcent.format(margeForfait(dApi?.cpu_pic ?? null, dApi?.cpu_limite ?? PLAN_CPU)!)} du forfait`} />
            <Tuile titre="RAM pic front"
              valeur={`${ouTiret(dFront?.ram_pic_mo)} / ${decimal.format(dFront?.ram_limite_mo ?? PLAN_RAM_MO)} Mo`}
              detail={margeForfait(dFront?.ram_pic_mo ?? null, dFront?.ram_limite_mo ?? PLAN_RAM_MO) == null ? undefined
                : `${pourcent.format(margeForfait(dFront?.ram_pic_mo ?? null, dFront?.ram_limite_mo ?? PLAN_RAM_MO)!)} du forfait`} />
            <Tuile titre="RAM pic API"
              valeur={`${ouTiret(dApi?.ram_pic_mo)} / ${decimal.format(dApi?.ram_limite_mo ?? PLAN_RAM_MO)} Mo`}
              detail={margeForfait(dApi?.ram_pic_mo ?? null, dApi?.ram_limite_mo ?? PLAN_RAM_MO) == null ? undefined
                : `${pourcent.format(margeForfait(dApi?.ram_pic_mo ?? null, dApi?.ram_limite_mo ?? PLAN_RAM_MO)!)} du forfait`} />
            <Tuile titre="Bande passante" valeur={aBande ? `${decimal.format(bande)} Mo` : "—"}
              detail={periode ? `Cumul ${periode}, les deux services` : "Les deux services"} />
            <Tuile titre="Erreurs 5xx"
              valeur={dFront?.http_5xx_taux == null && dApi?.http_5xx_taux == null ? "—"
                : `front ${dFront?.http_5xx_taux == null ? "—" : pourcent.format(dFront.http_5xx_taux)} · API ${dApi?.http_5xx_taux == null ? "—" : pourcent.format(dApi.http_5xx_taux)}`}
              detail="Part des requêtes du dernier jour" />
            <Tuile titre="Redémarrages / OOM"
              valeur={aEvenements ? `${nombre.format(redemarrages)} / ${nombre.format(oom)}` : "—"}
              detail={periode ? `Cumul ${periode}` : undefined} />
            <Tuile titre="Instances"
              valeur={dFront?.instances == null && dApi?.instances == null ? "—"
                : `front ${ouTiret(dFront?.instances, nombre)} · API ${ouTiret(dApi?.instances, nombre)}`}
              detail="Maximum du dernier jour" />
          </div>
          {(["front", "api"] as const).map((service) => {
            const jours = service === "front" ? front : api;
            const nom = NOMS_SERVICE[service];
            const limiteCpu = jours.at(-1)?.cpu_limite ?? PLAN_CPU;
            const limiteRam = jours.at(-1)?.ram_limite_mo ?? PLAN_RAM_MO;
            return (
              <div key={service}>
                <Evolution titre={`CPU ${nom} (vCPU)`} unite="vCPU" affichage={affichage} jours={jours}
                  fractionnaire plafond={limiteCpu} series={[
                    { libelle: "Moyenne", couleur: COULEURS[0], valeur: (j) => j.cpu_moy },
                    { libelle: "Pic", couleur: COULEURS[1], valeur: (j) => j.cpu_pic },
                  ]} />
                <Evolution titre={`RAM ${nom} (Mo)`} unite="Mo" affichage={affichage} jours={jours}
                  fractionnaire plafond={limiteRam} series={[
                    { libelle: "Moyenne", couleur: COULEURS[0], valeur: (j) => j.ram_moy_mo },
                    { libelle: "Pic", couleur: COULEURS[1], valeur: (j) => j.ram_pic_mo },
                  ]} />
              </div>
            );
          })}
          <Evolution titre="Bande passante par jour (Mo)" unite="Mo" affichage={affichage}
            jours={front.length >= api.length ? front : api} series={[
              { libelle: NOMS_SERVICE.front, couleur: COULEURS[0],
                valeur: (j) => front.find((x) => x.jour === j.jour)?.bande_passante_mo ?? null },
              { libelle: NOMS_SERVICE.api, couleur: COULEURS[1],
                valeur: (j) => api.find((x) => x.jour === j.jour)?.bande_passante_mo ?? null },
            ]} />
          {front.length > 0 ? (
            affichage === "barres"
              ? <BarresEmpilees titre={`Requêtes HTTP ${NOMS_SERVICE.front}`} jours={front} segments={segmentsHttp} />
              : <Evolution titre={`Requêtes HTTP ${NOMS_SERVICE.front}`} affichage="courbes" jours={front}
                series={segmentsHttp(front[0]).map((s, i) => ({
                  libelle: s.libelle, couleur: COULEURS[i],
                  valeur: (j: JourHebergement) => segmentsHttp(j)[i].valeur,
                }))} />
          ) : null}
          {api.length > 0 ? (
            affichage === "barres"
              ? <BarresEmpilees titre={`Requêtes HTTP ${NOMS_SERVICE.api}`} jours={api} segments={segmentsHttp} />
              : <Evolution titre={`Requêtes HTTP ${NOMS_SERVICE.api}`} affichage="courbes" jours={api}
                series={segmentsHttp(api[0]).map((s, i) => ({
                  libelle: s.libelle, couleur: COULEURS[i],
                  valeur: (j: JourHebergement) => segmentsHttp(j)[i].valeur,
                }))} />
          ) : null}
          {(["front", "api"] as const).map((service) => {
            const jours = service === "front" ? front : api;
            return (
              <Evolution key={`lat-${service}`} titre={`Latence HTTP ${NOMS_SERVICE[service]} (ms)`}
                unite="ms" affichage={affichage} jours={jours} series={[
                  { libelle: "p50", couleur: COULEURS[0], valeur: (j) => j.latence_p50_ms },
                  { libelle: "p95", couleur: COULEURS[1], valeur: (j) => j.latence_p95_ms },
                  { libelle: "p99", couleur: COULEURS[2], valeur: (j) => j.latence_p99_ms },
                ]} />
            );
          })}
        </>
      )}
    </section>
  );
}
