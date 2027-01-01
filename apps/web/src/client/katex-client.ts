/**
 * Chunk client différé (chargé uniquement quand `[data-copie-viewer]` est présent) :
 * - rend en place les `<code class="language-math">` du DOM serveur via KaTeX ;
 * - colle la ponctuation adjacente aux formules en ligne (`.math-colle`) ;
 * - monte le bouton « Tout déplier / Tout replier » en mode guidé ;
 * - construit et pilote le sommaire (`#fiche-marge` ≥ 1280 px ou tiroir mobile) ;
 * - ouvre les `<details>` vers l'ancre `#id` initiale.
 *
 * N'importe ni `unified` ni `remark` ni `rehype` : uniquement `katex` et les utilitaires purs.
 */
import katex from "katex";

import {
  construireAligned,
  GRIS_ERREUR,
  MACROS,
  reparerConversion,
  reparerFormuleAvec,
} from "../lib/mathsPur.ts";
import { CLASSE_REPLIABLE, deplierVers } from "../lib/replis.ts";
import { arborescence, hrefAncre, type EntreeSommaire, type NoeudSommaire } from "../lib/sommaireCopie.ts";

function optionsKatex(displayMode: boolean) {
  return {
    displayMode,
    throwOnError: false,
    errorColor: GRIS_ERREUR,
    strict: "ignore" as const,
    macros: { ...MACROS },
  };
}

function passeKatex(tex: string, displayMode: boolean): boolean {
  try {
    katex.renderToString(tex, { ...optionsKatex(displayMode), throwOnError: true });
    return true;
  } catch {
    return false;
  }
}

const OUVRANTE_AVANT = /[([«][ \u00a0]?$/;
const FERMANTE_APRES = /^(?:[\s\u00a0]*[)\].,;:!?»])+/;

function collerPonctuationInline(conteneur: HTMLElement): void {
  const formules = Array.from(conteneur.querySelectorAll<HTMLElement>("span.katex"));
  for (const formule of formules) {
    if (formule.closest(".katex-display, .math-colle")) continue;
    const parent = formule.parentElement;
    if (!parent) continue;

    const prev = formule.previousSibling;
    const next = formule.nextSibling;
    const ouvrante = prev?.nodeType === Node.TEXT_NODE && prev.textContent ? OUVRANTE_AVANT.exec(prev.textContent) : null;
    const fermante = next?.nodeType === Node.TEXT_NODE && next.textContent ? FERMANTE_APRES.exec(next.textContent) : null;
    if (!ouvrante && !fermante) continue;

    const enveloppe = document.createElement("span");
    enveloppe.className = "math-colle";
    parent.insertBefore(enveloppe, formule);

    if (ouvrante && prev?.textContent) {
      prev.textContent = prev.textContent.slice(0, -ouvrante[0].length);
      enveloppe.appendChild(document.createTextNode(ouvrante[0].replace(" ", "\u00a0")));
    }
    enveloppe.appendChild(formule);
    if (fermante && next?.textContent) {
      next.textContent = next.textContent.slice(fermante[0].length);
      enveloppe.appendChild(document.createTextNode(fermante[0].replace(/[\s\u00a0]+/g, "\u00a0")));
    }
  }
}

function rendreMathsDansArticle(article: HTMLElement): void {
  const codes = Array.from(article.querySelectorAll<HTMLElement>("code.language-math"));
  for (const code of codes) {
    let display = code.classList.contains("math-display");
    const seulSurLigne = code.dataset.seule === "1";
    const brut = code.textContent ?? "";
    let tex = reparerConversion(brut);

    if (seulSurLigne && !display) {
      const aligned = construireAligned(tex, (c) => passeKatex(c, true));
      if (aligned) tex = aligned;
      display = true;
    }

    const repare = reparerFormuleAvec(tex, (c) => passeKatex(c, display));
    if (repare !== null) tex = repare;

    const html = katex.renderToString(tex, optionsKatex(display));
    const gabarit = document.createElement("template");
    gabarit.innerHTML = html;
    const rendu = gabarit.content;

    const parent = code.parentElement;
    if (display && parent && (parent.tagName === "PRE" || (seulSurLigne && parent.tagName === "P"))) {
      parent.replaceWith(rendu);
    } else {
      code.replaceWith(rendu);
    }
  }
  collerPonctuationInline(article);
}

// ------------------------------------------------------------ Replis guidés

function initReplis(viewer: HTMLElement, article: HTMLElement): void {
  const replis = () => Array.from(article.querySelectorAll<HTMLDetailsElement>(`details.${CLASSE_REPLIABLE}`));
  const tousInit = replis();
  if (tousInit.length === 0) return;

  const barre = document.createElement("div");
  barre.className = "replis-corrige";
  const bouton = document.createElement("button");
  bouton.type = "button";
  bouton.className = "capsule replis-corrige__bouton";
  bouton.setAttribute("aria-controls", article.id);
  barre.appendChild(bouton);
  viewer.insertBefore(barre, article);

  let toutOuvert = false;
  const synchroniser = () => {
    const tous = replis();
    toutOuvert = tous.length > 0 && tous.every((d) => d.open);
    bouton.setAttribute("aria-expanded", String(toutOuvert));
    bouton.textContent = toutOuvert ? "Tout replier" : "Tout déplier";
  };

  synchroniser();
  article.addEventListener("toggle", synchroniser, true);
  bouton.addEventListener("click", () => {
    const ouvrir = !toutOuvert;
    for (const d of replis()) d.open = ouvrir;
    synchroniser();
  });
}

// ------------------------------------------------------------ Sommaire

const LIGNE_COURANTE = 96;
const REQUETE_LARGE = "(min-width: 1280px)";

function texteVisibleNoeud(noeud: Node): string {
  if (noeud.nodeType === Node.TEXT_NODE) return noeud.textContent ?? "";
  if (noeud.nodeType !== Node.ELEMENT_NODE) return "";
  const el = noeud as Element;
  if (el.classList.contains("katex-mathml")) return "";
  let out = "";
  for (const enfant of Array.from(el.childNodes)) out += texteVisibleNoeud(enfant);
  return out;
}

function extraireSommaire(article: HTMLElement): EntreeSommaire[] {
  const entrees: EntreeSommaire[] = [];
  for (const titre of Array.from(article.querySelectorAll<HTMLElement>("h2[id], h3[id], h4[id]"))) {
    const id = titre.id;
    if (!id) continue;
    const niveau = Number(titre.tagName.slice(1)) as 2 | 3 | 4;
    const source = titre.querySelector<HTMLElement>(":scope > a.ancre-titre") ?? titre;
    const texte = texteVisibleNoeud(source).replace(/\u200b/g, "").replace(/\s+/g, " ").trim();
    if (!texte) {
      entrees.push({ id, niveau, titre: "Sans titre" });
      continue;
    }
    const aFormule = source.querySelector(".katex") !== null;
    entrees.push(aFormule ? { id, niveau, titre: texte, titreHtml: source.innerHTML } : { id, niveau, titre: texte });
  }
  return entrees;
}

function construireListeSommaire(
  noeuds: readonly NoeudSommaire[],
  onAller: (event: MouseEvent, id: string) => void,
): HTMLOListElement {
  const ol = document.createElement("ol");
  ol.className = "sommaire__liste";
  for (const noeud of noeuds) {
    const li = document.createElement("li");
    li.className = `sommaire__item--h${noeud.niveau}`;
    const a = document.createElement("a");
    a.href = hrefAncre(noeud.id);
    a.className = "sommaire__lien";
    a.dataset.sommaireId = noeud.id;
    a.title = noeud.titre;
    if (noeud.titreHtml) {
      const span = document.createElement("span");
      span.className = "sommaire__libelle";
      span.innerHTML = noeud.titreHtml;
      a.appendChild(span);
    } else {
      a.textContent = noeud.titre;
    }
    a.addEventListener("click", (event) => onAller(event, noeud.id));
    li.appendChild(a);
    if (noeud.enfants.length > 0) {
      li.appendChild(construireListeSommaire(noeud.enfants, onAller));
    }
    ol.appendChild(li);
  }
  return ol;
}

function initSommaire(viewer: HTMLElement, article: HTMLElement): void {
  const entrees = extraireSommaire(article);
  if (entrees.length === 0) return;
  const arbre = arborescence(entrees);
  const media = window.matchMedia(REQUETE_LARGE);
  const marge = document.getElementById("fiche-marge");
  const panneauId = "sommaire-copie-panneau";

  let ouvert = false;
  let courant: string | null = null;

  const barre = document.createElement("div");
  barre.className = "sommaire-barre";
  const boutonOuvrir = document.createElement("button");
  boutonOuvrir.type = "button";
  boutonOuvrir.className = "bouton";
  boutonOuvrir.setAttribute("aria-controls", panneauId);
  boutonOuvrir.textContent = "Sommaire";
  barre.appendChild(boutonOuvrir);

  const fond = document.createElement("button");
  fond.type = "button";
  fond.className = "sommaire-fond";
  fond.setAttribute("aria-label", "Fermer le sommaire");

  const panneau = document.createElement("nav");
  panneau.id = panneauId;
  panneau.tabIndex = -1;
  panneau.setAttribute("aria-label", "Sommaire de la copie");

  const entete = document.createElement("div");
  entete.className = "sommaire__entete";
  const pTitre = document.createElement("p");
  pTitre.className = "sommaire__titre";
  pTitre.textContent = "Sommaire";
  const btnFermer = document.createElement("button");
  btnFermer.type = "button";
  btnFermer.className = "sommaire__fermer";
  btnFermer.setAttribute("data-fermer", "");
  btnFermer.textContent = "Fermer";
  entete.append(pTitre, btnFermer);

  const corps = document.createElement("div");
  corps.className = "sommaire__corps";
  panneau.append(entete, corps);

  const enMarge = () => media.matches && marge !== null;

  const fermer = () => {
    ouvert = false;
    mettreAJourAffichage();
    boutonOuvrir.focus();
  };

  const onAller = (event: MouseEvent, id: string) => {
    const cible = document.getElementById(id);
    if (cible) {
      deplierVers(cible);
      cible.scrollIntoView({ block: "start" });
      if (!cible.hasAttribute("tabindex")) cible.setAttribute("tabindex", "-1");
      cible.focus({ preventScroll: true });
    } else {
      event.preventDefault();
    }
    if (!enMarge()) {
      ouvert = false;
      mettreAJourAffichage();
    }
  };

  corps.appendChild(construireListeSommaire(arbre, onAller));

  boutonOuvrir.addEventListener("click", () => {
    ouvert = !ouvert;
    mettreAJourAffichage();
    if (ouvert && !enMarge()) panneau.focus({ preventScroll: true });
  });
  fond.addEventListener("click", fermer);
  btnFermer.addEventListener("click", fermer);
  panneau.addEventListener("keydown", (event) => {
    if (event.key !== "Escape" || !ouvert || enMarge()) return;
    event.preventDefault();
    event.stopPropagation();
    fermer();
  });

  const mettreAJourAffichage = () => {
    const surMarge = enMarge();
    const tiroir = ouvert && !surMarge;
    const montrer = surMarge || tiroir;

    panneau.className = surMarge ? "sommaire sommaire--marge" : "sommaire";
    panneau.dataset.ouvert = tiroir ? "true" : "false";
    if (montrer) panneau.removeAttribute("aria-hidden");
    else panneau.setAttribute("aria-hidden", "true");
    panneau.inert = !montrer;
    btnFermer.hidden = surMarge;

    if (surMarge && marge) {
      barre.remove();
      fond.remove();
      if (panneau.parentElement !== marge) marge.appendChild(panneau);
    } else {
      if (barre.parentElement !== viewer) viewer.insertBefore(barre, viewer.firstChild);
      boutonOuvrir.setAttribute("aria-expanded", String(tiroir));
      boutonOuvrir.setAttribute("aria-label", tiroir ? "Fermer le sommaire" : "Ouvrir le sommaire");
      if (tiroir) {
        if (fond.parentElement !== viewer) viewer.insertBefore(fond, barre.nextSibling);
      } else {
        fond.remove();
      }
      if (panneau.parentElement !== viewer) {
        viewer.insertBefore(panneau, (tiroir ? fond : barre).nextSibling);
      }
    }
  };

  const majCourant = () => {
    const vus = new Set<string>();
    const visibles: HTMLElement[] = [];
    for (const entree of entrees) {
      if (vus.has(entree.id)) continue;
      vus.add(entree.id);
      const el = document.getElementById(entree.id);
      if (el && el.getClientRects().length > 0) visibles.push(el);
    }
    if (visibles.length === 0) return;
    let choisi = visibles[0]!.id;
    for (const el of visibles) {
      if (el.getBoundingClientRect().top <= LIGNE_COURANTE) choisi = el.id;
      else break;
    }
    if (choisi === courant) return;
    courant = choisi;
    for (const lien of Array.from(corps.querySelectorAll<HTMLElement>("[data-sommaire-id]"))) {
      if (lien.dataset.sommaireId === courant) {
        lien.setAttribute("aria-current", "location");
        const rLien = lien.getBoundingClientRect();
        const rCorps = corps.getBoundingClientRect();
        if (rLien.top < rCorps.top) corps.scrollTop -= rCorps.top - rLien.top;
        else if (rLien.bottom > rCorps.bottom) corps.scrollTop += rLien.bottom - rCorps.bottom;
      } else {
        lien.removeAttribute("aria-current");
      }
    }
  };

  mettreAJourAffichage();
  majCourant();
  media.addEventListener("change", mettreAJourAffichage);
  window.addEventListener("scroll", majCourant, { passive: true });
  window.addEventListener("resize", majCourant);
}

// ------------------------------------------------------------ Lancement

for (const viewer of Array.from(document.querySelectorAll<HTMLElement>("[data-copie-viewer]"))) {
  const article = viewer.querySelector<HTMLElement>("article.copie-prose");
  if (!article) continue;
  rendreMathsDansArticle(article);
  if (viewer.dataset.guide === "1") initReplis(viewer, article);
  if (viewer.dataset.sommaire === "1") initSommaire(viewer, article);
}

const hashId = decodeURIComponent(window.location.hash.replace(/^#/, ""));
if (hashId) {
  const vise = document.getElementById(hashId);
  if (vise) {
    deplierVers(vise);
    vise.scrollIntoView({ block: "center" });
  }
}
