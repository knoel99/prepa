import { toText } from "hast-util-to-text";
import { urlAttributes } from "html-url-attributes";
import type { Element, ElementContent, Root, Text } from "hast";
import katex from "katex";
import { defaultUrlTransform } from "react-markdown";
import rehypeKatex from "rehype-katex";
import rehypeStringify from "rehype-stringify";
import remarkMath from "remark-math";
import remarkParse from "remark-parse";
import remarkRehype from "remark-rehype";
import { unified } from "unified";
import { SKIP, visit } from "unist-util-visit";
import type { VFile } from "vfile";

import { hrefDiscussions, slugValide } from "./discussions.ts";

/** Slug d'ancre partagé avec le sommaire (CopieSelector). */
export function ancre(texte: string): string {
  return texte
    .toLowerCase()
    .replace(/[^\wÀ-ɏ]+/g, "-")
    .replace(/^-|-$/g, "");
}

const CLASSES: Record<string, string> = {
  h2: "scroll-mt-24 mt-12 border-t border-plume/10 pt-8 font-display text-xl font-semibold text-plume",
  h3: "scroll-mt-24 mt-7 font-display text-lg font-medium text-plume",
  h4: "scroll-mt-24 mt-5 font-display font-semibold text-plume",
  p: "my-5 leading-[1.9]",
  ul: "my-5 list-disc pl-6",
  ol: "my-5 list-decimal pl-6",
  strong: "font-semibold",
  blockquote: "my-6 border-l-2 border-sanguine pl-4 italic text-plume/70",
  hr: "my-10 border-plume/10",
};

/** Premier identifiant libre : le libellé nu, puis `-2`, `-3`, … */
function idDisponible(base: string, pris: Set<string>): string {
  if (!pris.has(base)) return base;
  let n = 2;
  while (pris.has(`${base}-${n}`)) n += 1;
  return `${base}-${n}`;
}

/** Le titre devient un lien vers son propre `id`. Le `id` reste sur le titre. */
function rendreCliquable(noeud: Element, id: string) {
  const lien: Element = {
    type: "element",
    tagName: "a",
    properties: {
      href: `#${encodeURIComponent(id)}`,
      className: ["ancre-titre"],
    },
    children: noeud.children,
  };
  noeud.children = [lien];
}

function ajouterCommentaire(noeud: Element, slug: string, id: string) {
  const lien: Element = {
    type: "element",
    tagName: "a",
    properties: {
      href: hrefDiscussions(slug, null, id),
      className: ["ancre-commentaire"],
    },
    children: [{ type: "text", value: "Commenter" } satisfies Text],
  };
  noeud.children.push(lien);
}

/**
 * Prépare l'arbre avant compilation.
 * `position` (ligne, colonne) ne part pas dans le HTML : c'était la prop `node`.
 * Le HTML brut du Markdown redevient du texte, comme avec react-markdown.
 *
 * Les niveaux `h2` / `h3` / `h4` et leurs `id` ne dépendent pas du viewport :
 * le même Markdown donne le même HTML à 390 px et à 1280 px.
 * `h2` : slug du libellé seul, comme avant (les fils déjà posés visent cet id).
 * `h3` et `h4` : slug du parent + libellé, puis `-2`, `-3` si le id est pris.
 */
function preparerCopie(slug?: string) {
  const slugOk = slug && slugValide(slug) ? slug : "";
  return (arbre: Root) => {
    const pris = new Set<string>();
    let idH2 = "";
    let idH3 = "";
    visit(arbre, (noeud, index, parent) => {
      delete noeud.position;

      if (noeud.type === "raw" && parent && typeof index === "number" && "value" in noeud) {
        const texte: ElementContent = { type: "text", value: String(noeud.value ?? "") };
        parent.children[index] = texte;
        return index;
      }

      if (noeud.type !== "element") return;

      const classe = CLASSES[noeud.tagName];
      if (classe && noeud.properties.className == null) {
        noeud.properties.className = classe.split(" ");
      }
      const tag = noeud.tagName;
      if (tag === "h1") {
        idH2 = "";
        idH3 = "";
      } else if (tag === "h2") {
        // Ne pas préfixer ni dédoublonner : un id déjà en base doit rester valide.
        if (noeud.properties.id == null) {
          noeud.properties.id = ancre(toText(noeud));
        }
        const id = String(noeud.properties.id ?? "");
        pris.add(id);
        idH2 = id;
        idH3 = "";
        if (slugOk && id) ajouterCommentaire(noeud, slugOk, id);
      } else if (tag === "h3" || tag === "h4") {
        if (noeud.properties.id == null) {
          const libelle = ancre(toText(noeud)) || "sans-titre";
          const parentId = tag === "h3" ? idH2 : idH3 || idH2;
          const base = parentId ? `${parentId}-${libelle}` : libelle;
          noeud.properties.id = idDisponible(base, pris);
        }
        const id = String(noeud.properties.id ?? "");
        pris.add(id);
        if (tag === "h3") idH3 = id;
        if (id) {
          rendreCliquable(noeud, id);
          if (slugOk) ajouterCommentaire(noeud, slugOk, id);
        }
      }

      for (const cle of Object.keys(urlAttributes)) {
        if (!Object.hasOwn(noeud.properties, cle)) continue;
        const portee = urlAttributes[cle];
        if (portee !== null && !portee.includes(noeud.tagName)) continue;
        const valeur = noeud.properties[cle];
        noeud.properties[cle] = defaultUrlTransform(String(valeur || ""));
      }
    });
  };
}
