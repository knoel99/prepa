/**
 * Composants de rendu HTML pur (chaînes) pour toutes les vues serveur :
 * cartes, sessions, filtres, fiche d'épreuve, document, prompt, spécimen, graphiques.
 */
import {
  CONSIGNE_SPECIMEN,
  ETIQUETTE_CORRIGE,
  ETIQUETTE_ENONCE,
  ETIQUETTE_JURY,
  MENTION_SPECIMEN,
  PASTILLE_SPECIMEN,
  PRECISION_JURY,
  TITRE_SPECIMEN,
} from "../lib/accueil.ts";
import { ANCRE_MARKDOWN, estMp3, hoteDocument, type LienPdf } from "../lib/affichageFiche.ts";
import { hrefDocument } from "../lib/api.ts";
import { attributionApercuSujet } from "../lib/apercusSujets.ts";
import { libelleBanque } from "../lib/banques.ts";
import { corrigeOuvert, hrefCorrige, libelleCorrige } from "../lib/copiesAffichage.ts";
import { fmtDateCourteUtc, fmtDateLongueUtc, fmtNombreFr } from "../lib/formatFr.ts";
import {
  aDesCorrigesPublies,
  copiesOrigine,
  corrigesPublies,
  exportsCorrige,
  hrefModeCorrige,
  LIBELLES_MODE,
  modeCorrige,
  MODES_CORRIGE,
  USAGE_MODE_CORRIGE,
  type ModeCorrige,
} from "../lib/corriges.ts";
import {
  AFFICHAGES,
  banqueSeule,
  etatBanque,
  etatFamille,
  hrefFiltres,
  nombreFiltres,
  resumeSelection,
  retirerTag,
  selectionRubrique,
  tagsActifs,
  TRIS,
  viderRubrique,
  type EtatFiltres,
  type RubriqueFiltre,
} from "../lib/filtres.ts";
import { hrefContributions, hrefEditerCorrige, hrefProposerCorrige, hrefSignalerErreur } from "../lib/github.ts";
import { imagesBanque, logoBanque, sigleDe } from "../lib/logos.ts";
import { DEPOT_CORRIGES_URL, SITE_URL } from "../lib/marque.ts";
import { ongletDisponible, sourceLatexSujet, type Onglet } from "../lib/onglets.ts";
import {
  CHAPO_PROMPT,
  etapesProduction,
  hrefPrompt,
  libelleModePrompt,
  texteDocuments,
  TITRE_PROMPT,
  USAGE_MODE_PROMPT,
  type PromptPublic as DonneesPrompt,
} from "../lib/promptPublic.ts";
import { lignesCarte, type Facettes, type FicheInstantane, type GroupeSession } from "../lib/recherche.ts";
import { COCHES_CORRIGE, emojiMatiere, etatCorrigeSession, type EtatCorrigeSession } from "../lib/sessions.ts";
import {
  graduations,
  resumeSerie,
  type Affichage,
  type ExtraitMetriques,
  type JourAudience,
  type PointMetrique,
  type TypeEvenementMetrique,
} from "../lib/statistiques.ts";
import type { EpreuveDetail, HistoriqueCorrige } from "../lib/types.ts";
import { iconeChevron, iconeFiltres } from "./icones.ts";
import { echHtml, rendreTexteServeur } from "./markdownServeur.ts";

export type VueDocument = "lecture" | "source";
export type TonPastille = "accent" | "neutre" | "jury" | "ia";

export function rendrePastille(texte: string, ton: TonPastille = "neutre"): string {
  return `<span class="pastille pastille--${ton}">${echHtml(texte)}</span>`;
}

export function rendreLogoBanque(concours: string): string {
  const nom = libelleBanque(concours);
  const logo = logoBanque(concours);
  const images = imagesBanque(concours);
  if (!logo?.fichier) {
    return `<span class="logo-banque logo-banque--sigle" role="img" aria-label="${echHtml(nom)}">${echHtml(sigleDe(concours))}</span>`;
  }
  const titre = images.map((im) => im.nom ?? nom).join(" · ");
  const imgs = images
    .map(
      (im) =>
        `<span class="logo-banque__visuel"><img src="${echHtml(im.fichier!)}" alt="${echHtml(im.nom ?? nom)}" width="${im.largeur}" height="${im.hauteur}" loading="lazy" decoding="async" class="logo-banque__image"></span>`,
    )
    .join("");
  return `<span class="logo-banque logo-banque--fond-${logo.fond}${images.length > 1 ? " logo-banque--ecoles" : ""}" title="${echHtml(titre)}">${imgs}</span>`;
}

export function rendreCarteEpreuve(
  fiche: FicheInstantane,
  opts: { sansBanque?: boolean; compacte?: boolean } = {},
): string {
  const { sansBanque, compacte } = opts;
  const carte = lignesCarte(fiche, { sansBanque });
  const typeApercu = fiche.apercu_sujet ? "sujets" : fiche.apercu_corrige ? "corriges" : null;
  const ficheSujet = !compacte && fiche.sujet && !typeApercu;
  const attribution = fiche.apercu_sujet ? attributionApercuSujet(fiche.concours, fiche.slug) : null;
  const ouvrirCorrige = !compacte && typeApercu === "corriges" && (fiche.corrige_brut || fiche.corrige_guide);
  const doc = ficheSujet ? "?doc=sujet" : ouvrirCorrige ? "?doc=corrige" : "";
  const href = `/epreuves/${fiche.slug}${doc}`;

  const badge = carte.badge
    ? `<span class="carte-epreuve__badge${fiche.corrige_guide ? "" : " carte-epreuve__badge--neutre"}">${echHtml(carte.badge)}</span>`
    : "";
  const filiere = carte.filiere ? `${echHtml(carte.filiere)} · ` : "";
  const ouvrirSujet = ficheSujet ? `<span class="carte-epreuve__ouvrir-sujet">Consulter le sujet</span>` : "";
  const note = carte.note ? `<p class="carte-epreuve__details">${echHtml(carte.note)}</p>` : "";
  const apercu =
    typeApercu && !compacte
      ? `<figure class="carte-epreuve__apercu"><img src="/api/catalog/documents/apercus/${typeApercu}/${encodeURIComponent(fiche.slug)}.webp" width="640" height="360" alt="" loading="lazy" decoding="async"><figcaption>${echHtml(
          typeApercu === "sujets"
            ? `Aperçu du sujet officiel${attribution ? ` · ${attribution.organisme}` : ""}`
            : "Schéma du corrigé IA · Corrigés de concours, sujet-corriges.ai",
        )}</figcaption></figure>`
      : "";
  const banque = carte.banque
    ? `<p class="carte-epreuve__banque">${rendreLogoBanque(fiche.concours)}<span class="carte-epreuve__banque-nom">${echHtml(carte.banque)}</span></p>`
    : "";

  return `<a class="carte-epreuve" href="${echHtml(href)}" data-slug="${echHtml(fiche.slug)}">${badge}<div class="carte-epreuve__identite${ficheSujet ? " carte-epreuve__fiche-sujet" : ""}"><h3 class="carte-epreuve__titre">${echHtml(carte.titre)}</h3><p class="carte-epreuve__meta">${filiere}<strong>${echHtml(String(carte.session))}</strong></p>${ouvrirSujet}</div>${note}${apercu}${banque}</a>`;
}

export function rendreListeEpreuves(opts: {
  fiches: readonly FicheInstantane[];
  carrousel?: boolean;
  libelle: string;
  sansBanque?: boolean;
  compacte?: boolean;
}): string {
  const classe = opts.carrousel ? " cartes-epreuves--carrousel" : opts.compacte ? " cartes-epreuves--liste" : "";
  const items = opts.fiches
    .map((f) => `<li>${rendreCarteEpreuve(f, { sansBanque: opts.sansBanque, compacte: opts.compacte })}</li>`)
    .join("");
  return `<ul class="cartes-epreuves${classe}" aria-label="${echHtml(opts.libelle)}" role="list">${items}</ul>`;
}

function rendreCocheCorrige(etat: EtatCorrigeSession): string {
  const { libelle, symbole } = COCHES_CORRIGE[etat];
  return `<span class="coche-corrige${etat === "relu" ? " coche-corrige--double" : ""}" aria-hidden="true" title="${echHtml(libelle)}">${symbole}</span>`;
}

export function rendreListeSessions(groupes: readonly GroupeSession[], sansBanque = false): string {
  const legende = (["disponible", "relu"] as const)
    .map((etat) => `<li>${rendreCocheCorrige(etat)} ${echHtml(COCHES_CORRIGE[etat].libelle)}</li>`)
    .join("");

  const tuiles = groupes
    .map((g) => {
      const id = `session-${g.cle.replace(/[^a-z0-9]+/g, "-")}`;
      const logo = sansBanque ? "" : rendreLogoBanque(g.code);
      const filiere = g.filiere ? ` · ${echHtml(g.filiere)}` : "";
      const synthese = g.synthese ? `<p class="tuile-session__synthese">${echHtml(g.synthese)}</p>` : "";
      const puces = g.fiches
        .map((f) => {
          const etat = etatCorrigeSession(f);
          const aria = etat ? ` aria-label="${echHtml(`${f.matiere_libelle}, ${COCHES_CORRIGE[etat].libelle}`)}"` : "";
          const coche = etat ? rendreCocheCorrige(etat) : "";
          const copie = !etat && f.copie_ia ? `<span class="puce-epreuve__copie">Copie IA</span>` : "";
          return `<li><a href="${echHtml(`/epreuves/${f.slug}`)}" data-slug="${echHtml(f.slug)}" class="puce-epreuve"${aria}><span class="puce-epreuve__icone" aria-hidden="true">${echHtml(emojiMatiere(f))}</span><span class="puce-epreuve__nom">${echHtml(f.matiere_libelle)}</span>${coche}${copie}</a></li>`;
        })
        .join("");
      return `<li><section class="tuile-session" aria-labelledby="${echHtml(id)}"><header class="tuile-session__entete">${logo}<h3 id="${echHtml(id)}" class="tuile-session__titre">${echHtml(g.concours)}${filiere} · <strong>${echHtml(String(g.session))}</strong></h3></header>${synthese}<ul class="tuile-session__epreuves" role="list">${puces}</ul></section></li>`;
    })
    .join("");

  return `<ul class="legende-sessions" aria-label="Signification des coches" role="list">${legende}</ul><ul class="tuiles-sessions" aria-label="Sessions" role="list">${tuiles}</ul>`;
}

const PUCES_CATALOGUE: readonly { rubrique: RubriqueFiltre; libelle: string }[] = [
  { rubrique: "famille", libelle: "Catégorie" },
  { rubrique: "concours", libelle: "Concours" },
  { rubrique: "filiere", libelle: "Filière" },
  { rubrique: "discipline", libelle: "Matière" },
  { rubrique: "annee", libelle: "Session" },
  { rubrique: "documents", libelle: "Documents" },
];

export function rendreFiltresCatalogue(etat: EtatFiltres, facettes: Facettes, nombre: number): string {
  const actifs = nombreFiltres(etat);
  const banque = banqueSeule(etat);
  const retirables = tagsActifs(etat, facettes)
    .filter((tag) => tag.cle === "matiere" || tag.cle === "q")
    .map((tag) => ({ libelle: tag.libelle, href: hrefFiltres(retirerTag(etat, tag)) }));
  const tri = TRIS.find((t) => t.id === (etat.tri ?? "recentes")) ?? TRIS[0]!;

  const boutonsRubriques = PUCES_CATALOGUE.map(({ rubrique, libelle }) => {
    const valeur = resumeSelection(selectionRubrique(etat, rubrique, facettes));
    if (!valeur) {
      return `<button type="button" class="puce" aria-haspopup="dialog" data-ouvrir-filtres="${rubrique}"><span class="puce__texte">${echHtml(libelle)}</span>${iconeChevron("puce__chevron")}</button>`;
    }
    return `<span class="puce-choix" data-rubrique="${rubrique}"><button type="button" class="puce puce--pleine puce-choix__valeur" aria-haspopup="dialog" aria-label="${echHtml(`${libelle} : ${valeur}, modifier`)}" title="${echHtml(libelle)}" data-ouvrir-filtres="${rubrique}"><span class="puce__texte">${echHtml(valeur)}</span></button><a href="${echHtml(hrefFiltres(viderRubrique(etat, rubrique)))}" class="puce puce--pleine puce-choix__retirer" aria-label="${echHtml(`Retirer le filtre ${libelle}`)}"><span aria-hidden="true">×</span></a></span>`;
  }).join("");

  const ariaFiltres = actifs ? `Filtres, ${actifs} actif${actifs > 1 ? "s" : ""}` : "Filtres";
  const pastilleCompte = actifs > 0 ? `<span class="puce__compte" aria-hidden="true">${actifs}</span>` : "";

  const tagsHtml = retirables
    .map(
      ({ libelle, href }) =>
        `<a href="${echHtml(href)}" class="puce puce--pleine" aria-label="${echHtml(`Retirer le filtre ${libelle}`)}"><span class="puce__texte">${echHtml(libelle)}</span><span aria-hidden="true">×</span></a>`,
    )
    .join("");

  const optionsTri = TRIS.map((choix) => {
    const href = hrefFiltres({ ...etat, tri: choix.id === "recentes" ? undefined : choix.id });
    const curr = choix.id === tri.id ? ` aria-current="true"` : "";
    return `<li><a href="${echHtml(href)}"${curr}>${echHtml(choix.libelle)}</a></li>`;
  }).join("");

  const optionsAffichage = AFFICHAGES.map(({ valeur, libelle }) => {
    const href = hrefFiltres({ ...etat, affichage: valeur });
    const curr = etat.affichage === valeur ? ` aria-current="page"` : "";
    return `<a href="${echHtml(href)}" class="selecteur__option"${curr}>${echHtml(libelle)}</a>`;
  }).join("");

  const noscriptFamilles = facettes.famille
    .map((f) => {
      const href = hrefFiltres(etatFamille(etat, f.valeur as EtatFiltres["famille"]));
      const curr = etat.famille === f.valeur ? ` aria-current="page"` : "";
      return `<a href="${echHtml(href)}" class="selecteur__option"${curr}>${echHtml(f.libelle)}</a>`;
    })
    .join("");

  const noscriptBanques =
    facettes.concours.length > 0
      ? `<details class="barre__banques"${etat.famille || etat.concours.length ? " open" : ""}><summary>Banques de concours</summary><nav aria-label="Banque de concours"><ul class="badges-banques" role="list">${facettes.concours
          .map(({ valeur }) => {
            const href = hrefFiltres(etatBanque(etat, valeur));
            const curr = banque === valeur ? ` aria-current="page"` : "";
            return `<li><a href="${echHtml(href)}" class="badge-banque"${curr} data-concours="${echHtml(valeur)}"><span class="badge-banque__nom">${echHtml(valeur)}</span></a></li>`;
          })
          .join("")}</ul></nav></details>`
      : "";

  const donneesClient = JSON.stringify({ etat, facettes, nombre }).replace(/</g, "\\u003c");

  return `<div class="barre" data-filtres-catalogue>
<div class="puces puces--rubriques" role="group" aria-label="Filtres rapides">${boutonsRubriques}<button type="button" class="puce puce--ronde" aria-haspopup="dialog" aria-label="${echHtml(ariaFiltres)}" data-ouvrir-filtres="">${iconeFiltres()}${pastilleCompte}</button></div>
<div class="puces" role="group" aria-label="Autres filtres, tri et affichage">${tagsHtml}<details class="tri-catalogue"><summary class="puce puce--pleine"><span class="puce__texte">Tri : ${echHtml(tri.libelle)}</span>${iconeChevron("puce__chevron")}</summary><ul class="tri-catalogue__choix" role="list" aria-label="Trier par">${optionsTri}</ul></details><nav class="selecteur affichage-catalogue" aria-label="Affichage des résultats">${optionsAffichage}</nav></div>
<noscript><style>.puces--rubriques button{display:none}</style><nav class="selecteur barre__familles" aria-label="Famille de concours"><a href="${echHtml(hrefFiltres(etatFamille(etat, undefined)))}" class="selecteur__option"${etat.famille ? "" : ` aria-current="page"`}>Tous les concours</a>${noscriptFamilles}</nav>${noscriptBanques}</noscript>
<script type="application/json" data-etat-catalogue>${donneesClient}</script>
</div>`;
}

// ------------------------------------------------------------ Fiche d'épreuve

const formatDateLongue = { format: fmtDateLongueUtc };

export function rendreBasculeMode(opts: {
  libelle: string;
  mode: ModeCorrige;
  hrefDe: (mode: ModeCorrige) => string;
  usage: string;
  presents?: Record<ModeCorrige, unknown>;
}): string {
  const options = MODES_CORRIGE.map((m) => {
    if (!opts.presents || opts.presents[m]) {
      const curr = m === opts.mode ? ` aria-current="page"` : "";
      return `<a href="${echHtml(opts.hrefDe(m))}"${curr} class="selecteur__option">${LIBELLES_MODE[m]}</a>`;
    }
    return `<span aria-disabled="true" class="selecteur__option selecteur__option--absent" title="Pas encore publié pour cette épreuve">${LIBELLES_MODE[m]}</span>`;
  }).join("");
  return `<div class="bascule-corrige"><div class="selecteur" role="group" aria-label="${echHtml(opts.libelle)}">${options}</div><p class="bascule-corrige__usage">${echHtml(opts.usage)}</p></div>`;
}

export function rendreBoutonPartager(chemin: string, titre: string): string {
  return `<button type="button" class="bouton" data-partager-chemin="${echHtml(chemin)}" data-partager-titre="${echHtml(titre)}" aria-live="polite">Partager</button>`;
}

export function rendreCopierBouton(opts: {
  texte?: string;
  urlSource?: string;
  selecteurSource?: string;
  label?: string;
  cible?: string;
}): string {
  const label = opts.label ?? "Copier";
  const cible = opts.cible ?? "la source Markdown";
  const attrs: string[] = [`type="button"`, `class="bouton"`, `aria-live="polite"`, `data-copier-label="${echHtml(label)}"`, `data-copier-cible="${echHtml(cible)}"`];
  if (opts.texte !== undefined) attrs.push(`data-copier-texte="${echHtml(opts.texte)}"`);
  if (opts.urlSource) attrs.push(`data-copier-url="${echHtml(opts.urlSource)}"`);
  if (opts.selecteurSource) attrs.push(`data-copier-selecteur="${echHtml(opts.selecteurSource)}"`);
  return `<button ${attrs.join(" ")}>${echHtml(label)}<span class="sr-only"> ${echHtml(cible)}</span></button>`;
}

function rendreEnteteCorrige(historique: HistoriqueCorrige | null | undefined): string {
  const date = historique?.signature ? historique.date_signature : historique?.date;
  let ligne = "";
  if (historique) {
    const morceaux: string[] = [];
    if (historique.couverture === "partiel") morceaux.push(`<strong>Corrigé partiel</strong> · `);
    if (historique.signature) morceaux.push(`<strong>${echHtml(historique.signature)}</strong>`);
    else if (historique.modele) morceaux.push(`Révisé par <strong>${echHtml(historique.modele)}</strong>`);
    if (date) {
      const sep = historique.signature ? " · " : historique.modele ? " le " : "Révisé le ";
      morceaux.push(`${sep}<time datetime="${echHtml(date)}">${echHtml(formatDateLongue.format(new Date(date)))}</time>`);
    }
    if (historique.signature || historique.modele || date) morceaux.push(" · ");
    morceaux.push(`<a class="lien" href="${echHtml(`${DEPOT_CORRIGES_URL}/commits/master/${historique.dossier}`)}">Historique sur GitHub</a>`);
    ligne = `<p class="m-0 basis-full text-xs leading-relaxed wrap-anywhere text-gris">${morceaux.join("")}</p>`;
  }

  let interventions = "";
  if (historique?.interventions?.length) {
    const items = historique.interventions
      .map((it) => {
        const sess = it.session ? `session ${echHtml(it.session)}` : "session non renseignée";
        const dt = it.date
          ? `<time datetime="${echHtml(it.date)}">${echHtml(formatDateLongue.format(new Date(it.date)))}</time>`
          : "date non renseignée";
        return `<li>${echHtml(it.signature)} · ${sess} · ${dt}</li>`;
      })
      .join("");
    interventions = `<details class="basis-full text-xs leading-relaxed wrap-anywhere text-gris"><summary class="cursor-pointer">Signatures par intervention</summary><ol class="my-2 list-decimal space-y-1 pl-5">${items}</ol><a class="lien" href="${echHtml(`${DEPOT_CORRIGES_URL}/blob/master/${historique.dossier}/meta.json`)}">Journal des interventions sur GitHub</a></details>`;
  }

  return `<div class="entete-corrige">${ligne}${interventions}</div>`;
}

function rendreLiensFichiers(pdf: LienPdf | null, latex: LienPdf | null): string {
  if (!pdf && !latex) return "";
  const p = pdf ? `<a href="${echHtml(pdf.href)}" class="bouton" target="_blank" rel="noopener noreferrer" aria-label="${echHtml(pdf.label)}">PDF</a>` : "";
  const l = latex ? `<a href="${echHtml(latex.href)}" class="bouton" target="_blank" rel="noopener noreferrer" aria-label="${echHtml(latex.label)}">Source LaTeX</a>` : "";
  return `<div class="barre-document__actions" role="group" aria-label="Fichiers">${p}${l}</div>`;
}

function rendreDocumentOuPdf(opts: {
  corps: string | null;
  pdf: LienPdf | null;
  latex?: LienPdf | null;
  baseHref: string;
  vue: VueDocument;
  sommaire?: boolean;
  entete?: { historique?: HistoriqueCorrige | null } | null;
  guide?: boolean;
}): string {
  const { corps, pdf, latex = null, baseHref, vue, sommaire = false, entete = null, guide = false } = opts;
  if (!corps) {
    if (!pdf && !latex && !entete) return "";
    return `<div${entete ? ` class="document-corrige"` : ""}>${entete ? rendreEnteteCorrige(entete.historique) : ""}${rendreLiensFichiers(pdf, latex)}</div>`;
  }

  const hrefSource = `${baseHref}&vue=source`;
  const lienVue = (v: VueDocument, label: string) =>
    `<a href="${echHtml(v === "source" ? hrefSource : baseHref)}"${vue === v ? ` aria-current="page"` : ""} class="selecteur__option">${label}</a>`;

  // Zéro duplication du Markdown brut en vue lecture : le bouton Copier lit la vue source à la demande.
  const copier =
    vue === "source"
      ? rendreCopierBouton({ selecteurSource: "#source-markdown-brut" })
      : rendreCopierBouton({ urlSource: hrefSource });

  const outils = `<div class="selecteur" role="group" aria-label="Vue du document">${lienVue("lecture", "Lecture")}${lienVue("source", "Markdown")}</div>${rendreLiensFichiers(pdf, latex)}${copier}`;
  const menuOutils = `<details class="menu-outils"><summary class="menu-outils__bouton">Formats <span aria-hidden="true">▾</span></summary><div class="menu-outils__panneau">${outils}</div></details>`;

  let feuille: string;
  if (vue === "lecture") {
    const htmlRendu = rendreTexteServeur(corps, { guide });
    feuille = `<div data-copie-viewer data-sommaire="${sommaire ? "1" : "0"}" data-guide="${guide ? "1" : "0"}"><article id="article-copie" class="copie-prose text-[1rem] text-encre">${htmlRendu}</article></div>`;
  } else {
    feuille = `<pre id="source-markdown-brut" dir="auto" class="text-[0.9rem] leading-relaxed whitespace-pre-wrap wrap-anywhere [unicode-bidi:plaintext]">${echHtml(corps)}</pre>`;
  }

  return `<div id="${ANCRE_MARKDOWN}"${entete ? ` class="document-corrige"` : ""}>${entete ? rendreEnteteCorrige(entete.historique) : ""}<div class="barre-document">${menuOutils}</div><div class="feuille">${feuille}</div></div>`;
}

export function rendrePromptPublic(slug: string, donnees: DonneesPrompt | null, mode: ModeCorrige): string {
  if (!donnees) {
    return `<p class="texte-aide mt-2">Le prompt de cette épreuve est momentanément indisponible.</p>`;
  }
  const { etapes, notes } = etapesProduction(donnees.production);
  const prompt = donnees.prompts[mode];
  const docs = donnees.documents
    .map((doc) => {
      const lien = doc.url
        ? `<a href="${echHtml(doc.url)}" target="_blank" rel="noopener noreferrer" class="lien">${echHtml(doc.libelle)}</a>`
        : `<span>${echHtml(doc.libelle)}</span>`;
      const note = doc.note ? `<span class="prompt-public__note"> — ${echHtml(doc.note)}</span>` : "";
      return `<li>${lien}${note}</li>`;
    })
    .join("");
  const etapesHtml = etapes.length
    ? `<ol class="prompt-public__liste">${etapes.map((e) => `<li>${echHtml(e)}</li>`).join("")}</ol>`
    : "";
  const notesHtml = notes.map((n) => `<p class="prompt-public__note-bloc">${echHtml(n)}</p>`).join("");
  const conseilsHtml = donnees.conseils.map((c) => `<li>${echHtml(c)}</li>`).join("");

  return `<div class="prompt-public">
<section aria-labelledby="prompt-titre"><h2 id="prompt-titre" class="titre-section">${echHtml(TITRE_PROMPT)}</h2><p class="prompt-public__chapo">${echHtml(CHAPO_PROMPT)}</p></section>
<section aria-labelledby="prompt-documents" class="surface prompt-public__bloc"><div class="prompt-public__entete"><h3 id="prompt-documents" class="prompt-public__titre">1. Documents à joindre</h3>${rendreCopierBouton({ texte: texteDocuments(donnees.documents, SITE_URL), label: "Copier la liste", cible: "des documents à joindre" })}</div><ul class="prompt-public__documents">${docs}</ul></section>
<section aria-labelledby="prompt-texte" class="surface prompt-public__bloc"><div class="prompt-public__entete"><h3 id="prompt-texte" class="prompt-public__titre">2. ${echHtml(libelleModePrompt(mode))}</h3>${rendreCopierBouton({ texte: prompt, label: "Copier le prompt", cible: LIBELLES_MODE[mode].toLowerCase() })}</div>${rendreBasculeMode({ libelle: "Type de corrigé visé", mode, hrefDe: (m) => hrefPrompt(slug, m), usage: USAGE_MODE_PROMPT[mode] })}<pre class="prompt-public__prompt" tabindex="0" aria-label="${echHtml(libelleModePrompt(mode))}">${echHtml(prompt)}</pre></section>
<section aria-labelledby="prompt-production" class="surface prompt-public__bloc"><h3 id="prompt-production" class="prompt-public__titre">Comment nous l'avons produit</h3>${etapesHtml}${notesHtml}<h3 class="prompt-public__titre prompt-public__titre--suite">Conseils</h3><ul class="prompt-public__liste">${conseilsHtml}</ul></section>
</div>`;
}

function lienDocument(href: string, label: string): string {
  return `<p class="mt-4 mb-0 text-[13px]"><a href="${echHtml(href)}" target="_blank" rel="noopener noreferrer" class="lien">${echHtml(label)}</a></p>`;
}

const pdfDe = (cle: string | null, label = "Ouvrir le PDF"): LienPdf | null => (cle ? { href: hrefDocument(cle), label } : null);

export function rendreEpreuveTabs(opts: {
  ep: EpreuveDetail;
  corps: string | null;
  actif: Onglet | null;
  vue: VueDocument;
  corrige?: string;
  mode?: string;
  actionsFicheHtml: string;
  promptHtml: string | null;
}): string {
  const { ep, corps, actif, vue, corrige, mode, actionsFicheHtml, promptHtml } = opts;
  const { slug } = ep;
  const dispo = ongletDisponible(ep);
  const sujetAudio = Boolean(ep.sujet_url && estMp3(ep.sujet_url));
  const publies = aDesCorrigesPublies(ep.copies);
  const voirCopie = dispo.copie || dispo.corrige;
  const href = (id: Onglet) => `/epreuves/${slug}?doc=${id}`;
  const onglets = [
    { id: "sujet" as const, libelle: "Sujet", present: dispo.sujet },
    { id: "rapport" as const, libelle: "Rapport", present: dispo.rapport },
    publies
      ? { id: "corrige" as const, libelle: "Corrigé IA", present: dispo.corrige }
      : { id: "copie" as const, libelle: "Corrigé IA", present: voirCopie },
  ].filter((o) => o.present);

  const sectionCorrige = promptHtml === null && publies && actif === "corrige";
  const sectionCopie = promptHtml === null && (actif === "copie" || (!publies && actif === "corrige"));
  const ongletChoisi = (id: Onglet) => promptHtml === null && (id === "copie" ? sectionCopie : actif === id);

  const corriges = corrigesPublies(ep.copies);
  const modeAffiche = sectionCorrige ? modeCorrige(mode, corriges) : null;
  const affiche = modeAffiche ? corriges[modeAffiche] : null;
  const hrefEdition =
    modeAffiche && affiche?.nature === `corrige_${modeAffiche}` && ep.historique_corrige?.dossier
      ? hrefEditerCorrige(ep.historique_corrige.dossier, modeAffiche)
      : null;

  const pdfCorrige = modeAffiche ? exportsCorrige(slug, modeAffiche, ep).pdf : null;
  let pdf: LienPdf | null = null;
  if (promptHtml === null && actif === "sujet" && ep.has_sujet_pdf) pdf = pdfDe(ep.cle_sujet_pdf, "PDF du sujet");
  if (promptHtml === null && actif === "rapport" && ep.has_rapport_pdf) pdf = pdfDe(ep.cle_rapport_pdf, "PDF du rapport");
  if (pdfCorrige) pdf = { href: pdfCorrige.href, label: "PDF du corrigé" };

  const actions: string[] = [];
  if (pdf) actions.push(`<a href="${echHtml(pdf.href)}" target="_blank" rel="noopener noreferrer" class="bouton">${echHtml(pdf.label)}</a>`);
  actions.push(actionsFicheHtml);
  if (voirCopie) actions.push(`<a href="${echHtml(hrefSignalerErreur(slug, modeAffiche))}" class="bouton">Signaler une erreur</a>`);
  if (hrefEdition) actions.push(`<a href="${echHtml(hrefEdition)}" class="bouton">Proposer une correction</a>`);
  if (!publies) actions.push(`<a href="${echHtml(hrefProposerCorrige(slug))}" class="bouton">Proposer un corrigé</a>`);
  actions.push(`<a href="${echHtml(hrefContributions(slug))}" class="lien fiche-actions__lien">Contributions sur GitHub</a>`);

  const navOnglets = onglets
    .map(
      ({ id, libelle }) =>
        `<a href="${echHtml(href(id))}"${ongletChoisi(id) ? ` aria-current="page"` : ""} class="selecteur__option">${echHtml(libelle)}</a>`,
    )
    .join("");
  const lienPrompt = dispo.sujet
    ? `<a href="${echHtml(hrefPrompt(slug))}"${promptHtml !== null ? ` aria-current="page"` : ""} class="selecteur__option">Prompt</a>`
    : "";

  let corpsSection: string;
  if (promptHtml !== null) {
    corpsSection = `<div class="pt-4" data-doc="prompt">${promptHtml}</div>`;
  } else if (!actif || onglets.length === 0) {
    corpsSection = `<p class="texte-aide mt-6">Aucun document pour cette épreuve.</p>`;
  } else {
    const morceaux: string[] = [];
    if (sectionCorrige && modeAffiche) {
      const exports = exportsCorrige(ep.slug, modeAffiche, ep);
      morceaux.push(
        rendreBasculeMode({
          libelle: "Type de corrigé",
          mode: modeAffiche,
          hrefDe: (m) => hrefModeCorrige(ep.slug, m),
          usage: USAGE_MODE_CORRIGE[modeAffiche],
          presents: corriges,
        }),
      );
      morceaux.push(
        rendreDocumentOuPdf({
          corps,
          pdf: exports.pdf,
          latex: exports.latex,
          baseHref: hrefModeCorrige(ep.slug, modeAffiche),
          vue,
          sommaire: true,
          guide: modeAffiche === "guide",
          entete: { historique: ep.historique_corrige },
        }),
      );
    }
    if (actif === "sujet") {
      morceaux.push(
        rendreDocumentOuPdf({
          corps,
          pdf: ep.has_sujet_pdf ? pdfDe(ep.cle_sujet_pdf, "Ouvrir le PDF du sujet") : null,
          latex: sourceLatexSujet(ep),
          baseHref: href("sujet"),
          vue,
        }),
      );
      if (sujetAudio && ep.sujet_provenance) morceaux.push(`<p>${echHtml(ep.sujet_provenance)}</p>`);
      if (ep.sujet_url) {
        morceaux.push(
          lienDocument(
            ep.sujet_url,
            sujetAudio ? "Écouter le sujet audio (MP3)" : ep.sujet_provenance ?? `Ouvrir le sujet (${hoteDocument(ep.sujet_url)})`,
          ),
        );
      }
    }
    if (actif === "rapport") {
      morceaux.push(
        rendreDocumentOuPdf({
          corps,
          pdf: ep.has_rapport_pdf ? pdfDe(ep.cle_rapport_pdf, "Ouvrir le PDF du rapport") : null,
          baseHref: href("rapport"),
          vue,
        }),
      );
      if (ep.rapport_url) {
        morceaux.push(lienDocument(ep.rapport_url, `Ouvrir le rapport du jury (${hoteDocument(ep.rapport_url)})`));
      }
    }
    if (ep.documents_complementaires) {
      for (const piece of ep.documents_complementaires) {
        if (piece.onglet === actif) morceaux.push(lienDocument(piece.url, piece.libelle));
      }
    }
    if (sectionCopie) {
      const variantes = ep.copies_commentees;
      const ouverte = corrigeOuvert(variantes, corrige);
      const choisie = variantes.find((item) => item.variante === ouverte);
      if (!choisie) {
        morceaux.push(`<p class="texte-aide mt-6">Aucun document pour cette épreuve.</p>`);
      } else {
        const copies = copiesOrigine(ep.copies);
        const masques = copies.flatMap((c) => [c.provider, c.model]);
        if (variantes.length >= 2) {
          const items = variantes
            .map((item, idx) => {
              const lib = libelleCorrige(item.variante, idx, variantes.length, masques);
              const badgePdf = item.cle_pdf ? `<span class="choix-corriges__pdf">PDF</span>` : "";
              return `<li><a href="${echHtml(hrefCorrige(ep.slug, item.variante))}"${item.variante === ouverte ? ` aria-current="page"` : ""} class="choix-corriges__lien">${echHtml(lib)}${badgePdf}</a></li>`;
            })
            .join("");
          morceaux.push(`<nav class="choix-corriges" aria-label="Choisir un corrigé"><span class="choix-corriges__titre">${variantes.length} corrigés</span><ul class="choix-corriges__liste">${items}</ul></nav>`);
        }
        morceaux.push(
          rendreDocumentOuPdf({
            corps,
            pdf: pdfDe(choisie.cle_pdf),
            baseHref: hrefCorrige(ep.slug, choisie.variante),
            vue,
            sommaire: true,
            entete: {},
          }),
        );
      }
    }
    corpsSection = `<div class="pt-4" data-doc="${sectionCopie ? "copie" : actif}">${morceaux.join("")}</div>`;
  }

  return `<div class="mt-5"><div class="fiche-actions" role="group" aria-label="Actions sur l'épreuve">${actions.join("")}</div><div class="fiche-commandes"><nav class="selecteur" aria-label="Documents de l'épreuve">${navOnglets}${lienPrompt}</nav></div>${corpsSection}</div>`;
}

// ------------------------------------------------------------ Spécimen (/methode)

export type SpecimenPrecalcule = {
  question: string;
  notations: string;
  enonce: string;
  corrige: string;
  jury: string;
};

export function rendreSpecimenCorrige(
  specimen: SpecimenPrecalcule,
  lien: { href: string; libelle: string },
): string {
  return `<section class="specimen" aria-labelledby="specimen-titre">
<div class="specimen__entete"><h2 id="specimen-titre" class="specimen__titre">${echHtml(TITRE_SPECIMEN)}</h2><span class="pastille pastille--neutre">${echHtml(PASTILLE_SPECIMEN)}</span></div>
<p class="specimen__consigne">${echHtml(CONSIGNE_SPECIMEN)}</p>
<article class="specimen__feuille" aria-labelledby="specimen-question">
<div class="specimen__bandeau"><h3 id="specimen-question" class="specimen__question">${echHtml(specimen.question)}</h3></div>
<div class="specimen__corps">
<div class="specimen__piece"><p class="specimen__etiquette">${echHtml(ETIQUETTE_ENONCE)}</p><div class="copie-prose specimen__notations">${specimen.notations}</div><div class="copie-prose">${specimen.enonce}</div></div>
<div class="specimen__piece"><p class="specimen__etiquette">${echHtml(ETIQUETTE_CORRIGE)}</p><div class="copie-prose">${specimen.corrige}</div></div>
<details class="specimen__jury"><summary><span>${echHtml(ETIQUETTE_JURY)}<span class="specimen__jury-precision"> · ${echHtml(PRECISION_JURY)}</span></span></summary><div class="copie-prose specimen__jury-corps">${specimen.jury}</div></details>
</div>
</article>
<p class="specimen__mention">${echHtml(MENTION_SPECIMEN)}</p>
<p class="specimen__suite"><a href="${echHtml(lien.href)}" class="lien specimen__lien">${echHtml(lien.libelle)}</a></p>
</section>`;
}

// ------------------------------------------------------------ Graphiques SVG (/statistiques)

const fmtNombre = { format: (v: number) => fmtNombreFr(v) };
const fmtDateCourte = { format: fmtDateCourteUtc };
const fmtDate = (jour: string) => fmtDateCourte.format(new Date(`${jour}T00:00:00Z`));

export type PointJour = { jour: string };
export type Serie<P extends PointJour = JourAudience> = {
  libelle: string;
  couleur: string;
  valeur: (j: P) => number | null;
};

export const COULEURS_VIZ = ["var(--serie-1)", "var(--serie-2)", "var(--serie-3)", "var(--serie-4)"];
const VIZ_L = 1000;
const VIZ_H = 200;

function rendreLegende(series: { libelle: string; couleur: string }[]): string {
  return `<ul role="list" class="flex flex-wrap gap-x-4 gap-y-1 text-xs text-gris">${series
    .map(
      (s) =>
        `<li class="flex items-center gap-1.5"><span aria-hidden="true" class="inline-block size-2.5 rounded-sm" style="background:${s.couleur}"></span>${echHtml(s.libelle)}</li>`,
    )
    .join("")}</ul>`;
}

type Etiquette = { gauche: number; bas: number; valeur: number };

function rendreRepere(opts: {
  titre: string;
  jours: PointJour[];
  haut: number;
  ticks: number[];
  plafond?: number | null;
  legende?: { libelle: string; couleur: string }[];
  etiquettes: Etiquette[];
  svgInterne: string;
}): string {
  const { titre, jours, haut, ticks, plafond, legende, etiquettes, svgInterne } = opts;
  const milieu = jours[Math.floor((jours.length - 1) / 2)];
  const yPlafond = plafond != null && haut > 0 ? VIZ_H - (plafond / haut) * VIZ_H : null;
  const hautTicks = ticks[4]!;
  const legendeHtml = legende && (legende.length > 1 || plafond != null) ? rendreLegende(legende) : "";
  const axeGauche = ticks
    .map(
      (t) =>
        `<span class="absolute right-0 -translate-y-1/2" style="top:${100 - (t / hautTicks) * 100}%">${echHtml(fmtNombre.format(t))}</span>`,
    )
    .join("");
  const lignesGrille = ticks
    .map((t) => {
      const y = VIZ_H - (t / hautTicks) * VIZ_H;
      return `<line x1="0" x2="${VIZ_L}" y1="${y}" y2="${y}" stroke="var(--color-filet)" vector-effect="non-scaling-stroke"/>`;
    })
    .join("");
  const lignePlafond =
    yPlafond != null
      ? `<line x1="0" x2="${VIZ_L}" y1="${yPlafond}" y2="${yPlafond}" stroke="var(--color-encre)" stroke-dasharray="6 4" vector-effect="non-scaling-stroke"><title>${echHtml(`Limite du forfait : ${fmtNombre.format(plafond!)}`)}</title></line>`
      : "";
  const valeursHtml = etiquettes
    .map(
      (e) =>
        `<span class="viz__valeur" style="left:${e.gauche}%;bottom:${e.bas}%">${echHtml(fmtNombre.format(e.valeur))}</span>`,
    )
    .join("");

  return `<section class="viz mt-8"><div class="flex flex-wrap items-baseline justify-between gap-2"><h2 class="titre-section">${echHtml(titre)}</h2>${legendeHtml}</div><div class="mt-3 flex gap-2"><div class="relative w-12 shrink-0 text-right text-xs text-gris tabular-nums" aria-hidden="true">${axeGauche}</div><label class="viz__trace relative min-w-0 flex-1 cursor-pointer" title="Cliquer pour afficher ou masquer les valeurs"><input type="checkbox" class="viz__bascule sr-only" aria-label="${echHtml(`${titre} : afficher les valeurs`)}"><svg viewBox="0 0 ${VIZ_L} ${VIZ_H}" preserveAspectRatio="none" class="block h-48 w-full overflow-visible" role="img" aria-label="${echHtml(`${titre}, du ${fmtDate(jours[0]!.jour)} au ${fmtDate(jours.at(-1)!.jour)}`)}">${lignesGrille}${lignePlafond}${svgInterne}</svg><span class="viz__valeurs" aria-hidden="true">${valeursHtml}</span></label></div><div class="ml-14 mt-1 flex justify-between text-xs text-gris" aria-hidden="true"><span>${echHtml(fmtDate(jours[0]!.jour))}</span>${milieu ? `<span>${echHtml(fmtDate(milieu.jour))}</span>` : ""}<span>${echHtml(fmtDate(jours.at(-1)!.jour))}</span></div></section>`;
}

export function rendreEvolution<P extends PointJour>(opts: {
  titre: string;
  jours: P[];
  series: Serie<P>[];
  unite?: string;
  affichage: Affichage;
  plafond?: number | null;
  fractionnaire?: boolean;
}): string {
  const { titre, jours, series, unite, affichage, plafond, fractionnaire } = opts;
  if (jours.length === 0) return "";
  const mesure = Math.max(0, plafond ?? 0, ...jours.flatMap((j) => series.map((s) => s.valeur(j) ?? 0)));
  const ticks = graduations(mesure, fractionnaire);
  const haut = ticks[4]!;
  const barres = affichage === "barres";
  const pas = barres ? VIZ_L / jours.length : jours.length > 1 ? VIZ_L / (jours.length - 1) : 0;
  const x = (i: number) => (barres ? (i + 0.5) * pas : jours.length > 1 ? i * pas : VIZ_L / 2);
  const y = (v: number) => VIZ_H - (v / haut) * VIZ_H;
  const largeur = (pas * 0.7) / series.length;
  const etiquettes: Etiquette[] = [];
  for (let i = 0; i < jours.length; i += 1) {
    const j = jours[i]!;
    for (let k = 0; k < series.length; k += 1) {
      const v = series[k]!.valeur(j);
      if (v == null) continue;
      const centre = barres ? x(i) - pas * 0.35 + (k + 0.5) * largeur : x(i);
      etiquettes.push({ gauche: (centre / VIZ_L) * 100, bas: (v / haut) * 100, valeur: v });
    }
  }

  let formes = "";
  if (barres) {
    for (let i = 0; i < jours.length; i += 1) {
      const j = jours[i]!;
      for (let k = 0; k < series.length; k += 1) {
        const s = series[k]!;
        const v = s.valeur(j);
        if (!v) continue;
        formes += `<rect x="${x(i) - pas * 0.35 + k * largeur}" y="${y(v)}" width="${largeur}" height="${VIZ_H - y(v)}" fill="${s.couleur}"/>`;
      }
    }
  } else {
    for (const s of series) {
      const pts: string[] = [];
      for (let i = 0; i < jours.length; i += 1) {
        const v = s.valeur(jours[i]!);
        if (v != null) pts.push(`${x(i)},${y(v)}`);
      }
      formes += `<polyline fill="none" stroke="${s.couleur}" stroke-width="2" stroke-linejoin="round" vector-effect="non-scaling-stroke" points="${pts.join(" ")}"/>`;
    }
  }

  for (let i = 0; i < jours.length; i += 1) {
    const j = jours[i]!;
    const info = `${fmtDate(j.jour)} — ${series
      .map((s) => `${s.libelle} : ${s.valeur(j) == null ? "—" : fmtNombre.format(s.valeur(j)!)}${unite ? ` ${unite}` : ""}`)
      .join(" · ")}`;
    formes += `<rect x="${x(i) - pas / 2}" y="0" width="${Math.max(pas, 1)}" height="${VIZ_H}" fill="transparent"><title>${echHtml(info)}</title></rect>`;
  }

  return rendreRepere({
    titre,
    jours,
    haut,
    ticks,
    plafond,
    legende: plafond != null ? [...series, { libelle: "Limite du forfait", couleur: "var(--color-encre)" }] : series,
    etiquettes,
    svgInterne: formes,
  });
}

export function rendreBarresEmpilees<P extends PointJour>(opts: {
  titre: string;
  jours: P[];
  segments: (j: P) => { libelle: string; valeur: number }[];
}): string {
  const { titre, jours, segments } = opts;
  if (jours.length === 0) return "";
  const ticks = graduations(Math.max(0, ...jours.map((j) => segments(j).reduce((s, x) => s + x.valeur, 0))));
  const haut = ticks[4]!;
  const largeur = VIZ_L / jours.length;
  const legende = segments(jours[0]!).map((s, i) => ({ libelle: s.libelle, couleur: COULEURS_VIZ[i]! }));
  const etiquettes = jours.map((j, i) => {
    const total = segments(j).reduce((t, x) => t + x.valeur, 0);
    return { gauche: ((i + 0.5) / jours.length) * 100, bas: (total / haut) * 100, valeur: total };
  });

  let formes = "";
  for (let i = 0; i < jours.length; i += 1) {
    const j = jours[i]!;
    let base = VIZ_H;
    const segs = segments(j);
    for (let k = 0; k < segs.length; k += 1) {
      const s = segs[k]!;
      const h = (s.valeur / haut) * VIZ_H;
      base -= h;
      if (h > 0) {
        formes += `<rect x="${i * largeur + largeur * 0.15}" y="${base}" width="${largeur * 0.7}" height="${Math.max(0, h - 1)}" fill="${COULEURS_VIZ[k]}"><title>${echHtml(`${fmtDate(j.jour)} — ${s.libelle} : ${fmtNombre.format(s.valeur)} requêtes`)}</title></rect>`;
      }
    }
  }

  return rendreRepere({ titre, jours, haut, ticks, legende, etiquettes, svgInterne: formes });
}

export function rendrePartage(titre: string, parts: { libelle: string; valeur: number }[]): string {
  const total = parts.reduce((s, p) => s + p.valeur, 0);
  if (total === 0) return "";
  const couleurs = ["var(--serie-1)", "var(--serie-2)"];
  const aria = parts.map((p) => `${p.libelle} ${Math.round((p.valeur / total) * 100)} %`).join(", ");
  const barres = parts
    .map((p, i) =>
      p.valeur > 0
        ? `<div style="width:${(p.valeur / total) * 100}%;background:${couleurs[i]}" title="${echHtml(`${p.libelle} : ${fmtNombre.format(p.valeur)}`)}"></div>`
        : "",
    )
    .join("");
  const legende = rendreLegende(
    parts.map((p, i) => ({
      libelle: `${p.libelle} : ${Math.round((p.valeur / total) * 100)} % (${fmtNombre.format(p.valeur)})`,
      couleur: couleurs[i]!,
    })),
  );
  return `<section class="viz mt-8"><h2 class="titre-section">${echHtml(titre)}</h2><div class="mt-3 flex h-6 gap-0.5 overflow-hidden rounded" role="img" aria-label="${echHtml(aria)}">${barres}</div>${legende}</section>`;
}

// ------------------------------------------------------------ Séries temporelles (style Grafana)

export type SerieTemporelle = {
  libelle: string;
  couleur: string;
  tirets?: boolean;
  aire?: boolean;
  valeur: (p: PointMetrique) => number | null | undefined;
};

const LIBELLES_EVENEMENT: Record<TypeEvenementMetrique, { libelle: string; couleur: string }> = {
  deploy: { libelle: "Déploiement", couleur: "var(--color-accent)" },
  restart: { libelle: "Redémarrage", couleur: "var(--serie-4)" },
  oom: { libelle: "OOM (mémoire saturée)", couleur: "var(--grafana-oom)" },
};

const pad2Utc = (n: number) => (n < 10 ? `0${n}` : String(n));

function fmtHorodatageAxe(tsMs: number, dureeMs: number, montrerDate: boolean): string {
  const d = new Date(tsMs);
  if (dureeMs > 48 * 3600_000) return fmtDateCourteUtc(d);
  const hhmm = `${pad2Utc(d.getUTCHours())}:${pad2Utc(d.getUTCMinutes())}`;
  return montrerDate ? `${fmtDateCourteUtc(d)} ${hhmm}` : hhmm;
}

function fmtHorodatageComplet(tsMs: number): string {
  const d = new Date(tsMs);
  return `${fmtDateCourteUtc(d)} ${pad2Utc(d.getUTCHours())}:${pad2Utc(d.getUTCMinutes())} UTC`;
}

function echJsonScript(objet: unknown): string {
  return JSON.stringify(objet).replace(/</g, "\\u003c").replace(/>/g, "\\u003e").replace(/&/g, "\\u0026");
}

/**
 * Panneau de série temporelle façon Grafana : courbes SVG + aire légère, plafond forfait,
 * marqueurs verticaux d'événements, légende tabulaire Actuel/Moy/Pic (lisible sans JS)
 * et données JSON numériques pour le curseur interactif synchronisé côté client.
 */
export function rendreSerieTemporelle(opts: {
  titre: string;
  groupe: string;
  extrait: ExtraitMetriques;
  series: SerieTemporelle[];
  unite?: string;
  plafond?: number | null;
  fractionnaire?: boolean;
  decimales?: number;
}): string {
  const { titre, groupe, extrait, series, unite = "", plafond, fractionnaire = false } = opts;
  const decimales = opts.decimales ?? (fractionnaire ? 3 : 0);
  const fmtVal = (v: number) => fmtNombreFr(v, decimales);

  const seriesActives = series
    .map((s) => {
      const pts: [number, number][] = [];
      for (const p of extrait.points) {
        const v = s.valeur(p);
        if (v != null && Number.isFinite(v)) pts.push([p.tsMs, v]);
      }
      return { serie: s, pts, resume: resumeSerie(extrait.points, s.valeur) };
    })
    .filter((item) => item.pts.length > 0 && item.resume !== null);

  if (seriesActives.length === 0) return "";

  let maxVal = plafond ?? 0;
  for (const item of seriesActives) {
    if (item.resume && item.resume.pic > maxVal) maxVal = item.resume.pic;
  }
  const ticks = graduations(maxVal, fractionnaire);
  const haut = ticks[4]!;
  const debutMs = extrait.debutMs;
  const finMs = extrait.finMs;
  const spanMs = Math.max(1, finMs - debutMs);
  const seuilTrouMs = Math.max(extrait.pasMs * 3.5, 900_000);

  const xDe = (tsMs: number) => (finMs === debutMs ? VIZ_L / 2 : ((tsMs - debutMs) / spanMs) * VIZ_L);
  const yDe = (v: number) => VIZ_H - Math.max(0, Math.min(1, v / haut)) * VIZ_H;

  const lignesGrille = ticks
    .map((t) => {
      const y = VIZ_H - (t / haut) * VIZ_H;
      return `<line x1="0" x2="${VIZ_L}" y1="${y}" y2="${y}" stroke="var(--color-filet)" vector-effect="non-scaling-stroke"/>`;
    })
    .join("");

  const lignePlafond =
    plafond != null && haut > 0
      ? `<line x1="0" x2="${VIZ_L}" y1="${yDe(plafond)}" y2="${yDe(plafond)}" stroke="var(--color-encre)" stroke-dasharray="6 4" vector-effect="non-scaling-stroke"><title>${echHtml(`Limite du forfait : ${fmtVal(plafond)}${unite ? ` ${unite}` : ""}`)}</title></line>`
      : "";

  let formes = "";
  for (const { serie, pts } of seriesActives) {
    // Découpe en segments continus si des points manquent (> 3,5 pas).
    const segments: [number, number][][] = [];
    let courant: [number, number][] = [];
    for (const pt of pts) {
      if (courant.length > 0 && pt[0] - courant.at(-1)![0] > seuilTrouMs) {
        segments.push(courant);
        courant = [];
      }
      courant.push(pt);
    }
    if (courant.length > 0) segments.push(courant);

    for (const seg of segments) {
      if (seg.length === 1) {
        const [ts, v] = seg[0]!;
        formes += `<circle cx="${xDe(ts).toFixed(1)}" cy="${yDe(v).toFixed(1)}" r="3" fill="${serie.couleur}"/>`;
        continue;
      }
      const coords = seg.map(([ts, v]) => `${xDe(ts).toFixed(1)},${yDe(v).toFixed(1)}`);
      if (serie.aire !== false) {
        const x0 = xDe(seg[0]![0]).toFixed(1);
        const x1 = xDe(seg.at(-1)![0]).toFixed(1);
        formes += `<polygon fill="${serie.couleur}" fill-opacity="0.11" points="${x0},${VIZ_H} ${coords.join(" ")} ${x1},${VIZ_H}"/>`;
      }
      const dash = serie.tirets ? ` stroke-dasharray="4 3"` : "";
      formes += `<polyline fill="none" stroke="${serie.couleur}" stroke-width="2"${dash} stroke-linejoin="round" vector-effect="non-scaling-stroke" points="${coords.join(" ")}"/>`;
    }
  }

  const traitsEvenements = extrait.evenements
    .map((ev) => {
      const cfg = LIBELLES_EVENEMENT[ev.type];
      const x = xDe(ev.tsMs).toFixed(1);
      return `<line x1="${x}" x2="${x}" y1="0" y2="${VIZ_H}" stroke="${cfg.couleur}" stroke-width="1.5" stroke-dasharray="3 3" vector-effect="non-scaling-stroke"><title>${echHtml(`${cfg.libelle} — ${fmtHorodatageComplet(ev.tsMs)}`)}</title></line>`;
    })
    .join("");

  const axeGauche = ticks
    .map(
      (t) =>
        `<span class="absolute right-0 -translate-y-1/2" style="top:${100 - (t / haut) * 100}%">${echHtml(fmtVal(t))}</span>`,
    )
    .join("");

  const nbRep = 5;
  const repX = Array.from({ length: nbRep }, (_, idx) => {
    const ts = debutMs + (spanMs * idx) / (nbRep - 1);
    const montrerDate = idx === 0 || idx === nbRep - 1;
    const cls = idx === 1 || idx === 3 ? ` class="hidden sm:inline"` : "";
    return `<span${cls}>${echHtml(fmtHorodatageAxe(ts, spanMs, montrerDate))}</span>`;
  }).join("");

  const legendeRows = seriesActives
    .map(({ serie, resume }) => {
      const suffixe = unite ? ` ${unite}` : "";
      return `<tr class="grafana-legende__ligne"><th scope="row" class="grafana-legende__nom"><span aria-hidden="true" class="inline-block size-2.5 shrink-0 rounded-sm" style="background:${serie.couleur}"></span><span>${echHtml(serie.libelle)}</span></th><td>${echHtml(`${fmtVal(resume!.actuel)}${suffixe}`)}</td><td>${echHtml(`${fmtVal(resume!.moyenne)}${suffixe}`)}</td><td>${echHtml(`${fmtVal(resume!.pic)}${suffixe}`)}</td></tr>`;
    })
    .join("");

  const payload = echJsonScript({
    debutMs,
    finMs,
    unite,
    decimales,
    series: seriesActives.map(({ serie, pts }) => ({
      libelle: serie.libelle,
      couleur: serie.couleur,
      pts,
    })),
    evenements: extrait.evenements.map((ev) => ({ tsMs: ev.tsMs, type: ev.type })),
  });

  const labelAria = `${titre}, du ${fmtHorodatageComplet(debutMs)} au ${fmtHorodatageComplet(finMs)}`;

  return `<article class="viz grafana-panneau min-w-0 rounded-lg border p-4" data-grafana-panneau data-grafana-groupe="${echHtml(groupe)}">
<div class="flex flex-wrap items-baseline justify-between gap-2"><h3 class="text-sm font-semibold">${echHtml(titre)}</h3>${plafond != null ? `<span class="text-xs text-gris tabular-nums">Limite : ${echHtml(`${fmtVal(plafond)}${unite ? ` ${unite}` : ""}`)}</span>` : ""}</div>
<div class="mt-3 flex gap-2">
<div class="relative w-11 shrink-0 text-right text-xs text-gris tabular-nums" aria-hidden="true">${axeGauche}</div>
<div class="grafana-zone relative min-w-0 flex-1" data-grafana-zone>
<svg viewBox="0 0 ${VIZ_L} ${VIZ_H}" preserveAspectRatio="none" class="block h-44 w-full overflow-visible" role="img" aria-label="${echHtml(labelAria)}">${lignesGrille}${lignePlafond}${formes}${traitsEvenements}<line class="grafana-curseur" data-grafana-curseur x1="0" x2="0" y1="0" y2="${VIZ_H}" stroke="var(--color-encre)" stroke-opacity="0.55" stroke-width="1" vector-effect="non-scaling-stroke" visibility="hidden"/></svg>
<div class="grafana-bulle" data-grafana-bulle hidden></div>
</div>
</div>
<div class="ml-13 mt-1 flex justify-between text-[11px] text-gris tabular-nums" aria-hidden="true">${repX}</div>
<div class="mt-3 overflow-x-auto"><table class="grafana-legende w-full text-xs tabular-nums"><thead><tr><th scope="col">Série</th><th scope="col">Actuel</th><th scope="col">Moy.</th><th scope="col">Pic</th></tr></thead><tbody>${legendeRows}</tbody></table></div>
<script type="application/json" data-grafana-serie>${payload}</script>
</article>`;
}

