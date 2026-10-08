"use client";

import { useEffect, useMemo, useRef, useState } from "react";

import { QuestionBlocs } from "@/components/QuestionBlocs";
import { SommaireCopie } from "@/components/SommaireCopie";
import { brancherSelectionBlocs } from "@/lib/selectionBlocs";
import { extraireSommaire } from "@/lib/sommaireCopie";

export { ancre } from "@/lib/htmlCopie";

/**
 * La fiche envoie le Markdown. KaTeX ne tourne qu'ici, dans le navigateur :
 * la réponse serveur n'embarque ni le HTML des formules, ni de MathML,
 * ni l'arbre `node`, ni une description React des spans.
 *
 * Sur une copie (`slug`), un clic sélectionne les `[data-bloc]`.
 * Les ids choisis se lisent sur l'article (`selectionBlocs.ts`).
 * `QuestionBlocs` pose une question, ouvre le mode humain ou le chat
 * de rédaction sur cette sélection (mêmes ids, rien dans l'URL).
 * `SommaireCopie` saute aux titres déjà ancrés (`id` / `data-ancre`),
 * hors de l'article pour ne pas changer la sélection.
 */
export function CopieViewer({
  contenu,
  slug,
  connecte = false,
}: {
  contenu: string;
  slug?: string;
  /** Compte ouvert : question, modification, chat de rédaction. Sinon, l'invite. */
  connecte?: boolean;
}) {
  const [html, setHtml] = useState<string | null>(null);
  const articleRef = useRef<HTMLElement>(null);
  const annonceRef = useRef<HTMLParagraphElement>(null);
  const sommaire = useMemo(() => (html && slug ? extraireSommaire(html) : []), [html, slug]);

  useEffect(() => {
    let ignore = false;
    import("@/lib/htmlCopie").then(({ htmlCopie }) => {
      // `blocs` seulement sur une copie : sujet et rapport n'ont pas de slug.
      const rendu = htmlCopie(contenu, slug ? { slug, blocs: true } : undefined);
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
    const vise =
      document.getElementById(id) ??
      articleRef.current?.querySelector<HTMLElement>(`[data-bloc="${CSS.escape(id)}"]`);
    vise?.scrollIntoView({ block: "center" });
  }, [html]);

  useEffect(() => {
    const article = articleRef.current;
    if (!article || !html || !slug) return;
    return brancherSelectionBlocs(article, {
      annoncer: (message) => {
        if (annonceRef.current) annonceRef.current.textContent = message;
      },
    });
  }, [html, slug]);

  return (
    <>
      {slug ? (
        <p className="copie-annonce">
          Sélection des blocs : clic, majuscule et clic pour une plage, commande ou contrôle et clic pour
          ajouter. Échap efface.
        </p>
      ) : null}
      <p ref={annonceRef} className="copie-annonce" aria-live="polite" aria-atomic="true" />
      {slug && sommaire.length > 0 ? <SommaireCopie entrees={sommaire} articleRef={articleRef} /> : null}
      <article
        ref={articleRef}
        className="copie-prose min-w-0 max-w-full text-[1rem] leading-relaxed text-encre"
        {...(html ? { dangerouslySetInnerHTML: { __html: html } } : {})}
      />
      {slug ? (
        <QuestionBlocs
          key={html ?? "vide"}
          articleRef={articleRef}
          slug={slug}
          markdown={contenu}
          connecte={connecte}
          pret={html}
        />
      ) : null}
    </>
  );
}
