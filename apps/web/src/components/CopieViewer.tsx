"use client";

import { useCallback, useEffect, useId, useRef, useState } from "react";

import { SommaireCopie } from "@/components/SommaireCopie";
import { CLASSE_REPLIABLE } from "@/lib/alertesCorrige";
import { extraireSommaire, type EntreeSommaire } from "@/lib/sommaireCopie";

/**
 * La fiche envoie le Markdown. KaTeX ne tourne qu'ici, dans le navigateur :
 * la réponse serveur n'embarque ni le HTML des formules, ni de MathML,
 * ni l'arbre `node`, ni une description React des spans.
 *
 * `sommaire` (corrigés) : `SommaireCopie` saute aux titres déjà ancrés
 * (`id`). Ses titres sont lus sur le HTML rendu, et leurs
 * formules repassent par KaTeX (`formuleEnLigne`, mêmes options et macros),
 * dans le même import différé que la copie.
 *
 * Corrigé guidé (`guide`) : indications et solutions arrivent repliées
 * (`<details>`, `alertesCorrige.ts`) ; un bouton les déplie ou replie toutes.
 * Un lien `#ancre` vers un titre replié ouvre ses `<details>` parents.
 */
export function CopieViewer({
  contenu,
  sommaire: avecSommaire = false,
  guide = false,
}: {
  contenu: string;
  /** Corrigé : sommaire des titres. */
  sommaire?: boolean;
  /** Corrigé guidé : replis et bouton « Tout déplier ». */
  guide?: boolean;
}) {
  const [html, setHtml] = useState<string | null>(null);
  const [sommaire, setSommaire] = useState<EntreeSommaire[]>([]);
  const [nbReplis, setNbReplis] = useState(0);
  const [toutOuvert, setToutOuvert] = useState(false);
  const idArticle = useId();
  const articleRef = useRef<HTMLElement>(null);

  useEffect(() => {
    let ignore = false;
    import("@/lib/htmlCopie").then(({ htmlCopie, formuleEnLigne }) => {
      const rendu = htmlCopie(contenu, { guide });
      if (ignore) return;
      setHtml(rendu);
      setSommaire(avecSommaire ? extraireSommaire(rendu, formuleEnLigne) : []);
    });
    return () => {
      ignore = true;
    };
  }, [contenu, avecSommaire, guide]);

  useEffect(() => {
    if (!html) return;
    const id = decodeURIComponent(window.location.hash.replace(/^#/, ""));
    if (!id) return;
    const vise = document.getElementById(id);
    for (let p = vise?.closest("details"); p; p = p.parentElement?.closest("details")) p.open = true;
    vise?.scrollIntoView({ block: "center" });
  }, [html]);

  const replis = useCallback(
    () => Array.from(articleRef.current?.querySelectorAll<HTMLDetailsElement>(`details.${CLASSE_REPLIABLE}`) ?? []),
    [],
  );

  // Le libellé du bouton suit les ouvertures faites une à une (événement `toggle`).
  useEffect(() => {
    const article = articleRef.current;
    if (!article || !html || !guide) return;
    const lire = () => {
      const tous = replis();
      setNbReplis(tous.length);
      setToutOuvert(tous.length > 0 && tous.every((d) => d.open));
    };
    lire();
    article.addEventListener("toggle", lire, true);
    return () => article.removeEventListener("toggle", lire, true);
  }, [html, guide, replis]);

  const basculerTout = () => {
    const ouvrir = !toutOuvert;
    for (const d of replis()) d.open = ouvrir;
    setToutOuvert(ouvrir);
  };

  return (
    <>
      {avecSommaire && sommaire.length > 0 ? <SommaireCopie entrees={sommaire} articleRef={articleRef} /> : null}
      {guide && nbReplis > 0 ? (
        <div className="replis-corrige">
          <button
            type="button"
            className="capsule replis-corrige__bouton"
            aria-controls={idArticle}
            aria-expanded={toutOuvert}
            onClick={basculerTout}
          >
            {toutOuvert ? "Tout replier" : "Tout déplier"}
          </button>
        </div>
      ) : null}
      <article
        id={idArticle}
        ref={articleRef}
        className="copie-prose min-w-0 max-w-full text-[1rem] leading-relaxed text-encre"
        {...(html ? { dangerouslySetInnerHTML: { __html: html } } : {})}
      />
    </>
  );
}
