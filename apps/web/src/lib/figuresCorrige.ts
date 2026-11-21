import type { Element, ElementContent, Root, Text } from "hast";
import { SKIP, visit } from "unist-util-visit";

/**
 * Figures des corrigés (docs/CORRIGES.md, « Figures »).
 *
 * Passe rehype, après `preparerCopie` (les `src` sont déjà passés par
 * `defaultUrlTransform`, le HTML brut est déjà neutralisé) et avant
 * `alertesCorrige` (une figure dans une `#### Solution` est repliée avec elle).
 *
 * Un paragraphe qui ne contient qu'une image devient :
 *
 *   <figure class="figure-corrige">
 *     <div class="figure-corrige__carte"><img loading="lazy" decoding="async" alt="…"></div>
 *     <figcaption>légende (= alt) · <a href="src">Ouvrir en grand</a></figcaption>
 *   </figure>
 *
 * Choix :
 * - le `src` n'est **pas réécrit** ici : la réécriture vers `/figures/corriges/…`
 *   est faite une fois pour toutes à l'ingestion (`catalog.corriges.reecrire_figures`).
 *   Un chemin relatif resté tel quel (`figures/x.svg`) se résout sous `/epreuves/…`
 *   et donne une image cassée : c'est un défaut de contenu, signalé par
 *   `scripts/verifier_corriges.py` et l'ingestion ;
 * - un `src` vidé par `defaultUrlTransform` (`data:`, `javascript:`) laisse le
 *   paragraphe tel quel : pas de carte autour d'une image vide ;
 * - une image au milieu d'un texte reste une image en ligne.
 */

export const CLASSE_FIGURE = "figure-corrige";

function texte(value: string): Text {
  return { type: "text", value };
}

function imageSeule(p: Element): Element | null {
  const utiles = p.children.filter((c) => !(c.type === "text" && !c.value.trim()));
  if (utiles.length !== 1) return null;
  const img = utiles[0]!;
  return img.type === "element" && img.tagName === "img" ? img : null;
}

export function figure(p: Element, img: Element): Element | null {
  const src = String(img.properties.src ?? "").trim();
  if (!src) return null;
  const alt = String(img.properties.alt ?? "").trim();
  const image: Element = {
    type: "element",
    tagName: "img",
    properties: {
      ...img.properties,
      src,
      alt,
      loading: "lazy",
      decoding: "async",
      className: ["figure-corrige__image"],
    },
    children: [],
  };
  const lien: Element = {
    type: "element",
    tagName: "a",
    properties: {
      href: src,
      target: "_blank",
      rel: ["noopener"],
      className: ["figure-corrige__agrandir"],
      ariaLabel: alt ? `Ouvrir en grand : ${alt}` : "Ouvrir la figure en grand",
    },
    children: [texte("Ouvrir en grand")],
  };
  const legende: ElementContent[] = alt
    ? [{ type: "element", tagName: "span", properties: { className: ["figure-corrige__texte"] }, children: [texte(alt)] }, texte(" "), lien]
    : [lien];
  return {
    type: "element",
    tagName: "figure",
    properties: { ...p.properties, className: [CLASSE_FIGURE] },
    children: [
      { type: "element", tagName: "div", properties: { className: ["figure-corrige__carte"] }, children: [image] },
      { type: "element", tagName: "figcaption", properties: { className: ["figure-corrige__legende"] }, children: legende },
    ],
  };
}

export function figuresCorrige() {
  return (arbre: Root) => {
    visit(arbre, "element", (noeud, index, parent) => {
      if (noeud.tagName !== "p" || !parent || typeof index !== "number") return;
      const img = imageSeule(noeud);
      if (!img) return;
      const remplacant = figure(noeud, img);
      if (!remplacant) return;
      parent.children[index] = remplacant;
      return SKIP;
    });
  };
}
