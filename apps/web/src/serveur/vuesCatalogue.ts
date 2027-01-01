/**
 * Vues du catalogue : Accueil (`/`), Catalogue (`/epreuves`), Fiche (`/epreuves/[slug]`),
 * 404, compte JSON (`/epreuves/compte`) et Markdown (`/epreuves/[slug].md`).
 */
import {
  CHAPO_ACCUEIL,
  detailTuile,
  HORS_LIGNE_RECENTES,
  HREF_CATALOGUE,
  HREF_METHODE,
  IDS_RECHERCHE_BANDEAU,
  LIBELLE_LECTURE,
  TITRE_ACCUEIL,
  TITRE_AJOUTEES,
  TITRE_CATEGORIES,
  TITRE_CONCOURS,
  TITRE_RECENTES,
  VIDE_RECENTES,
} from "../lib/accueil.ts";
import { hrefAliasEpreuve } from "../lib/adresseEpreuve.ts";
import { ApiException, detailEpreuve, lirePrompt, lireTexte } from "../lib/api.ts";
import { attributionApercuSujet, dateSourceApercu } from "../lib/apercusSujets.ts";
import { familleBanque, FAMILLES, libelleBanque, libelleConcoursSession, libelleFamille } from "../lib/banques.ts";
import { corrigesPublies, modeCorrige } from "../lib/corriges.ts";
import { fmtNombreFr } from "../lib/formatFr.ts";
import {
  banqueSeule,
  CHEMIN_CATALOGUE,
  etatReferencable,
  hrefFiltres,
  hrefPage,
  lireFiltres,
  serialiserFiltres,
  titreRecherche,
  toutSupprimer,
  type EtatFiltres,
} from "../lib/filtres.ts";
import { lireInstantane } from "../lib/instantane.ts";
import { MENTION_LOGOS } from "../lib/logos.ts";
import { DEPOT_CORRIGES_URL, MARQUE } from "../lib/marque.ts";
import { hrefMarkdown } from "../lib/markdownFiche.ts";
import { adresseDuDocument, ongletDisponible } from "../lib/onglets.ts";
import { DOC_PROMPT, hrefPrompt, modePrompt, type PromptPublic as DonneesPrompt } from "../lib/promptPublic.ts";
import {
  ajoutees,
  documentsFiche,
  effectifsFamilles,
  facettes,
  filtrer,
  menusPage,
  numerosPages,
  paginer,
  recentes,
  regrouperSessions,
  similaires,
  TAILLE_PAGE_SESSIONS,
  trier,
  tuilesConcours,
  type FicheInstantane,
} from "../lib/recherche.ts";
import {
  DESCRIPTION_CATALOGUE,
  DESCRIPTION_SITE,
  descriptionEpreuve,
  donneesFilAriane,
  donneesOrganisation,
  donneesRessource,
  IMAGE_ACCUEIL_META,
  metaPage,
  numeroPage,
  premierParam,
  referencementEpreuve,
  TITRE_CATALOGUE,
  titreEpreuve,
  titreVueEpreuve,
  vueFiche,
  type MetaPage,
} from "../lib/seo.ts";
import {
  rendreBoutonPartager,
  rendreEpreuveTabs,
  rendreFiltresCatalogue,
  rendreListeEpreuves,
  rendreListeSessions,
  rendreLogoBanque,
  rendrePastille,
  rendrePromptPublic,
  type VueDocument,
} from "./composants.ts";
import { echHtml, jsonLd } from "./html.ts";

export type ResultatPage =
  | { type: "page"; status: number; meta: MetaPage; corps: string; cacheControl: string; avecKatexCss?: boolean; q?: string }
  | { type: "redirect"; status: 308; location: string };

export function vueIntrouvable(): ResultatPage {
  return {
    type: "page",
    status: 404,
    cacheControl: "no-store",
    meta: { title: "Page introuvable", robots: { index: false, follow: false } },
    corps: `<div class="cadre mx-auto max-w-3xl"><h1 class="titre-page">Page introuvable</h1><p class="mt-3 text-gris">Cette adresse ne correspond à aucune épreuve.</p><p class="mt-6"><a href="/epreuves" class="lien">Retour au catalogue</a></p></div>`,
  };
}

export function vueErreurServeur(): ResultatPage {
  return {
    type: "page",
    status: 503,
    cacheControl: "no-store",
    meta: { title: "Service momentanément indisponible", robots: { index: false, follow: false } },
    corps: `<div class="cadre mx-auto max-w-3xl"><h1 class="titre-page">Service momentanément indisponible</h1><p class="mt-3 text-gris">Le catalogue ne répond pas pour le moment. Réessayez dans un instant.</p><p class="mt-6"><a href="/epreuves" class="lien">Retour au catalogue</a></p></div>`,
  };
}

export function vueAccueil(fiches: FicheInstantane[] | null): ResultatPage {
  const categories = fiches ? effectifsFamilles(fiches) : [];
  const tuiles = fiches ? tuilesConcours(fiches) : [];
  const groupes = [
    ...FAMILLES.map(({ id, libelle }) => ({ id, libelle, tuiles: tuiles.filter((t) => t.famille === id) })),
    { id: "autres", libelle: "Autres concours", tuiles: tuiles.filter((t) => !t.famille) },
  ].filter((g) => g.tuiles.length > 0);
  const dernieres = fiches ? recentes(fiches) : [];
  const dernieresAjoutees = fiches ? ajoutees(fiches) : [];

  const blocAjoutees = !fiches
    ? `<p class="texte-aide accueil__message">${echHtml(HORS_LIGNE_RECENTES)}</p>`
    : dernieresAjoutees.length === 0
      ? `<p class="texte-aide accueil__message">${echHtml(VIDE_RECENTES)}</p>`
      : rendreListeEpreuves({ fiches: dernieresAjoutees, carrousel: true, libelle: TITRE_AJOUTEES });

  const blocConcours =
    groupes.length > 0
      ? `<section class="accueil__bloc" id="concours" aria-labelledby="concours-titre"><h2 id="concours-titre" class="accueil__h2">${echHtml(TITRE_CONCOURS)}</h2>${groupes
          .map((g) => {
            const h3 = groupes.length > 1 ? `<h3 id="tuiles-${echHtml(g.id)}" class="tuiles__famille">${echHtml(g.libelle)}</h3>` : "";
            const labelBy = groupes.length > 1 ? `tuiles-${g.id}` : "concours-titre";
            const items = g.tuiles
              .map((t) => {
                const href = hrefFiltres({
                  ...toutSupprimer(),
                  concours: [t.libelle],
                  ...(t.famille ? { famille: t.famille } : {}),
                });
                return `<li><a href="${echHtml(href)}" class="tuile" data-concours="${echHtml(t.libelle)}">${rendreLogoBanque(t.libelle)}<span class="tuile__nom">${echHtml(t.libelle)}</span><span class="tuile__detail">${echHtml(detailTuile(t.nombre, t.corrigees))}</span></a></li>`;
              })
              .join("");
            return `<div class="tuiles">${h3}<ul class="tuiles__liste" role="list" aria-labelledby="${echHtml(labelBy)}">${items}</ul></div>`;
          })
          .join("")}<p class="tuiles__mention">${echHtml(MENTION_LOGOS)}</p></section>`
      : "";

  const blocRecentes = !fiches
    ? `<p class="texte-aide accueil__message">${echHtml(HORS_LIGNE_RECENTES)}</p>`
    : dernieres.length === 0
      ? `<p class="texte-aide accueil__message">${echHtml(VIDE_RECENTES)}</p>`
      : rendreListeEpreuves({ fiches: dernieres, carrousel: true, libelle: TITRE_RECENTES });

  const blocCategories =
    categories.length > 0
      ? `<section class="accueil__bloc" aria-labelledby="categories"><h2 id="categories" class="accueil__h2">${echHtml(TITRE_CATEGORIES)}</h2><ul class="categories" role="list">${categories
          .map(
            (c) =>
              `<li><a href="${echHtml(hrefFiltres({ ...toutSupprimer(), famille: c.id }))}" class="categorie" data-famille="${echHtml(c.id)}"><span class="categorie__nom">${echHtml(c.libelle)}</span><span class="categorie__detail">${echHtml(detailTuile(c.nombre, c.corrigees))}</span></a></li>`,
          )
          .join("")}</ul></section>`
      : "";

  const corps = `<div class="cadre accueil">
${jsonLd(donneesOrganisation())}
<section class="accueil__hero" aria-labelledby="accroche"><h1 id="accroche" class="accueil__titre">${echHtml(TITRE_ACCUEIL)}</h1><p class="accueil__chapo">${echHtml(CHAPO_ACCUEIL)}</p><a href="${HREF_CATALOGUE}" class="lien accueil__lien">${echHtml(LIBELLE_LECTURE)}</a></section>
<section class="accueil__bloc" aria-labelledby="ajoutees"><h2 id="ajoutees" class="accueil__h2">${echHtml(TITRE_AJOUTEES)}</h2>${blocAjoutees}</section>
${blocConcours}
<section class="accueil__bloc" aria-labelledby="recentes"><h2 id="recentes" class="accueil__h2">${echHtml(TITRE_RECENTES)}</h2>${blocRecentes}</section>
${blocCategories}
<p class="accueil__methode" id="methode"><a href="${HREF_METHODE}" class="lien">Comment les corrigés sont rédigés</a></p>
</div>`;

  return {
    type: "page",
    status: 200,
    cacheControl: "public, s-maxage=60, stale-while-revalidate=3600",
    meta: metaPage({
      titre: MARQUE,
      titreAbsolu: true,
      description: DESCRIPTION_SITE,
      canonical: "/",
      image: IMAGE_ACCUEIL_META,
    }),
    corps,
  };
}

function rendrePagination(etat: EtatFiltres, page: number, pages: number): string {
  if (pages <= 1) return "";
  const prec =
    page > 1
      ? `<a href="${echHtml(hrefPage(etat, page - 1))}" class="pagination__lien" rel="prev"><span aria-hidden="true">‹</span> Page précédente</a>`
      : "";
  const nums = numerosPages(page, pages)
    .map((n) =>
      n === null
        ? `<li><span aria-hidden="true">…</span></li>`
        : `<li><a href="${echHtml(hrefPage(etat, n))}" class="pagination__lien"${n === page ? ` aria-current="page"` : ""} aria-label="Page ${n}">${n}</a></li>`,
    )
    .join("");
  const suiv =
    page < pages
      ? `<a href="${echHtml(hrefPage(etat, page + 1))}" class="pagination__lien" rel="next">Page suivante <span aria-hidden="true">›</span></a>`
      : "";
  return `<nav class="pagination" aria-label="Pages du catalogue">${prec}<ol class="pagination__numeros">${nums}</ol>${suiv}</nav>`;
}

export function vueCatalogue(
  sp: Record<string, string | string[] | undefined>,
  fiches: FicheInstantane[] | null,
): ResultatPage {
  const etat = lireFiltres(sp);
  const pageDemandee = numeroPage(sp.page);
  if (["galerie", "sessions"].includes(premierParam(sp.affichage) ?? "")) {
    return { type: "redirect", status: 308, location: hrefPage(etat, pageDemandee) };
  }

  // Calcul unifié métadonnées + résultats (une seule passe de filtrage au lieu de deux).
  const ref = etatReferencable(etat);
  const hrefRef = hrefFiltres(ref);
  const filtre = hrefRef !== hrefFiltres(toutSupprimer());

  if (!fiches || fiches.length === 0) {
    return {
      type: "page",
      status: 200,
      cacheControl: "no-store",
      q: etat.q,
      meta: metaPage({
        titre: `${TITRE_CATALOGUE} — ${MARQUE}`,
        titreAbsolu: true,
        titrePartage: TITRE_CATALOGUE,
        description: DESCRIPTION_CATALOGUE,
        canonical: hrefPage(ref, pageDemandee),
        noindex: Boolean(etat.q),
      }),
      corps: `<div class="cadre page-catalogue"><h1 class="titre-page">${echHtml(TITRE_CATALOGUE)}</h1><p class="texte-aide m-0">Le catalogue est momentanément indisponible. Réessayez dans un instant.</p></div>`,
    };
  }

  const filtresResultats = filtrer(fiches, etat);
  const resultats = trier(filtresResultats, etat.tri);
  const menus = facettes(fiches, etat);
  const total = resultats.length;

  const memeRef = hrefFiltres(etat) === hrefRef;
  const menusRef = filtre ? (memeRef ? menus : facettes(fiches, ref)) : null;
  const titreMeta = filtre && menusRef ? titreRecherche(ref, menusRef) : TITRE_CATALOGUE;
  const nRef = filtre ? (memeRef ? total : filtrer(fiches, ref).length) : null;

  const meta = metaPage({
    titre: pageDemandee > 1 ? `${titreMeta}, page ${pageDemandee} — ${MARQUE}` : `${titreMeta} — ${MARQUE}`,
    titreAbsolu: true,
    titrePartage: titreMeta,
    description:
      nRef !== null
        ? `${titreMeta}. ${fmtNombreFr(nRef)} ${nRef === 1 ? "épreuve" : "épreuves"} : sujets, rapports du jury et corrigés rédigés par IA, en lecture libre.`
        : DESCRIPTION_CATALOGUE,
    canonical: hrefPage(ref, pageDemandee),
    noindex: Boolean(etat.q) || total === 0,
  });

  const gardes = [...new URLSearchParams(serialiserFiltres({ ...etat, q: "" }))];
  const champsCaches = IDS_RECHERCHE_BANDEAU.flatMap((formulaire) =>
    gardes.map(
      ([nom, valeur]) =>
        `<input type="hidden" form="${echHtml(formulaire)}" name="${echHtml(nom)}" value="${echHtml(valeur)}">`,
    ),
  ).join("");

  const groupes = !etat.affichage ? regrouperSessions(resultats) : null;
  const pageListe = paginer(resultats, pageDemandee);
  const pageSessions = groupes ? paginer(groupes, pageDemandee, TAILLE_PAGE_SESSIONS) : null;
  const { page, pages } = pageSessions ?? pageListe;
  const sansBanque = banqueSeule(etat) !== null;

  const compteurSessions = groupes
    ? ` en ${fmtNombreFr(groupes.length)} ${groupes.length === 1 ? "session" : "sessions"}`
    : "";

  const blocResultats =
    total === 0
      ? `<div class="catalogue__etat-vide border-t border-filet"><p class="m-0">Aucune épreuve ne correspond à ces critères.</p><a href="${echHtml(hrefFiltres({ ...toutSupprimer(), affichage: etat.affichage }))}" class="bouton">Effacer les filtres</a></div>`
      : pageSessions
        ? rendreListeSessions(pageSessions.elements, sansBanque)
        : rendreListeEpreuves({
            fiches: pageListe.elements,
            libelle: "Épreuves",
            sansBanque,
            compacte: etat.affichage === "liste",
          });

  const corps = `<div class="cadre page-catalogue">
${champsCaches}
${rendreFiltresCatalogue(etat, menusPage(menus, etat), total)}
<div class="resultats-catalogue"><h1 class="resultats-catalogue__titre">${echHtml(titreRecherche(etat, menus))}</h1><p class="resultats-catalogue__nombre">${echHtml(fmtNombreFr(total))} ${total === 1 ? "épreuve" : "épreuves"}${echHtml(compteurSessions)}</p></div>
${blocResultats}
${rendrePagination(etat, page, pages)}
<p class="catalogue__mention-logos">${echHtml(MENTION_LOGOS)}</p>
</div>`;

  return {
    type: "page",
    status: 200,
    cacheControl: "public, s-maxage=60, stale-while-revalidate=3600",
    meta,
    corps,
    q: etat.q,
  };
}

export async function vueFicheEpreuve(
  slug: string,
  sp: Record<string, string | string[] | undefined>,
  fiches: FicheInstantane[] | null,
): Promise<ResultatPage> {
  const doc = premierParam(sp.doc);
  const vue: VueDocument = premierParam(sp.vue) === "source" ? "source" : "lecture";
  let ep;
  try {
    ep = await detailEpreuve(slug);
  } catch (error) {
    if (error instanceof ApiException && error.status === 404) return vueIntrouvable();
    return vueErreurServeur();
  }

  const alias = hrefAliasEpreuve(slug, ep.slug, sp);
  if (alias) return { type: "redirect", status: 308, location: alias };

  const dispo = ongletDisponible(ep);
  const publies = corrigesPublies(ep.copies);
  const ref = referencementEpreuve(ep.slug, doc, dispo, { demande: premierParam(sp.mode), publies });
  const vueAffichee = vueFiche(ref.actif, modeCorrige(premierParam(sp.mode), publies));
  const ongletPrompt = doc === DOC_PROMPT && dispo.sujet;
  const demandeCorrige = premierParam(sp.corrige);
  const adresse = ongletPrompt ? null : adresseDuDocument(ep, ref.actif, premierParam(sp.mode), demandeCorrige);

  const [corpsDoc, donneesPrompt, fichesFinales] = await Promise.all([
    adresse ? lireTexte(ep.slug, adresse) : null,
    ongletPrompt ? lirePrompt(ep.slug).catch((): DonneesPrompt | null => null) : null,
    fiches ? Promise.resolve(fiches) : lireInstantane(),
  ]);

  const meta =
    doc === DOC_PROMPT
      ? metaPage({
          titre: `Prompt — ${titreEpreuve(ep)}`,
          description: `Documents à joindre et prompts pour rédiger le corrigé de ${titreEpreuve(ep)} avec votre IA.`,
          canonical: hrefPrompt(ep.slug),
          noindex: true,
        })
      : metaPage({
          titre: titreVueEpreuve(ep, vueAffichee),
          titrePartage: titreEpreuve(ep),
          description: descriptionEpreuve(ep, vueAffichee),
          canonical: ref.canonical,
          markdown: hrefMarkdown(ep.slug),
          noindex: ref.noindex,
        });

  const proches = fichesFinales ? similaires(fichesFinales, ep.slug) : [];
  const ficheApercu = fichesFinales?.find((f) => f.slug === ep.slug);
  const attribution = ficheApercu?.apercu_sujet ? attributionApercuSujet(ep.concours, ep.slug) : null;
  const dateSource = attribution ? dateSourceApercu(ep.slug) : undefined;

  const avecMarge = !ongletPrompt && (ref.actif === "copie" || ref.actif === "corrige") && vue === "lecture";
  const banque = libelleBanque(ep.concours);
  const concours = libelleConcoursSession(ep.concours, ep.annee);
  const famille = familleBanque(ep.concours);
  const base: EtatFiltres = { ...toutSupprimer(), ...(famille ? { famille } : {}) };
  const niveaux = [
    { nom: TITRE_CATALOGUE, chemin: CHEMIN_CATALOGUE },
    ...(famille ? [{ nom: libelleFamille(famille), chemin: hrefFiltres(base) }] : []),
    { nom: banque, chemin: hrefFiltres({ ...base, concours: [banque] }) },
    { nom: ep.filiere_libelle, chemin: hrefFiltres({ ...base, concours: [banque], filiere: [ep.filiere_libelle] }) },
  ];
  const pieces = documentsFiche({
    ...ep,
    sujet: dispo.sujet,
    rapport: dispo.rapport,
    corrige_brut: Boolean(publies.brut),
    corrige_guide: Boolean(publies.guide),
    copie_ia: dispo.copie,
  });

  const ldScripts =
    !ref.noindex && doc !== DOC_PROMPT
      ? jsonLd(donneesFilAriane([...niveaux, { nom: `${ep.matiere_libelle} ${ep.annee}`, chemin: ref.canonical }])) +
        jsonLd(donneesRessource(ep, vueAffichee, ref.canonical))
      : "";

  const filAriane = `<nav aria-label="Fil d'Ariane"><ol class="fil-ariane">${niveaux
    .map((n) => `<li><a href="${echHtml(n.chemin)}">${echHtml(n.nom)}</a></li>`)
    .join("")}</ol></nav>`;

  const pastilles =
    pieces.length > 0
      ? `<div><dt>Documents</dt><dd class="fiche__documents">${pieces.map((p) => rendrePastille(p.libelle, p.ton)).join("")}</dd></div>`
      : "";

  const tabsHtml = rendreEpreuveTabs({
    ep,
    corps: corpsDoc,
    actif: ref.actif,
    vue,
    corrige: demandeCorrige,
    mode: premierParam(sp.mode),
    actionsFicheHtml: rendreBoutonPartager(ref.canonical, titreEpreuve(ep)),
    promptHtml: ongletPrompt ? rendrePromptPublic(ep.slug, donneesPrompt, modePrompt(premierParam(sp.mode))) : null,
  });

  const blocAttribution = attribution
    ? `<p class="text-gris text-sm">Aperçu du sujet officiel publié par ${echHtml(attribution.organisme)}, session ${ep.annee}.${dateSource ? ` PDF mis à jour le ${echHtml(dateSource)}.` : ""}${ep.sujet_url ? ` <a class="underline" href="${echHtml(ep.sujet_url)}">Source officielle</a>.` : ""} <a class="underline" href="${echHtml(attribution.urlLicence)}">${echHtml(attribution.libelleLicence)}</a>.</p>`
    : "";

  const blocApercuCorrige =
    ficheApercu?.apercu_corrige && !ficheApercu.apercu_sujet
      ? `<p class="text-gris text-sm">Schéma du corrigé adapté en vignette. <a class="underline" href="${echHtml(DEPOT_CORRIGES_URL)}">Corrigés de concours, sujet-corriges.ai</a> · <a class="underline" href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>`
      : "";

  const blocSimilaires =
    proches.length > 0
      ? `<section class="similaires" aria-labelledby="similaires"><h2 id="similaires" class="similaires__titre">Épreuves similaires</h2>${rendreListeEpreuves({ fiches: proches, carrousel: true, libelle: "Épreuves similaires", sansBanque: true })}</section>`
      : "";

  const corps = `<div class="cadre"><div class="${avecMarge ? "fiche fiche--avec-marge" : "fiche"}">${avecMarge ? `<div id="fiche-marge" class="fiche__marge"></div>` : ""}<div class="min-w-0">${ldScripts}${filAriane}<header class="fiche__entete"><h1 class="titre-page">${echHtml(ep.matiere_libelle)}<span class="sr-only">${echHtml(` — ${concours} ${ep.filiere_libelle} ${ep.annee}`)}</span></h1><dl class="fiche__criteres"><div><dt>Concours</dt><dd>${echHtml(concours)}</dd></div><div><dt>Filière</dt><dd>${echHtml(ep.filiere_libelle)}</dd></div><div><dt>Session</dt><dd>${ep.annee}</dd></div>${pastilles}</dl></header>${tabsHtml}${blocAttribution}${blocApercuCorrige}${blocSimilaires}</div></div></div>`;

  return {
    type: "page",
    status: 200,
    cacheControl: "public, s-maxage=300, stale-while-revalidate=86400",
    avecKatexCss: vue === "lecture" && !ongletPrompt && Boolean(corpsDoc),
    meta,
    corps,
  };
}
