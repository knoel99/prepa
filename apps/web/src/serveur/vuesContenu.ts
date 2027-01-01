/**
 * Vues éditoriales et de suivi : `/methode`, `/contribuer`, `/soutenir`,
 * `/statistiques`, `/couverture-x-ens`, `/couverture-x-ens/epreuves`,
 * `/mentions-legales`, `/confidentialite`.
 */
import { readFileSync } from "node:fs";
import path from "node:path";
import {
  fmtDateCompleteUtc,
  fmtDateCourteUtc,
  fmtDateLongueUtc,
  fmtDateParisCourt as formaterDateParisCourt,
  fmtDateParisLong as formaterDateParisLong,
  fmtDollarsFr,
  fmtEurosFr,
  fmtNombreFr,
  fmtPourcentFr,
} from "../lib/formatFr.ts";
import {
  epreuveAvecGuide,
  HREF_CATALOGUE,
  HREF_CONTRIBUER,
  LEAD_METHODE,
  LEGENDE_SORTIE,
  lienSpecimen,
  LIMITES_ACCUEIL,
  MODES_ACCUEIL,
  NOTE_MODES,
  PASTILLE_SORTIE,
  questionsAccueil,
  SOURCES_CORRIGE,
  TITRE_LIMITES,
  TITRE_METHODE,
  TITRE_QUESTIONS,
  TITRE_SORTIE,
} from "../lib/accueil.ts";
import { hrefDocument, lireJson } from "../lib/api.ts";
import { campagne, colonnes as colonnesBilan, lireBilan, type Ligne as LigneBilan } from "../lib/couverture/bilan.ts";
import {
  chargerEpreuves,
  chercherEpreuves,
  controleFichiers,
  duGroupe,
  groupeDemande,
  sourcesEpreuve,
  type Epreuve as EpreuveRegistre,
} from "../lib/couverture/registre.ts";
import { DONS_BIENTOT, donsStripe, lienDon } from "../lib/don.ts";
import { avance, coutAnnuel, couvertureFrais, FRAIS, FRAIS_A_JOUR, TAUX_USD } from "../lib/frais.ts";
import { DEPOT_CORRIGES_URL, MARQUE, MCP_URL } from "../lib/marque.ts";
import { EDITEUR, HEBERGEURS } from "../lib/pagesLegales.ts";
import type { FicheInstantane } from "../lib/recherche.ts";
import { metaPage, SITE_URL } from "../lib/seo.ts";
import {
  extraireFenetreMetriques,
  FENETRE_METRIQUES_DEFAUT,
  FENETRES_METRIQUES,
  FILTRES_DEFAUT,
  hrefStatistiques,
  joursHebergement,
  lireFenetreMetriques,
  lireFiltres as lireFiltresStats,
  margeForfait,
  NOMS_SERVICE,
  PERIODES,
  PLAN_CPU,
  PLAN_RAM_MO,
  repartitionRequetes,
  requetesIa,
  syntheseAudience,
  type Classement,
  type FenetreMetriques,
  type FiltresAudience,
  type JourAudience,
  type JourHebergement,
  type Periode,
  type ServiceHebergement,
  type TableauAudience,
  type TableauMetriques,
} from "../lib/statistiques.ts";
import {
  COULEURS_VIZ,
  rendreBarresEmpilees,
  rendreEvolution,
  rendrePartage,
  rendrePastille,
  rendreSerieTemporelle,
  rendreSpecimenCorrige,
  type SpecimenPrecalcule,
} from "./composants.ts";
import { iconeFleche } from "./icones.ts";
import { echHtml } from "./markdownServeur.ts";
import type { ResultatPage } from "./vuesCatalogue.ts";

// ------------------------------------------------------------ /methode

let specimenCache: SpecimenPrecalcule | null | undefined;

/** Lit le spécimen KaTeX pré-rendu au build (`dist/specimen.json`) sans jamais charger `katex`. */
function lireSpecimenPrecalcule(dossierDist: string): SpecimenPrecalcule | null {
  if (specimenCache !== undefined) return specimenCache;
  try {
    const brut = readFileSync(path.join(dossierDist, "specimen.json"), "utf8");
    const donnees = JSON.parse(brut) as SpecimenPrecalcule | null;
    specimenCache = donnees && typeof donnees.corrige === "string" ? donnees : null;
  } catch {
    specimenCache = null;
  }
  return specimenCache;
}

export function vueMethode(fiches: FicheInstantane[] | null, dossierDist: string): ResultatPage {
  const specimen = lireSpecimenPrecalcule(dossierDist);
  const guide = specimen ? epreuveAvecGuide(fiches ?? []) : null;

  const sourcesHtml = SOURCES_CORRIGE.map(
    (groupe) =>
      `<div class="flux__groupe"><p id="flux-${echHtml(groupe.id)}" class="flux__legende">${echHtml(groupe.legende)}</p><ul class="flux__entrees" role="list" aria-labelledby="flux-${echHtml(groupe.id)}">${groupe.pieces
        .map(
          (p) =>
            `<li class="${p.id === "rapport" ? "flux__piece flux__piece--jury" : "flux__piece"}"><h2 class="flux__titre">${echHtml(p.titre)}</h2><p class="flux__texte">${echHtml(p.detail)}</p></li>`,
        )
        .join("")}</ul></div>`,
  ).join("");

  const modesHtml = MODES_ACCUEIL.map(
    (m) => `<div><dt>${echHtml(m.mode)}</dt><dd>${echHtml(m.detail)}</dd></div>`,
  ).join("");

  const limitesHtml = LIMITES_ACCUEIL.map(
    (l) => `<li><b>${echHtml(l.titre)}</b> ${echHtml(l.detail)}</li>`,
  ).join("");

  const faqHtml = questionsAccueil()
    .map(
      (q) =>
        `<details class="faq__item"><summary class="faq__question">${echHtml(q.question)}</summary><p class="faq__reponse">${echHtml(q.reponse)}</p></details>`,
    )
    .join("");

  const corps = `<div class="cadre accueil">
<section aria-labelledby="methode-titre">
<h1 id="methode-titre" class="titre-page">${echHtml(TITRE_METHODE)}</h1>
<p class="accueil__lead">${echHtml(LEAD_METHODE)}</p>
<div class="flux"><div class="flux__sources">${sourcesHtml}</div><div class="flux__fleche" aria-hidden="true">${iconeFleche()}</div><div class="flux__groupe"><p class="flux__legende">${echHtml(LEGENDE_SORTIE)}</p><div class="flux__piece flux__piece--ia"><div class="flux__haut"><h2 class="flux__titre">${echHtml(TITRE_SORTIE)}</h2>${rendrePastille(PASTILLE_SORTIE, "ia")}</div><dl class="flux__modes">${modesHtml}</dl><p class="flux__note">${echHtml(NOTE_MODES)}</p></div></div></div>
<aside class="limites" aria-labelledby="limites-titre"><h2 id="limites-titre" class="limites__titre">${echHtml(TITRE_LIMITES)}</h2><ul class="limites__liste" role="list">${limitesHtml}</ul></aside>
</section>
${specimen ? rendreSpecimenCorrige(specimen, lienSpecimen(guide)) : ""}
<section class="accueil__bloc accueil__questions" aria-labelledby="questions"><h2 id="questions" class="accueil__h2">${echHtml(TITRE_QUESTIONS)}</h2><div>${faqHtml}</div></section>
</div>`;

  return {
    type: "page",
    status: 200,
    cacheControl: "public, s-maxage=300, stale-while-revalidate=86400",
    avecKatexCss: Boolean(specimen),
    meta: metaPage({ titre: "Méthode", description: LEAD_METHODE, canonical: "/methode" }),
    corps,
  };
}

// ------------------------------------------------------------ /contribuer

const FACONS_CONTRIBUER = [
  {
    titre: "Signaler une erreur",
    detail:
      "Sur la fiche d'une épreuve, ouvrez le corrigé, puis « Signaler une erreur » dans l'encadré d'actions. Le formulaire GitHub arrive prérempli avec l'épreuve, le lien de la fiche et le corrigé affiché (brut ou guidé) : indiquez la question et ce qui ne va pas, idéalement avec la référence au sujet ou au rapport du jury.",
  },
  {
    titre: "Corriger vous-même",
    detail:
      "« Proposer une correction », dans le même encadré, ouvre le fichier du corrigé dans l'éditeur de GitHub : GitHub crée la copie du dépôt et propose d'ouvrir la pull request. Pour une modification plus large, forkez le dépôt et modifiez brut.md et guide.md de l'épreuve, en gardant les deux cohérents.",
  },
  {
    titre: "Rédiger un corrigé manquant",
    detail:
      "Une épreuve sans corrigé propose « Proposer un corrigé » : l'issue annonce que vous le rédigez. La réservation est acquise quand un mainteneur vous l'assigne, ce qui évite que deux personnes travaillent sur la même épreuve ; le corrigé se dépose ensuite par pull request.",
  },
] as const;

export function vueContribuer(): ResultatPage {
  const sections = FACONS_CONTRIBUER.map(
    (f) =>
      `<section class="surface p-5"><h2 class="titre-section">${echHtml(f.titre)}</h2><p class="mt-3 max-w-xl text-sm leading-relaxed text-gris">${echHtml(f.detail)}</p></section>`,
  ).join("");

  const corps = `<div class="cadre mx-auto max-w-3xl">
<h1 class="titre-page">Contribuer</h1>
<p class="mt-4 max-w-xl text-[15px] leading-relaxed">Les corrigés sont rédigés par IA et peuvent contenir des erreurs. Les lecteurs les améliorent sur GitHub, où ils sont publiés : aucun compte sur ce site, un compte GitHub suffit. Chaque fiche liste ses contributions par son lien « Contributions sur GitHub ».</p>
<p class="mt-3 text-sm"><a class="lien" href="/couverture-x-ens">Suivi des corrigés de Polytechnique et des ENS</a></p>
<div class="mt-6 flex flex-col gap-4">
${sections}
<section class="surface p-5"><h2 class="titre-section">Dépôt public des corrigés</h2><p class="mt-3 max-w-xl text-sm leading-relaxed text-gris">Les corrigés et les scripts qui les produisent sont publiés sur GitHub. Les corrigés sont sous licence CC BY 4.0, les scripts sous licence MIT. Le mode d'emploi détaillé (règles de forme, vérification, figures) est dans CONTRIBUTING.md. Une correction fusionnée est publiée sur le site, PDF recompilé compris.</p><p class="mt-3 flex flex-wrap gap-x-5 gap-y-2 text-sm"><a href="${echHtml(DEPOT_CORRIGES_URL)}" class="lien">Voir le dépôt des corrigés</a><a href="${echHtml(`${DEPOT_CORRIGES_URL}/blob/master/CONTRIBUTING.md`)}" class="lien">Lire CONTRIBUTING.md</a><a href="${echHtml(`${DEPOT_CORRIGES_URL}/issues`)}" class="lien">Voir les contributions en cours</a></p></section>
<section class="surface p-5" id="mcp"><h2 class="titre-section">Brancher votre IA (MCP)</h2><p class="mt-3 max-w-xl text-sm leading-relaxed text-gris">${echHtml(MARQUE)} n'intègre aucune IA : vous branchez la vôtre. Le serveur MCP public donne à Claude ou à ChatGPT un accès en lecture seule au catalogue (recherche d'épreuves, fiches, corrigés question par question, liens officiels des sujets et des rapports), sans compte.</p><p class="mt-3 text-sm">Adresse du serveur : <code class="font-mono">${echHtml(MCP_URL)}</code></p><ul class="mt-3 max-w-xl list-disc pl-5 text-sm leading-relaxed text-gris"><li>Claude : Paramètres, Connecteurs, ajouter un connecteur personnalisé, puis coller l'adresse. Avec Claude Code : <code class="font-mono">claude mcp add --transport http sujets-corriges ${echHtml(MCP_URL)}</code>.</li><li>ChatGPT : Paramètres, Connecteurs, mode développeur, créer un connecteur avec cette adresse (les outils <code class="font-mono">search</code> et <code class="font-mono">fetch</code> sont fournis).</li></ul></section>
</div>
<p class="mt-8 text-sm"><a href="${HREF_CATALOGUE}" class="lien">Parcourir les annales corrigées</a></p>
</div>`;

  return {
    type: "page",
    status: 200,
    cacheControl: "public, s-maxage=3600, stale-while-revalidate=86400",
    meta: metaPage({
      titre: "Contribuer",
      titrePartage: `Contribuer · ${MARQUE}`,
      description:
        "Signaler une erreur, corriger un corrigé ou en réserver un à rédiger : les contributions passent par le dépôt GitHub public des corrigés.",
      canonical: "/contribuer",
    }),
    corps,
  };
}

// ------------------------------------------------------------ /soutenir

const fmtEuros = { format: fmtEurosFr };
const fmtDollars = { format: fmtDollarsFr };
const fmtPourcent = { format: fmtPourcentFr };
const fmtDateLongue = { format: fmtDateLongueUtc };
const enDate = (jour: string) => new Date(`${jour}T00:00:00Z`);

const ROLES_FOURNISSEURS: Record<string, string> = {
  Gandi: "noms de domaine",
  Render: "serveurs et base de données",
  GitHub: "automatisations",
  Cloudflare: "stockage des PDF",
};

function rendreBarreProgres(part: number, libelle: string): string {
  return `<div class="mt-2 h-3 overflow-hidden rounded-full bg-[var(--color-surface-douce)] ring-1 ring-[var(--color-filet)]" role="progressbar" aria-label="${echHtml(libelle)}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${Math.round(part * 100)}"><div class="h-full rounded-full bg-[var(--color-accent)]" style="width:${part * 100}%"></div></div>`;
}

export async function vueSoutenir(): Promise<ResultatPage> {
  const lien = lienDon();
  const dons = await donsStripe();
  const c = couvertureFrais(FRAIS, dons ?? 0);
  const annuel = coutAnnuel(FRAIS);
  const a = avance(dons ?? 0, c.total, annuel);

  const lignes = c.lignes
    .map(
      (l) =>
        `<tr class="border-b"><th scope="row" class="py-2 text-left font-normal">${echHtml(l.fournisseur)}<span class="ml-2 text-xs text-gris">${echHtml(ROLES_FOURNISSEURS[l.fournisseur] ?? "")}</span></th><td class="py-2 text-right">${echHtml(fmtEuros.format(l.euros))}${l.dollars ? `<span class="ml-2 text-xs text-gris">(${echHtml(fmtDollars.format(l.dollars))})</span>` : ""}</td></tr>`,
    )
    .join("");

  const suiteAvance =
    dons === null
      ? ""
      : a.surplus > 0
        ? ` Les dons au-delà des frais payés, ${fmtEuros.format(a.surplus)}, financent déjà ${a.mois} mois de plus${a.part >= 1 ? " : l'année suivante est couverte" : ""}.`
        : " Une fois les frais payés couverts, chaque don financera les mois suivants.";

  const sectionFrais = `<section class="mt-10 max-w-xl" aria-labelledby="frais">
<h2 id="frais" class="titre-section">Frais du site</h2>
<p class="mt-2 text-sm">${echHtml(
    dons === null
      ? `Dons : N/A (total momentanément indisponible) sur ${fmtEuros.format(c.total)} de frais.`
      : `${fmtEuros.format(c.dons)} de dons sur ${fmtEuros.format(c.total)} de frais déjà payés : ${fmtPourcent.format(c.part)} couverts.`,
  )}</p>
${dons === null ? "" : rendreBarreProgres(c.part, "Frais déjà payés couverts par les dons")}
<p class="mt-4 text-sm">Ensuite, le site coûte environ ${echHtml(fmtEuros.format(annuel))} par an (${echHtml(fmtEuros.format(annuel / 12))} par mois).${echHtml(suiteAvance)}</p>
${dons === null ? "" : rendreBarreProgres(a.part, "Douze mois suivants couverts par les dons")}
<p class="mt-2 text-xs text-gris">Total mis à jour toutes les 5 minutes : votre don sera visible dans la barre d'ici 5 minutes environ.</p>
<table class="mt-5 w-full border-collapse text-sm tabular-nums"><thead><tr class="border-b text-gris"><th scope="col" class="py-2 text-left">Fournisseur</th><th scope="col" class="py-2 text-right">Montant</th></tr></thead><tbody>${lignes}<tr><th scope="row" class="py-2 text-left">Total</th><td class="py-2 text-right font-semibold">${echHtml(fmtEuros.format(c.total))}</td></tr></tbody></table>
<p class="mt-3 text-xs leading-relaxed text-gris">Factures payées depuis la mise en ligne, relevées le ${echHtml(fmtDateLongue.format(enDate(FRAIS_A_JOUR)))}. La génération des corrigés par les modèles d'IA est payée à part et n'est pas comptée. Dollars convertis au cours de la BCE du ${echHtml(fmtDateLongue.format(enDate(TAUX_USD.date)))} (1 € = ${echHtml(fmtNombreFr(TAUX_USD.dollarsPourUnEuro, 4))} $). Coût annuel estimé sur la dernière facture de chaque poste : nom de domaine ramené à un an, factures mensuelles multipliées par douze.</p>
</section>`;

  const blocDon = lien
    ? `<a href="${echHtml(lien)}" class="capsule capsule--don" rel="noopener noreferrer">Faire un don</a>`
    : `<p class="texte-info">${echHtml(DONS_BIENTOT)}</p>`;

  const corps = `<div class="cadre mx-auto max-w-3xl">
<h1 class="titre-page">Soutenir le site</h1>
<div class="mt-4 flex max-w-xl flex-col gap-3 text-[15px] leading-relaxed"><p>${echHtml(MARQUE)} est gratuit. Sujets, rapports du jury et corrigés se lisent sans compte, et le site ne vend rien.</p><p>Les dons financent l'hébergement et la génération des corrigés. Ils sont libres et ne donnent accès à rien de plus : la lecture reste la même pour tous.</p></div>
<div class="mt-6">${blocDon}</div>
${sectionFrais}
<p class="mt-8 max-w-xl text-sm text-gris">Vous pouvez aussi aider sans donner : <a href="${HREF_CONTRIBUER}" class="lien">signaler une erreur ou proposer une modification</a>.</p>
</div>`;

  return {
    type: "page",
    status: 200,
    cacheControl: "public, s-maxage=300, stale-while-revalidate=3600",
    meta: metaPage({
      titre: "Soutenir",
      titrePartage: `Soutenir · ${MARQUE}`,
      description:
        "Le site est gratuit et se lit sans compte. Les dons financent l'hébergement et la génération des corrigés.",
      canonical: "/soutenir",
    }),
    corps,
  };
}

// ------------------------------------------------------------ /statistiques

const fmtNombre = { format: (v: number) => fmtNombreFr(v) };
const fmtDecimal = { format: (v: number) => fmtNombreFr(v, 2) };
const fmtDateComplete = { format: fmtDateCompleteUtc };
const fmtDateCourte = { format: fmtDateCourteUtc };

const sommeAudience = (jours: JourAudience[], cle: string) => jours.reduce((t, j) => t + (Number(j[cle]) || 0), 0);
const ouTiret = (v: number | null | undefined, fmt = fmtDecimal) => (v == null ? "—" : fmt.format(v));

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

function rendreTuileStat(titre: string, valeur: string, detail?: string): string {
  return `<div class="rounded-lg border p-4"><p class="text-sm text-gris">${echHtml(titre)}</p><p class="mt-1 text-2xl font-semibold tabular-nums">${echHtml(valeur)}</p>${detail ? `<p class="mt-1 text-xs text-gris">${echHtml(detail)}</p>` : ""}</div>`;
}

function rendreTableClassement(titre: string, colonne: string, lignes: Classement, unite: string): string {
  if (lignes.length === 0) {
    return `<section class="mt-8"><h2 class="titre-section">${echHtml(titre)}</h2><p class="mt-2 text-sm text-gris">Rien sur la période.</p></section>`;
  }
  const rows = lignes
    .map((l) => {
      const nom = l.nom.includes("|") ? l.nom.split("|")[1]! : l.nom;
      const lib = l.libelle ? `<span class="ml-2 text-xs text-gris">${echHtml(l.libelle)}</span>` : "";
      return `<tr class="border-b"><th scope="row" class="break-all px-2 py-2 text-left font-normal">${echHtml(nom)}${lib}</th><td class="px-2 py-2 text-right">${echHtml(fmtNombre.format(l.total))}</td></tr>`;
    })
    .join("");
  return `<section class="mt-8"><h2 class="titre-section">${echHtml(titre)}</h2><div class="mt-3 overflow-x-auto" role="region" aria-label="${echHtml(titre)}" tabindex="0"><table class="w-full border-collapse text-sm tabular-nums"><thead><tr class="border-b text-gris"><th scope="col" class="px-2 py-2 text-left">${echHtml(colonne)}</th><th scope="col" class="px-2 py-2 text-right">${echHtml(unite)}</th></tr></thead><tbody>${rows}</tbody></table></div></section>`;
}

function rendreHebergement(lignes: JourHebergement[], affichage: FiltresAudience["affichage"], periode: string): string {
  const front = joursHebergement(lignes, "front");
  const api = joursHebergement(lignes, "api");
  const dFront = dernierService(lignes, "front");
  const dApi = dernierService(lignes, "api");
  const bande = [...front, ...api].reduce((t, j) => t + (j.bande_passante_mo ?? 0), 0);
  const aBande = [...front, ...api].some((j) => j.bande_passante_mo != null);
  const redemarrages = [...front, ...api].reduce((t, j) => t + (j.redemarrages ?? 0), 0);
  const oom = [...front, ...api].reduce((t, j) => t + (j.oom ?? 0), 0);
  const aEvenements = [...front, ...api].some((j) => j.redemarrages != null || j.oom != null);

  if (lignes.length === 0) return "";

  const mCpuF = margeForfait(dFront?.cpu_pic ?? null, dFront?.cpu_limite ?? PLAN_CPU);
  const mCpuA = margeForfait(dApi?.cpu_pic ?? null, dApi?.cpu_limite ?? PLAN_CPU);
  const mRamF = margeForfait(dFront?.ram_pic_mo ?? null, dFront?.ram_limite_mo ?? PLAN_RAM_MO);
  const mRamA = margeForfait(dApi?.ram_pic_mo ?? null, dApi?.ram_limite_mo ?? PLAN_RAM_MO);

  const tuiles = [
    rendreTuileStat("CPU pic front", `${ouTiret(dFront?.cpu_pic)} / ${fmtDecimal.format(dFront?.cpu_limite ?? PLAN_CPU)} vCPU`, mCpuF == null ? undefined : `${fmtPourcent.format(mCpuF)} du forfait`),
    rendreTuileStat("CPU pic API", `${ouTiret(dApi?.cpu_pic)} / ${fmtDecimal.format(dApi?.cpu_limite ?? PLAN_CPU)} vCPU`, mCpuA == null ? undefined : `${fmtPourcent.format(mCpuA)} du forfait`),
    rendreTuileStat("RAM pic front", `${ouTiret(dFront?.ram_pic_mo)} / ${fmtDecimal.format(dFront?.ram_limite_mo ?? PLAN_RAM_MO)} Mo`, mRamF == null ? undefined : `${fmtPourcent.format(mRamF)} du forfait`),
    rendreTuileStat("RAM pic API", `${ouTiret(dApi?.ram_pic_mo)} / ${fmtDecimal.format(dApi?.ram_limite_mo ?? PLAN_RAM_MO)} Mo`, mRamA == null ? undefined : `${fmtPourcent.format(mRamA)} du forfait`),
    rendreTuileStat("Bande passante", aBande ? `${fmtDecimal.format(bande)} Mo` : "—", periode ? `Cumul ${periode}, les deux services` : "Les deux services"),
    rendreTuileStat(
      "Erreurs 5xx",
      dFront?.http_5xx_taux == null && dApi?.http_5xx_taux == null
        ? "—"
        : `front ${dFront?.http_5xx_taux == null ? "—" : fmtPourcent.format(dFront.http_5xx_taux)} · API ${dApi?.http_5xx_taux == null ? "—" : fmtPourcent.format(dApi.http_5xx_taux)}`,
      "Part des requêtes du dernier jour",
    ),
    rendreTuileStat("Redémarrages / OOM", aEvenements ? `${fmtNombre.format(redemarrages)} / ${fmtNombre.format(oom)}` : "—", periode ? `Cumul ${periode}` : undefined),
    rendreTuileStat(
      "Instances",
      dFront?.instances == null && dApi?.instances == null ? "—" : `front ${ouTiret(dFront?.instances, fmtNombre)} · API ${ouTiret(dApi?.instances, fmtNombre)}`,
      "Maximum du dernier jour",
    ),
  ].join("");

  const graphesCpuRam = (["front", "api"] as const)
    .map((service) => {
      const jours = service === "front" ? front : api;
      const nom = NOMS_SERVICE[service];
      const limiteCpu = jours.at(-1)?.cpu_limite ?? PLAN_CPU;
      const limiteRam = jours.at(-1)?.ram_limite_mo ?? PLAN_RAM_MO;
      return `<div>${rendreEvolution({
        titre: `CPU ${nom} (vCPU)`,
        unite: "vCPU",
        affichage,
        jours,
        fractionnaire: true,
        plafond: limiteCpu,
        series: [
          { libelle: "Moyenne", couleur: COULEURS_VIZ[0]!, valeur: (j) => j.cpu_moy },
          { libelle: "Pic", couleur: COULEURS_VIZ[1]!, valeur: (j) => j.cpu_pic },
        ],
      })}${rendreEvolution({
        titre: `RAM ${nom} (Mo)`,
        unite: "Mo",
        affichage,
        jours,
        fractionnaire: true,
        plafond: limiteRam,
        series: [
          { libelle: "Moyenne", couleur: COULEURS_VIZ[0]!, valeur: (j) => j.ram_moy_mo },
          { libelle: "Pic", couleur: COULEURS_VIZ[1]!, valeur: (j) => j.ram_pic_mo },
        ],
      })}</div>`;
    })
    .join("");

  const grapheBande = rendreEvolution({
    titre: "Bande passante par jour (Mo)",
    unite: "Mo",
    affichage,
    jours: front.length >= api.length ? front : api,
    series: [
      { libelle: NOMS_SERVICE.front, couleur: COULEURS_VIZ[0]!, valeur: (j) => front.find((x) => x.jour === j.jour)?.bande_passante_mo ?? null },
      { libelle: NOMS_SERVICE.api, couleur: COULEURS_VIZ[1]!, valeur: (j) => api.find((x) => x.jour === j.jour)?.bande_passante_mo ?? null },
    ],
  });

  const grapheHttp = (jours: JourHebergement[], nom: string) =>
    jours.length === 0
      ? ""
      : affichage === "barres"
        ? rendreBarresEmpilees({ titre: `Requêtes HTTP ${nom}`, jours, segments: segmentsHttp })
        : rendreEvolution({
            titre: `Requêtes HTTP ${nom}`,
            affichage: "courbes",
            jours,
            series: segmentsHttp(jours[0]!).map((s, i) => ({
              libelle: s.libelle,
              couleur: COULEURS_VIZ[i]!,
              valeur: (j: JourHebergement) => segmentsHttp(j)[i]!.valeur,
            })),
          });

  const graphesLatence = (["front", "api"] as const)
    .map((service) =>
      rendreEvolution({
        titre: `Latence HTTP ${NOMS_SERVICE[service]} (ms)`,
        unite: "ms",
        affichage,
        jours: service === "front" ? front : api,
        series: [
          { libelle: "p50", couleur: COULEURS_VIZ[0]!, valeur: (j) => j.latence_p50_ms },
          { libelle: "p95", couleur: COULEURS_VIZ[1]!, valeur: (j) => j.latence_p95_ms },
          { libelle: "p99", couleur: COULEURS_VIZ[2]!, valeur: (j) => j.latence_p99_ms },
        ],
      }),
    )
    .join("");

  const quotidienHtml =
    lignes.length > 0
      ? `<div class="mt-3 grid grid-cols-2 gap-3 sm:grid-cols-3">${tuiles}</div>${graphesCpuRam}${grapheBande}${grapheHttp(front, NOMS_SERVICE.front)}${grapheHttp(api, NOMS_SERVICE.api)}${graphesLatence}`
      : "";

  return quotidienHtml;
}

function rendreMetriquesTemporelles(
  metriques: TableauMetriques,
  f: FiltresAudience,
  fenetre: FenetreMetriques,
): string {
  const liensFenetre = (Object.keys(FENETRES_METRIQUES) as FenetreMetriques[])
    .map(
      (cle) =>
        `<a class="selecteur__option" href="${echHtml(`${hrefStatistiques(f, cle)}#hebergement`)}"${fenetre === cle ? ` aria-current="page"` : ""}>${echHtml(FENETRES_METRIQUES[cle])}</a>`,
    )
    .join("");

  const sections: string[] = [];
  let pasAffiche: string | null = null;

  for (const cle of ["front", "api"] as const) {
    const srv = metriques.services?.[cle];
    const extrait = extraireFenetreMetriques(srv, fenetre);
    if (!srv || !extrait) continue;
    pasAffiche ??= extrait.pasLibelle;
    const estHoraire = extrait.pasLibelle === "1 h";
    const limCpu = srv.limites?.cpu ?? PLAN_CPU;
    const limRam = srv.limites?.ram_mo ?? PLAN_RAM_MO;

    const panneaux = [
      rendreSerieTemporelle({
        titre: "Mémoire RAM (Mo)",
        groupe: cle,
        extrait,
        unite: "Mo",
        plafond: limRam,
        decimales: 1,
        series: [
          { libelle: "Working set", couleur: COULEURS_VIZ[0]!, valeur: (p) => p.ram_mo },
          { libelle: "RSS anonyme", couleur: COULEURS_VIZ[2]!, aire: false, valeur: (p) => p.rss_mo },
          ...(estHoraire
            ? [{ libelle: "Pic horaire", couleur: COULEURS_VIZ[1]!, tirets: true, aire: false, valeur: (p: { ram_pic_mo?: number | null }) => p.ram_pic_mo }]
            : []),
        ],
      }),
      rendreSerieTemporelle({
        titre: "Processeur CPU (vCPU)",
        groupe: cle,
        extrait,
        unite: "vCPU",
        plafond: limCpu,
        fractionnaire: true,
        decimales: 3,
        series: [
          { libelle: "Moyenne", couleur: COULEURS_VIZ[0]!, valeur: (p) => p.cpu },
          ...(estHoraire
            ? [{ libelle: "Pic horaire", couleur: COULEURS_VIZ[1]!, tirets: true, aire: false, valeur: (p: { cpu_pic?: number | null }) => p.cpu_pic }]
            : []),
        ],
      }),
      rendreSerieTemporelle({
        titre: `Requêtes HTTP (par ${extrait.pasLibelle})`,
        groupe: cle,
        extrait,
        decimales: 0,
        series: [
          { libelle: "Requêtes", couleur: COULEURS_VIZ[0]!, valeur: (p) => p.http },
          { libelle: "Erreurs 5xx", couleur: "var(--grafana-oom)", aire: false, valeur: (p) => p.http_5xx },
        ],
      }),
      rendreSerieTemporelle({
        titre: "Latence HTTP p95 (ms)",
        groupe: cle,
        extrait,
        unite: "ms",
        decimales: 1,
        series: [{ libelle: "p95", couleur: COULEURS_VIZ[1]!, valeur: (p) => p.p95_ms }],
      }),
    ].filter(Boolean);

    if (panneaux.length > 0) {
      sections.push(
        `<div class="mt-6"><h3 class="text-base font-semibold">${echHtml(srv.nom || NOMS_SERVICE[cle])} <span class="ml-1 text-xs font-normal text-gris">(${echHtml(fmtDecimal.format(limCpu))} vCPU · ${echHtml(fmtNombre.format(Math.round(limRam)))} Mo)</span></h3><div class="mt-3 grid gap-4 lg:grid-cols-2">${panneaux.join("")}</div></div>`,
      );
    }
  }

  const db = metriques.services?.db;
  const extraitDb = extraireFenetreMetriques(db, fenetre);
  if (db && extraitDb) {
    pasAffiche ??= extraitDb.pasLibelle;
    const limCpu = db.limites?.cpu ?? 0.1;
    const limRam = db.limites?.ram_mo ?? 256;
    const limDisque = db.limites?.disque_mo ?? 1024;
    const limConn = db.limites?.connexions ?? 100;
    const panneauxDb = [
      rendreSerieTemporelle({
        titre: "Mémoire RAM (Mo)",
        groupe: "db",
        extrait: extraitDb,
        unite: "Mo",
        plafond: limRam,
        decimales: 1,
        series: [{ libelle: "RAM", couleur: COULEURS_VIZ[0]!, valeur: (p) => p.ram_mo }],
      }),
      rendreSerieTemporelle({
        titre: "Processeur CPU (vCPU)",
        groupe: "db",
        extrait: extraitDb,
        unite: "vCPU",
        plafond: limCpu,
        fractionnaire: true,
        decimales: 3,
        series: [
          { libelle: "Moyenne", couleur: COULEURS_VIZ[0]!, valeur: (p) => p.cpu },
          ...(extraitDb.pasLibelle === "1 h"
            ? [{ libelle: "Pic horaire", couleur: COULEURS_VIZ[1]!, tirets: true, aire: false, valeur: (p: { cpu_pic?: number | null }) => p.cpu_pic }]
            : []),
        ],
      }),
      rendreSerieTemporelle({
        titre: "Stockage disque (Mo)",
        groupe: "db",
        extrait: extraitDb,
        unite: "Mo",
        plafond: limDisque,
        decimales: 1,
        series: [{ libelle: "Utilisé", couleur: COULEURS_VIZ[2]!, valeur: (p) => p.disque_mo }],
      }),
      rendreSerieTemporelle({
        titre: "Connexions actives",
        groupe: "db",
        extrait: extraitDb,
        plafond: limConn,
        decimales: 0,
        series: [{ libelle: "Connexions", couleur: COULEURS_VIZ[3]!, valeur: (p) => p.connexions }],
      }),
    ].filter(Boolean);

    if (panneauxDb.length > 0) {
      sections.push(
        `<div class="mt-6"><h3 class="text-base font-semibold">${echHtml(db.nom || "bellecopie-db")} <span class="ml-1 text-xs font-normal text-gris">(PostgreSQL · ${echHtml(fmtDecimal.format(limCpu))} vCPU · ${echHtml(fmtNombre.format(Math.round(limRam)))} Mo · ${echHtml(fmtNombre.format(Math.round(limDisque)))} Mo disque)</span></h3><div class="mt-3 grid gap-4 lg:grid-cols-2">${panneauxDb.join("")}</div></div>`,
      );
    }
  }

  if (sections.length === 0) return "";

  const dateGen = metriques.genere_le ? new Date(metriques.genere_le) : null;
  const horodate =
    dateGen && !Number.isNaN(dateGen.getTime())
      ? `${fmtDateCourte.format(dateGen)} ${String(dateGen.getUTCHours()).padStart(2, "0")}:${String(dateGen.getUTCMinutes()).padStart(2, "0")} UTC`
      : "";

  return `<div class="mt-4 flex flex-wrap items-center justify-between gap-3 rounded-lg border p-3 text-sm">
<div class="flex flex-wrap items-center gap-x-3 gap-y-2"><span class="font-semibold">Fenêtre</span><div class="selecteur max-w-full flex-wrap" role="group" aria-label="Fenêtre des métriques matérielles">${liensFenetre}</div></div>
<p class="m-0 text-xs text-gris">${pasAffiche ? `Pas de ${echHtml(pasAffiche)}` : ""}${horodate ? ` · Relevé du ${echHtml(horodate)} (mis à jour chaque heure)` : ""}</p>
</div>
<p class="mt-2 text-xs text-gris">Survolez un graphique pour lire les valeurs synchronisées à un instant précis. Traits verticaux : <span class="font-medium" style="color:var(--color-accent)">déploiement</span>, <span class="font-medium" style="color:var(--serie-4)">redémarrage</span>, <span class="font-medium" style="color:var(--grafana-oom)">OOM</span>.</p>
${sections.join("")}`;
}

function rendreSectionHebergement(
  lignesQuotidiennes: JourHebergement[],
  metriques: TableauMetriques | null,
  f: FiltresAudience,
  fenetre: FenetreMetriques,
  periode: string,
): string {
  const tempsReel = metriques ? rendreMetriquesTemporelles(metriques, f, fenetre) : "";
  const quotidien = rendreHebergement(lignesQuotidiennes, f.affichage, periode);

  if (!tempsReel && !quotidien) {
    return `<section class="mt-10" aria-labelledby="hebergement"><h2 id="hebergement" class="titre-section">Hébergement Render</h2><p class="mt-2 max-w-3xl text-sm leading-relaxed">Forfait actuel : ${echHtml(fmtDecimal.format(PLAN_CPU))} vCPU / ${PLAN_RAM_MO} Mo RAM par service (${echHtml(NOMS_SERVICE.front)} et ${echHtml(NOMS_SERVICE.api)}).</p><p class="mt-4 texte-info">Les métriques d'hébergement ne sont pas encore disponibles.</p></section>`;
  }

  if (tempsReel) {
    const blocQuotidien = quotidien
      ? `<details class="mt-6 rounded-lg border p-4"><summary class="lien cursor-pointer text-sm font-medium">Agrégats quotidiens (bande passante et cumuls par jour)</summary><div class="mt-4">${quotidien}</div></details>`
      : "";
    return `<section class="mt-10" aria-labelledby="hebergement"><h2 id="hebergement" class="titre-section">Hébergement Render</h2>${tempsReel}${blocQuotidien}</section>`;
  }

  return `<section class="mt-10" aria-labelledby="hebergement"><h2 id="hebergement" class="titre-section">Hébergement Render</h2><p class="mt-2 max-w-3xl text-sm leading-relaxed">Forfait actuel : ${echHtml(fmtDecimal.format(PLAN_CPU))} vCPU / ${PLAN_RAM_MO} Mo RAM par service (${echHtml(NOMS_SERVICE.front)} et ${echHtml(NOMS_SERVICE.api)}).</p>${quotidien}</section>`;
}

export async function vueStatistiques(sp: Record<string, string | string[] | undefined>): Promise<ResultatPage> {
  const f = lireFiltresStats(sp);
  const fenetre = lireFenetreMetriques(sp);
  const [tableau, metriques] = await Promise.all([
    lireJson<TableauAudience>("audience/").catch(() => null),
    lireJson<TableauMetriques>("hebergement/").catch(() => null),
  ]);
  const s = tableau ? syntheseAudience(tableau, f) : null;
  const d = s?.dernier;
  const periode = s && d ? `du ${fmtDateCourte.format(enDate(s.depuis))} au ${fmtDateCourte.format(enDate(d.jour))}` : "";

  let contenu: string;
  if (!s) {
    const blocHeb = metriques ? rendreSectionHebergement([], metriques, f, fenetre, "") : "";
    contenu = blocHeb
      ? `${blocHeb}<p class="mt-6 texte-info">Les statistiques d'audience ne sont pas encore disponibles.</p>`
      : `<p class="mt-6 texte-info">Les statistiques ne sont pas encore disponibles.</p>`;
  } else {
    const liensPeriode = (Object.keys(PERIODES) as Periode[])
      .map(
        (p) =>
          `<a class="selecteur__option" href="${echHtml(hrefStatistiques({ ...f, periode: p }, fenetre))}"${f.periode === p ? ` aria-current="page"` : ""}>${echHtml(PERIODES[p])}</a>`,
      )
      .join("");
    const liensAff = (["barres", "courbes"] as const)
      .map(
        (a) =>
          `<a class="selecteur__option" href="${echHtml(hrefStatistiques({ ...f, affichage: a }, fenetre))}"${f.affichage === a ? ` aria-current="page"` : ""}>${a === "courbes" ? "Courbes" : "Barres"}</a>`,
      )
      .join("");
    const form = `<form method="get" action="/statistiques" class="mt-6 flex flex-col gap-3 rounded-lg border p-4 text-sm"><div class="flex flex-wrap items-center gap-x-4 gap-y-2"><span class="font-semibold">Période</span><div class="selecteur" role="group" aria-label="Période">${liensPeriode}</div></div><div class="flex flex-wrap items-end gap-3"><label class="flex flex-col gap-1"><span class="text-gris">Du</span><input type="date" name="du" min="${echHtml(s.bornes.min)}" max="${echHtml(s.bornes.max)}" value="${echHtml(f.du ?? "")}" class="rounded border px-2 py-1"></label><label class="flex flex-col gap-1"><span class="text-gris">Au</span><input type="date" name="au" min="${echHtml(s.bornes.min)}" max="${echHtml(s.bornes.max)}" value="${echHtml(f.au ?? "")}" class="rounded border px-2 py-1"></label>${f.affichage !== FILTRES_DEFAUT.affichage ? `<input type="hidden" name="affichage" value="${echHtml(f.affichage)}">` : ""}${fenetre !== FENETRE_METRIQUES_DEFAUT ? `<input type="hidden" name="fenetre" value="${echHtml(fenetre)}">` : ""}<button type="submit" class="capsule">Appliquer les dates</button></div><div class="flex flex-wrap items-center gap-x-4 gap-y-2"><span class="font-semibold">Graphiques</span><div class="selecteur" role="group" aria-label="Affichage des graphiques">${liensAff}</div></div></form>`;

    if (!d) {
      const blocHeb = metriques ? rendreSectionHebergement([], metriques, f, fenetre, "") : "";
      contenu = `${form}<p class="mt-6 texte-info">Aucun jour compté sur ces dates.</p>${blocHeb}`;
    } else {
      const blocPics =
        s.pics.length > 0
          ? `<section class="mt-4 rounded-lg border p-4 text-sm leading-relaxed" aria-labelledby="pics"><h2 id="pics" class="font-semibold">Pics de fréquentation</h2><ul class="mt-2 flex flex-col gap-2">${s.pics
              .map((p) => {
                const reseaux =
                  p.reseaux.length > 0
                    ? ` ${p.reseaux.map((r) => `${fmtPourcent.format(r.part)} viennent de ${r.reseau}${r.pays ? ` (${r.pays})` : ""}`).join(", ")}.`
                    : " Réseaux d'origine non comptés ce jour-là.";
                const unePage = p.unePage != null ? ` ${fmtPourcent.format(p.unePage)} n'ont lu qu'une page.` : "";
                return `<li><strong>${echHtml(fmtDateCourte.format(enDate(p.jour)))}</strong> : ${echHtml(fmtNombre.format(p.visiteurs))} visiteurs, contre ${echHtml(fmtNombre.format(p.mediane))} d'ordinaire.${echHtml(reseaux)}${echHtml(unePage)}</li>`;
              })
              .join("")}</ul><p class="mt-2 text-xs text-gris">Un pic venu de quelques hébergeurs, où chaque visiteur ne lit qu'une page, est le plus souvent l'œuvre de robots qui exécutent le JavaScript comme un navigateur.</p></section>`
          : "";

      const detailVisiteurs =
        [
          s.veille ? `${fmtNombre.format(s.veille.visiteurs)} la veille` : "",
          typeof d.robots_hebergeurs === "number" ? `${fmtNombre.format(d.robots_hebergeurs)} robots aspirateurs exclus` : "",
        ]
          .filter(Boolean)
          .join(" · ") || undefined;

      const tuiles = `<div class="mt-3 grid grid-cols-2 gap-3 sm:grid-cols-3">${rendreTuileStat("Visiteurs", fmtNombre.format(d.visiteurs), detailVisiteurs)}${rendreTuileStat("Pages lues", fmtNombre.format(d.pages_chargees), `Au plus ${fmtNombre.format(d.visiteurs_plafond)} navigateurs`)}${rendreTuileStat("Téléchargements", fmtNombre.format(d.telechargements), "PDF et LaTeX")}${rendreTuileStat("Requêtes de robots d'IA", fmtNombre.format(requetesIa(d)), `Sur ${fmtNombre.format(d.requetes)} requêtes en tout`)}${rendreTuileStat("Appels au serveur MCP", fmtNombre.format(d.mcp), `${fmtNombre.format(d.mcp_outils_appeles)} outils appelés`)}${rendreTuileStat("Temps de réponse (95 %)", d.temps_p95_ms == null ? "—" : `${fmtNombre.format(d.temps_p95_ms)} ms`, `${fmtNombre.format(d.http_5xx)} erreurs serveur`)}</div>`;

      const grapheVisiteurs = rendreEvolution({
        titre: "Visiteurs humains par jour",
        affichage: f.affichage,
        jours: s.jours,
        series: [{ libelle: "Visiteurs", couleur: COULEURS_VIZ[0]!, valeur: (j) => j.visiteurs }],
      });
      const grapheRobots = s.jours.some((j) => typeof j.robots_hebergeurs === "number")
        ? rendreEvolution({
            titre: "Robots aspirateurs par jour (exclus des visiteurs)",
            affichage: f.affichage,
            jours: s.jours,
            series: [{ libelle: "Robots aspirateurs", couleur: COULEURS_VIZ[1]!, valeur: (j) => (typeof j.robots_hebergeurs === "number" ? j.robots_hebergeurs : null) }],
          })
        : "";
      const graphePages = rendreEvolution({
        titre: "Pages lues par jour",
        affichage: f.affichage,
        jours: s.jours,
        series: [{ libelle: "Pages lues", couleur: COULEURS_VIZ[0]!, valeur: (j) => j.pages_chargees }],
      });
      const grapheRepart =
        f.affichage === "barres"
          ? rendreBarresEmpilees({ titre: "Requêtes par type de visiteur", jours: s.jours, segments: repartitionRequetes })
          : rendreEvolution({
              titre: "Requêtes par type de visiteur",
              affichage: "courbes",
              jours: s.jours,
              series: repartitionRequetes(d).map((r, i) => ({
                libelle: r.libelle,
                couleur: COULEURS_VIZ[i]!,
                valeur: (j: JourAudience) => repartitionRequetes(j)[i]!.valeur,
              })),
            });
      const grapheAppareils = rendrePartage(`Appareils des visiteurs, ${periode}`, [
        { libelle: "Ordinateur", valeur: sommeAudience(s.jours, "ordinateur") },
        { libelle: "Mobile", valeur: sommeAudience(s.jours, "mobile") },
      ]);
      const grapheTemps = rendreEvolution({
        titre: "Temps de réponse du site (ms)",
        unite: "ms",
        affichage: f.affichage,
        jours: s.jours,
        series: [
          { libelle: "Médiane", couleur: COULEURS_VIZ[0]!, valeur: (j) => (j.temps_p50_ms as number | null) ?? null },
          { libelle: "95 % des requêtes", couleur: COULEURS_VIZ[1]!, valeur: (j) => j.temps_p95_ms },
        ],
      });

      const tableJours = `<section class="mt-8"><h2 class="titre-section">Jour par jour</h2><div class="mt-3 overflow-x-auto" role="region" aria-label="Jour par jour" tabindex="0"><table class="w-full min-w-[44rem] border-collapse text-sm tabular-nums"><thead><tr class="border-b text-gris">${["Jour", "Visiteurs", "Pages lues", "Téléch.", "Requêtes", "Robots d'IA", "MCP", "Erreurs 5xx"].map((c, i) => `<th scope="col" class="px-2 py-2 ${i ? "text-right" : "text-left"}">${echHtml(c)}</th>`).join("")}</tr></thead><tbody>${[...s.jours]
        .reverse()
        .map(
          (j) =>
            `<tr class="border-b"><th scope="row" class="px-2 py-2 text-left font-normal">${echHtml(fmtDateCourte.format(enDate(j.jour)))}</th>${[j.visiteurs, j.pages_chargees, j.telechargements, j.requetes, requetesIa(j), j.mcp, j.http_5xx].map((v) => `<td class="px-2 py-2 text-right">${echHtml(fmtNombre.format(v))}</td>`).join("")}</tr>`,
        )
        .join("")}</tbody></table></div></section>`;

      contenu = `${form}<p class="mt-4 text-sm text-gris">${s.jours.length} jour${s.jours.length > 1 ? "s" : ""} (${echHtml(periode)}). Chiffres du dernier jour, le ${echHtml(fmtDateComplete.format(enDate(d.jour)))} :</p>${blocPics}${tuiles}<p class="texte-aide mt-6 mb-0">Touchez ou cliquez un graphique pour afficher ses valeurs.</p>${grapheVisiteurs}${grapheRobots}${graphePages}${grapheRepart}${grapheAppareils}${rendreTableClassement("Humains : réseaux des visiteurs", "Fournisseur d'accès (pays)", s.reseaux, "Visiteurs")}${rendreTableClassement("Robots aspirateurs : hébergeurs exclus des visiteurs", "Hébergeur (pays)", s.hebergeurs, "Navigateurs")}${grapheTemps}${rendreSectionHebergement(s.hebergement, metriques, f, fenetre, periode)}${tableJours}<p class="mt-8 text-sm text-gris">Classements ${echHtml(periode)}</p>${rendreTableClassement("Pages les plus lues", "Page", s.pages, "Vues")}${rendreTableClassement("Robots d'IA", "Robot", s.agentsIa, "Requêtes")}${rendreTableClassement("Pages lues par les robots d'IA", "Page", s.pagesIa, "Requêtes")}${rendreTableClassement("Serveur MCP", "Outil ou client", s.mcp, "Appels")}<details class="mt-8 text-sm leading-relaxed"><summary class="lien cursor-pointer">Comment ces nombres sont comptés</summary><ul class="mt-3 flex max-w-3xl list-disc flex-col gap-2 pl-5"><li>Un visiteur est un navigateur (adresse et logiciel) qui charge une page et exécute ses scripts. Les robots qui se font passer pour un navigateur ne chargent que le HTML : ils ne comptent que dans le plafond « au plus N navigateurs ».</li><li>Les robots d'IA sont reconnus à leur nom déclaré, puis aux plages d'adresses que publient OpenAI, Perplexity et Google.</li><li>Les appels MCP sont les requêtes reçues par le serveur MCP public du site (/mcp).</li><li>Les réseaux sont les opérateurs (fournisseur d'accès, hébergeur) d'où viennent les visiteurs, retrouvés chaque nuit dans une base publique, sans envoyer ni publier d'adresse. Les navigateurs venus d'hébergeurs (Huawei Cloud, Tencent, Alibaba, Amazon, Google Cloud, OVH…) sont des robots, même s'ils exécutent les scripts : ils sont retirés des visiteurs depuis le 20 décembre 2026. Un pic est un jour où les visiteurs dépassent trois fois la médiane des sept jours précédents.</li><li>L'hébergement reprend les métriques Render des trois services (front, API, base PostgreSQL), relevées toutes les heures en pas de 5 minutes sur 48 heures et en pas d'une heure sur 90 jours, sans identifiant interne ni détail brut. La ligne en pointillé est la limite du forfait.</li></ul></details>`;
    }
  }

  return {
    type: "page",
    status: 200,
    cacheControl: "public, s-maxage=300, stale-while-revalidate=3600",
    meta: metaPage({
      titre: "Statistiques",
      titrePartage: `Statistiques · ${MARQUE}`,
      description:
        "Fréquentation du site, jour par jour : visiteurs, pages lues, robots d'IA et appels MCP, sans cookie ni traceur.",
      canonical: "/statistiques",
      noindex: true,
    }),
    corps: `<div class="cadre mx-auto max-w-5xl"><h1 class="titre-page">Statistiques du site</h1><p class="mt-4 max-w-3xl text-sm leading-relaxed">Comptées chaque nuit à partir des journaux de l'hébergeur, sans cookie ni traceur. Les adresses IP ne sont ni conservées ni publiées. Jours en temps universel.</p>${contenu}</div>`,
  };
}

// ------------------------------------------------------------ /couverture-x-ens

const fmtDateParisLong = { format: formaterDateParisLong };
const fmtDateParisCourt = { format: formaterDateParisCourt };

function rendreTableauBilan(
  titre: string,
  premiereColonne: string,
  lignes: LigneBilan[],
  groupe?: "matiere" | "banque",
  ecrits?: boolean,
): string {
  const ths = colonnesBilan
    .map(([, nom]) => `<th scope="col" class="max-w-24 px-2 py-3 text-right align-bottom font-medium">${echHtml(nom)}</th>`)
    .join("");
  const trs = lignes
    .map((l) => {
      let nomHtml: string;
      if (groupe) {
        const sp = new URLSearchParams({ [groupe]: l.nom, ...(ecrits ? { modalite: "écrit" } : {}) });
        nomHtml = `<a class="lien" href="/couverture-x-ens/epreuves?${echHtml(sp.toString())}">${echHtml(l.nom)}</a>`;
      } else {
        nomHtml = echHtml(l.nom);
      }
      const tds = colonnesBilan.map(([cle]) => `<td class="px-2 py-2 text-right">${l[cle] ?? "—"}</td>`).join("");
      return `<tr class="border-b"><th scope="row" class="px-2 py-2 text-left font-medium">${nomHtml}</th>${tds}</tr>`;
    })
    .join("");
  return `<section class="mt-8"><h2 class="titre-section">${echHtml(titre)}</h2><div class="mt-3 overflow-x-auto" role="region" aria-label="${echHtml(titre)}" tabindex="0"><table class="w-full min-w-[52rem] border-collapse text-sm tabular-nums"><thead><tr class="border-b text-gris"><th scope="col" class="px-2 py-3 text-left">${echHtml(premiereColonne)}</th>${ths}</tr></thead><tbody>${trs}</tbody></table></div></section>`;
}

export async function vueCouvertureXEns(): Promise<ResultatPage> {
  const bilan = await lireBilan();
  let contenu: string;
  if (!bilan) {
    contenu = `<p class="mt-4">Le relevé est temporairement indisponible sur cette page. <a class="lien" href="${echHtml(`${campagne}/bilans`)}">Consulter les bilans sur GitHub</a>.</p>`;
  } else {
    const lienExcel =
      typeof bilan.sha256_classeur === "string" && /^[a-f0-9]{64}$/.test(bilan.sha256_classeur)
        ? `<a class="lien" href="${echHtml(`${DEPOT_CORRIGES_URL}/raw/refs/heads/master/campagnes/x-ens/bilans/classeurs/bilan-${bilan.sha256_classeur}.xlsx`)}">Télécharger le tableau Excel</a>`
        : "";
    const tableauxEcrits =
      rendreTableauBilan("Écrits par matière", "Matière", bilan.matieres, "matiere", true) +
      rendreTableauBilan("Écrits par concours ou banque", "Concours ou banque", bilan.banques, "banque", true);
    const tableauxModalites = bilan.toutes_modalites
      ? rendreTableauBilan("Toutes les épreuves par matière", "Matière", bilan.toutes_modalites.matieres, "matiere") +
        rendreTableauBilan("Toutes les épreuves par concours ou banque", "Concours ou banque", bilan.toutes_modalites.banques, "banque") +
        `<details class="mt-8"><summary class="lien cursor-pointer">Voir le détail des écrits</summary>${tableauxEcrits}</details>`
      : tableauxEcrits;

    contenu = `<p class="mt-4 max-w-3xl text-sm leading-relaxed">Relevé du <time datetime="${echHtml(bilan.date)}">${echHtml(fmtDateParisLong.format(new Date(bilan.date)))}</time> (Paris). La signature GPT-6.2 Astra Ultra atteste la rédaction ou la révision du corrigé brut et du corrigé guidé. La vérification sur le site porte sur les deux textes et leurs deux PDF.</p><p class="mt-3 flex flex-wrap gap-x-5 gap-y-2 text-sm">${lienExcel}<a class="lien" href="/couverture-x-ens/epreuves">Rechercher une épreuve et sa signature</a><a class="lien" href="${echHtml(`${DEPOT_CORRIGES_URL}/blob/master/campagnes/x-ens/bilans/${bilan.fichier}`)}">Tableau sur GitHub</a><a class="lien" href="${echHtml(`${DEPOT_CORRIGES_URL}/blob/master/campagnes/x-ens/documents-manquants.tsv`)}">Documents à retrouver</a></p>${rendreTableauBilan("Ensemble des épreuves", "Périmètre", bilan.perimetres)}<p class="mt-2 text-sm text-gris">Une épreuve commune compte une fois. Un fascicule oral peut regrouper plusieurs planches.</p>${tableauxModalites}`;
  }

  return {
    type: "page",
    status: 200,
    cacheControl: "public, s-maxage=300, stale-while-revalidate=3600",
    meta: metaPage({
      titre: "Corrigés de Polytechnique et des ENS",
      titrePartage: `Corrigés de Polytechnique et des ENS · ${MARQUE}`,
      description:
        "Suivi des épreuves, des corrigés signés GPT-6.2 Astra Ultra et de leur vérification sur le site, par session, matière et banque.",
      canonical: "/couverture-x-ens",
    }),
    corps: `<div class="cadre mx-auto max-w-5xl"><h1 class="titre-page">Corrigés de Polytechnique et des ENS</h1>${contenu}</div>`,
  };
}

function lienFicheRegistre(e: EpreuveRegistre): string | undefined {
  const url = e["fiche du site"];
  return url.startsWith("https://sujet-corriges.ai/epreuves/") ? url.slice("https://sujet-corriges.ai".length) : undefined;
}

export async function vueCouvertureXEnsEpreuves(
  params: Record<string, string | string[] | undefined>,
): Promise<ResultatPage> {
  const chemin = "/couverture-x-ens/epreuves";
  const taille = 30;
  const groupe = groupeDemande(params);
  const recherche = typeof params.q === "string" ? params.q.trim().slice(0, 160) : "";
  const pageDemandee = typeof params.page === "string" ? Number(params.page) : 1;
  const bilan = await lireBilan();
  const lignes = bilan ? await chargerEpreuves(bilan.fichier, bilan.blob_tableau) : null;
  const epreuves = (lignes ?? []).filter((e) => duGroupe(e, groupe));
  const resultats = chercherEpreuves(epreuves, recherche);
  const pages = Math.max(1, Math.ceil(resultats.length / taille));
  const page = Number.isSafeInteger(pageDemandee) ? Math.min(pages, Math.max(1, pageDemandee)) : 1;
  const debut = (page - 1) * taille;

  const lienPage = (n: number) => {
    const args = new URLSearchParams({ ...groupe, page: String(n) });
    if (recherche) args.set("q", recherche);
    return `${chemin}?${args}`;
  };

  let contenu: string;
  if (!lignes || !bilan) {
    contenu = `<p class="mt-4">Le tableau est temporairement indisponible. <a class="lien" href="${echHtml(`${campagne}/bilans`)}">Consulter le relevé sur GitHub</a>.</p>`;
  } else {
    const dateReleve = bilan.blob_tableau
      ? `<p class="mt-3 text-sm">Relevé du <time datetime="${echHtml(bilan.date)}">${echHtml(fmtDateParisCourt.format(new Date(bilan.date)))}</time> (Paris).</p>`
      : "";
    const bandeauGroupe =
      Object.keys(groupe).length > 0
        ? `<p class="mt-3 text-sm"><strong>${echHtml(Object.values(groupe).join(" · "))}</strong> · <a class="lien" href="${chemin}">Voir toutes les épreuves</a></p>`
        : "";
    const caches = Object.entries(groupe)
      .map(([nom, val]) => `<input type="hidden" name="${echHtml(nom)}" value="${echHtml(val)}">`)
      .join("");
    const form = `<form action="${chemin}" method="get" class="my-5 flex flex-wrap items-end gap-3" role="search">${caches}<label class="flex flex-col gap-1 text-sm">Rechercher par épreuve, matière, session ou statut<input type="search" name="q" value="${echHtml(recherche)}" maxlength="160" class="min-w-64 rounded border px-3 py-2"></label><button type="submit" class="rounded border px-4 py-2 text-sm font-medium">Rechercher</button></form>`;

    let corpsTable: string;
    if (resultats.length === 0) {
      corpsTable = `<p>Aucune épreuve ne correspond à cette recherche.</p>`;
    } else {
      const trs = resultats
        .slice(debut, debut + taille)
        .map((e) => {
          const fiche = lienFicheRegistre(e);
          const titre = e.épreuve || e.identifiant;
          const git = e["dossier GitHub"];
          const verifie = e["contrôle positif UTC"];
          const fichiers = controleFichiers(e);
          const titreHtml = fiche
            ? `<a class="lien font-medium" href="${echHtml(fiche)}">${echHtml(titre)}</a>`
            : `<span class="font-medium">${echHtml(titre)}</span>`;
          const metaLigne = [e["concours ou banque"], e.filière, e.session, e.modalité].filter(Boolean).join(" · ");
          const interv = e.modèle
            ? `<span class="font-medium">${echHtml(`${e.modèle} ${e.effort}`)}</span><br>${echHtml(e.intervention)} · ${echHtml(e.vitesse === "Non renseignée" ? "vitesse non renseignée" : e.vitesse)}${e["sessions IA"] ? `<div class="mt-1 text-gris">Session IA · ${echHtml(e["sessions IA"])}</div>` : ""}${e["historique éditorial"] ? `<details class="my-1"><summary class="cursor-pointer">Signatures par intervention</summary><ol class="mt-2 list-decimal space-y-2 pl-5">${e["historique éditorial"].split("\n").map((sig) => `<li>${echHtml(sig)}</li>`).join("")}</ol></details>` : ""}${git.startsWith("https://github.com/knoel99/corriges-concours/tree/") ? `<a class="lien block" href="${echHtml(`${git.replace("/tree/", "/blob/")}/meta.json`)}">Journal des interventions</a>` : ""}`
            : "—";
          const verifDate =
            verifie && Number.isFinite(Date.parse(verifie))
              ? `<div class="text-gris"><time datetime="${echHtml(verifie)}">${echHtml(fmtDateParisCourt.format(new Date(verifie)))}</time> (Paris)</div>`
              : "";
          const verifFichiers = fichiers
            ? `<div class="mt-2"><div>Fichiers vérifiés le <time datetime="${echHtml(fichiers)}">${echHtml(fmtDateParisCourt.format(new Date(fichiers)))}</time> (Paris)</div>${(["brut", "guide"] as const)
                .map((mode) => {
                  const base = `corriges/${e.identifiant}/${mode}`;
                  const edition = mode === "brut" ? "Brut" : "Guidé";
                  return `<div>${edition} · <a class="lien" href="${echHtml(hrefDocument(`${base}.pdf`))}" aria-label="PDF du corrigé ${edition.toLowerCase()}">PDF</a> · <a class="lien" href="${echHtml(hrefDocument(`${base}.md`))}" aria-label="Markdown du corrigé ${edition.toLowerCase()}">Markdown</a></div>`;
                })
                .join("")}</div>`
            : "";
          const srcs =
            sourcesEpreuve(e)
              .map(({ url, libelle }) => `<a class="lien" href="${echHtml(url)}">${echHtml(libelle)}</a>`)
              .join("") +
            (git.startsWith("https://github.com/knoel99/corriges-concours/tree/")
              ? `<a class="lien" href="${echHtml(git)}">Dossier GitHub</a>`
              : "");
          return `<tr class="border-b align-top"><th scope="row" class="px-2 py-3 text-left font-normal">${titreHtml}<div class="mt-1 text-gris">${echHtml(metaLigne)}</div></th><td class="px-2 py-3">${echHtml(e["couverture GitHub"])}</td><td class="px-2 py-3">${interv}</td><td class="px-2 py-3">${echHtml(e.site)}${verifDate}${verifFichiers}</td><td class="px-2 py-3"><div class="flex flex-col items-start gap-1">${srcs}</div></td></tr>`;
        })
        .join("");

      const navPages =
        pages > 1
          ? `<nav aria-label="Pages des résultats" class="my-5 flex items-center gap-5 text-sm">${page > 1 ? `<a class="lien" href="${echHtml(lienPage(page - 1))}">Précédente</a>` : ""}<span>Page ${page} sur ${pages}</span>${page < pages ? `<a class="lien" href="${echHtml(lienPage(page + 1))}">Suivante</a>` : ""}</nav>`
          : "";

      corpsTable = `<p class="text-sm">Épreuves ${debut + 1} à ${Math.min(debut + taille, resultats.length)} sur ${resultats.length}.</p><div class="mt-3 overflow-x-auto" role="region" aria-label="Résultats par épreuve" tabindex="0"><table class="w-full min-w-[51rem] border-collapse text-sm"><thead><tr class="border-b text-left text-gris">${["Épreuve", "Corrigés signés", "Intervention", "Vérification sur le site", "Sources"].map((t) => `<th scope="col" class="px-2 py-3">${echHtml(t)}</th>`).join("")}</tr></thead><tbody>${trs}</tbody></table></div>${navPages}`;
    }

    contenu = `${dateReleve}${bandeauGroupe}${form}${corpsTable}`;
  }

  return {
    type: "page",
    status: 200,
    cacheControl: "public, s-maxage=300, stale-while-revalidate=3600",
    meta: metaPage({
      titre: "Couverture par épreuve de Polytechnique et des ENS",
      description:
        "Retrouvez le sujet, la signature des corrigés, leur version GitHub et la date de leur vérification sur le site.",
      canonical: chemin,
    }),
    corps: `<div class="cadre mx-auto max-w-6xl"><a href="/couverture-x-ens" class="lien text-sm">Bilan de Polytechnique et des ENS</a><h1 class="titre-page mt-3">Couverture par épreuve</h1>${contenu}</div>`,
  };
}

// ------------------------------------------------------------ Pages légales

export function vueMentionsLegales(): ResultatPage {
  const hebergeurs = HEBERGEURS.map(
    (h) => `<li><strong>${echHtml(h.nom)}</strong> — <a class="lien" href="${echHtml(h.url)}">${echHtml(h.url)}</a><br>${echHtml(h.role)}</li>`,
  ).join("");
  const corps = `<div class="cadre mx-auto max-w-3xl"><h1 class="titre-page">Mentions légales</h1><div class="mt-6 flex flex-col gap-4"><section class="surface p-5"><h2 class="titre-section">Site</h2><p class="mt-3">${echHtml(MARQUE)} — <a class="lien" href="${echHtml(SITE_URL)}">${echHtml(SITE_URL)}</a></p><p class="mt-2">Site gratuit, sans compte, sans publicité et sans vente. Les corrigés sont rédigés par IA ; ils ne sont pas officiels.</p></section><section class="surface p-5"><h2 class="titre-section">Éditeur</h2><p class="mt-3">${echHtml(EDITEUR)}</p></section><section class="surface p-5"><h2 class="titre-section">Contact</h2><p class="mt-3">Par les issues du dépôt public des corrigés : <a class="lien" href="${echHtml(`${DEPOT_CORRIGES_URL}/issues`)}">${echHtml(DEPOT_CORRIGES_URL.replace("https://", ""))}</a>. Une issue est publique : n'y écrivez pas de donnée personnelle.</p></section><section class="surface p-5"><h2 class="titre-section">Hébergement</h2><ul class="mt-3 flex flex-col gap-2">${hebergeurs}</ul></section><section class="surface p-5"><h2 class="titre-section">Contenus</h2><p class="mt-3">Les sujets et rapports du jury appartiennent à leurs auteurs et banques de concours : chaque fiche renvoie vers la source officielle. Les corrigés sont publiés sous licence CC BY 4.0 sur le <a class="lien" href="${echHtml(DEPOT_CORRIGES_URL)}">dépôt public</a>. Les logos restent la propriété de leurs titulaires.</p></section></div></div>`;

  return {
    type: "page",
    status: 200,
    cacheControl: "public, s-maxage=86400, stale-while-revalidate=604800",
    meta: metaPage({
      titre: "Mentions légales",
      description: `Éditeur, contact et hébergeurs de ${MARQUE}.`,
      canonical: "/mentions-legales",
    }),
    corps,
  };
}

export function vueConfidentialite(): ResultatPage {
  const hebergeurs = HEBERGEURS.map(
    (h, i) => `<span>${i > 0 ? " et " : ""}<a class="lien" href="${echHtml(h.url)}">${echHtml(h.nom)}</a></span>`,
  ).join("");
  const corps = `<div class="cadre mx-auto max-w-3xl"><h1 class="titre-page">Politique de confidentialité</h1><div class="mt-6 flex flex-col gap-4"><section class="surface p-5"><h2 class="titre-section">En bref</h2><p class="mt-3">Le site ne collecte aucune donnée personnelle : pas de compte, pas d'inscription, pas de cookie, pas de mesure d'audience. L'éditeur est précisé dans les <a href="/mentions-legales" class="lien">mentions légales</a>.</p><p class="mt-3">Le site n'a pas de compte : il ne demande ni nom, ni adresse e-mail, ni mot de passe. La lecture du catalogue n'enregistre rien.</p></section><section class="surface p-5"><h2 class="titre-section">Cookies et stockage</h2><p class="mt-3">Le site ne pose aucun cookie. Si vous choisissez un thème clair ou sombre, ce choix est gardé dans votre navigateur (stockage local, clé <code>theme</code>) : il n'est jamais envoyé au serveur ni à un tiers, et vous l'effacez avec les données du site.</p></section><section class="surface p-5"><h2 class="titre-section">Adresse IP</h2><p class="mt-3">Pour limiter le nombre de requêtes par visiteur, le serveur garde votre adresse IP en mémoire, le temps d'une fenêtre d'une minute. Elle n'est pas enregistrée en base, ni recoupée, ni transmise à un tiers.</p></section><section class="surface p-5"><h2 class="titre-section">Journaux techniques</h2><p class="mt-3">Comme tout serveur web, les hébergeurs du site enregistrent des journaux techniques (adresse IP, page demandée, date, navigateur) pour assurer le fonctionnement et la sécurité du service, sous leur propre politique de confidentialité : ${hebergeurs}. Le site ne les exploite pas à des fins de suivi.</p></section><section class="surface p-5"><h2 class="titre-section">Contributions sur GitHub</h2><p class="mt-3">Signaler une erreur ou proposer une correction se fait sur GitHub, hors du site. Ce que vous y publiez (issue, pull request, identifiant GitHub) relève de GitHub et de sa propre politique de confidentialité ; le site n'en reçoit rien.</p></section><section class="surface p-5"><h2 class="titre-section">Prestataires</h2><p class="mt-3">Le site n'intègre aucune IA : rien de ce que vous lisez n'est envoyé à un modèle.</p><p class="mt-3">Quand les dons sont ouverts, ils passent par une page de paiement Stripe, hors du site. Stripe y recueille les données du paiement sous sa propre politique de confidentialité ; le site n'en reçoit pas le détail.</p></section><section class="surface p-5"><h2 class="titre-section">Droits</h2><p class="mt-3">Le site ne détenant aucune donnée personnelle, il n'a rien à communiquer ni à effacer. Pour toute question, ouvrez une issue sur le <a class="lien" href="${echHtml(`${DEPOT_CORRIGES_URL}/issues`)}">dépôt public</a> (elle est publique). Vous pouvez aussi déposer une réclamation auprès de la <a class="lien" href="https://www.cnil.fr/fr/plaintes">CNIL</a>.</p></section></div><p class="mt-6">Pas de mesure d'audience, pas de suivi d'erreurs, pas de paiement sur le site, pas de lettre d'information.</p></div>`;

  return {
    type: "page",
    status: 200,
    cacheControl: "public, s-maxage=86400, stale-while-revalidate=604800",
    meta: metaPage({
      titre: "Politique de confidentialité",
      description:
        "Le site se lit sans compte et n'enregistre rien de la lecture. Seul le choix du thème est gardé, dans votre navigateur.",
      canonical: "/confidentialite",
    }),
    corps,
  };
}
