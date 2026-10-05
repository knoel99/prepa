"use client";

import { useEffect, useState } from "react";

export { ancre } from "@/lib/htmlCopie";

/**
 * La fiche envoie le Markdown. KaTeX ne tourne qu'ici, dans le navigateur :
 * la réponse serveur n'embarque ni le HTML des formules, ni de MathML,
 * ni l'arbre `node`, ni une description React des spans.
 */
export function CopieViewer({ contenu, slug }: { contenu: string; slug?: string }) {
  const [html, setHtml] = useState<string | null>(null);

  useEffect(() => {
    let ignore = false;
    import("@/lib/htmlCopie").then(({ htmlCopie }) => {
      const rendu = htmlCopie(contenu, slug ? { slug } : undefined);
      if (!ignore) setHtml(rendu);
    });
    return () => {
      ignore = true;
    };
  }, [contenu, slug]);

  useEffect(() => {
    if (!html) return;
    const id = decodeURIComponent(window.location.hash.replace(/^#/, ""));
    if (!id) return;
    document.getElementById(id)?.scrollIntoView();
  }, [html]);

  return (
    <article
      className="copie-prose min-w-0 max-w-full text-[1rem] leading-relaxed text-plume"
      {...(html ? { dangerouslySetInnerHTML: { __html: html } } : {})}
    />
  );
}
