import { toText } from "hast-util-to-text";
import { urlAttributes } from "html-url-attributes";
import type { ElementContent, Root } from "hast";
import { defaultUrlTransform } from "react-markdown";
import rehypeKatex from "rehype-katex";
import rehypeStringify from "rehype-stringify";
import remarkMath from "remark-math";
import remarkParse from "remark-parse";
import remarkRehype from "remark-rehype";
import { unified } from "unified";
import { visit } from "unist-util-visit";

/** Slug d'ancre partagé avec le sommaire (CopieSelector). */
export function ancre(texte: string): string {
  return texte
    .toLowerCase()
    .replace(/[^\wÀ-ɏ]+/g, "-")
    .replace(/^-|-$/g, "");
}

const CLASSES: Record<string, string> = {
  h2: "scroll-mt-24 mt-10 border-t border-plume/10 pt-6 font-display text-xl font-semibold text-plume",
  h3: "mt-5 font-display text-lg font-medium text-plume",
  p: "my-3.5 leading-[1.75]",
  ul: "my-3.5 list-disc pl-6",
  ol: "my-3.5 list-decimal pl-6",
  strong: "font-semibold",
  blockquote: "my-4 border-l-2 border-sanguine pl-4 italic text-plume/70",
  hr: "my-8 border-plume/10",
};

/**
 * Prépare l'arbre avant compilation.
 * `position` (ligne, colonne) ne part pas dans le HTML : c'était la prop `node`.
 * Le HTML brut du Markdown redevient du texte, comme avec react-markdown.
 */
function preparerCopie() {
  return (arbre: Root) => {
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
      if (noeud.tagName === "h2" && noeud.properties.id == null) {
        noeud.properties.id = ancre(toText(noeud));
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

/**
 * Dessine une copie dans le navigateur, à partir du Markdown.
 * Un seul bloc HTML, formules comprises. Ce n'est pas le HTML servi :
 * CopieViewer ne l'appelle que dans un effet, après le chargement.
 */
export function htmlCopie(contenu: string): string {
  const fichier = unified()
    .use(remarkParse)
    .use(remarkMath)
    .use(remarkRehype, { allowDangerousHtml: true })
    .use(rehypeKatex, { errorColor: "#b93a2b" })
    .use(preparerCopie)
    .use(rehypeStringify)
    .processSync(contenu);

  return String(fichier);
}
