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
