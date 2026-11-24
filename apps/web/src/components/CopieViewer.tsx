"use client";

import { useEffect, useId, useRef, useState } from "react";

import { SommaireCopie } from "@/components/SommaireCopie";
import { CLASSE_REPLIABLE, deplierVers } from "@/lib/replis";
import type { EntreeSommaire } from "@/lib/sommaireCopie";

function replisDe(article: HTMLElement | null): HTMLDetailsElement[] {
  return Array.from(article?.querySelectorAll<HTMLDetailsElement>(`details.${CLASSE_REPLIABLE}`) ?? []);
}

/**
 * Le serveur sert la copie en texte (`rendreTexte`, formules en LaTeX) : texte,
 * titres et replis sont dans le HTML, lisibles sans JavaScript par les robots
 * et les agents IA. Ici, dans le navigateur, l'import différé de `htmlCopie`
 * (unified, KaTeX) redessine la copie avec les formules et relève le sommaire :
 * aucun import statique de ce composant ne doit le tirer dans le chunk initial.
 * KaTeX ne tourne pas sur le serveur : trop lent pour l'instance Render.
 *
 * `sommaire` (corrigés) : `SommaireCopie` saute aux titres déjà ancrés
 * (`id`), relevés par `rendreCopie` sur la copie rendue.
 *
 * Corrigé guidé (`guide`) : indications et solutions arrivent repliées
 * (`<details>`, `alertesCorrige.ts`) ; un bouton les déplie ou replie toutes.
 * Un lien `#ancre` vers un titre replié ouvre ses `<details>` parents.
 */
export function CopieViewer({
  contenu,
  htmlServeur,
  sommaire: avecSommaire = false,
  guide = false,
}: {
  contenu: string;
  /** HTML servi par le serveur (`rendreTexte`), affiché jusqu'au rendu KaTeX. */
  htmlServeur: string;
  /** Corrigé : sommaire des titres. */
  sommaire?: boolean;
  /** Corrigé guidé : replis et bouton « Tout déplier ». */
  guide?: boolean;
}) {
  const [html, setHtml] = useState(htmlServeur);
  const [sommaire, setSommaire] = useState<EntreeSommaire[]>([]);
  const [nbReplis, setNbReplis] = useState(0);
  const [toutOuvert, setToutOuvert] = useState(false);
  const idArticle = useId();
  const articleRef = useRef<HTMLElement>(null);

  useEffect(() => {
    let ignore = false;
    import("@/lib/htmlCopie").then(({ rendreCopie }) => {
      const rendu = rendreCopie(contenu, { guide });
      if (ignore) return;
      setHtml(rendu.html);
      setSommaire(avecSommaire ? rendu.sommaire : []);
    });
    return () => {
      ignore = true;
    };
  }, [contenu, avecSommaire, guide]);

  // Après le rendu KaTeX seulement : il remplace le HTML servi, replis compris.
  useEffect(() => {
    if (html === htmlServeur) return;
    const id = decodeURIComponent(window.location.hash.replace(/^#/, ""));
    if (!id) return;
    const vise = document.getElementById(id);
    if (!vise) return;
    deplierVers(vise);
    vise.scrollIntoView({ block: "center" });
  }, [html, htmlServeur]);

  // Le libellé du bouton suit les ouvertures faites une à une (événement `toggle`).
  useEffect(() => {
    const article = articleRef.current;
    if (!article || !guide) return;
    const lire = () => {
      const tous = replisDe(article);
      setNbReplis(tous.length);
      setToutOuvert(tous.length > 0 && tous.every((d) => d.open));
    };
    lire();
    article.addEventListener("toggle", lire, true);
    return () => article.removeEventListener("toggle", lire, true);
  }, [html, guide]);

  const basculerTout = () => {
    const ouvrir = !toutOuvert;
    for (const d of replisDe(articleRef.current)) d.open = ouvrir;
    setToutOuvert(ouvrir);
  };

  return (
    <>
      {sommaire.length > 0 ? <SommaireCopie entrees={sommaire} articleRef={articleRef} /> : null}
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
        className="copie-prose text-[1rem] text-encre"
        dangerouslySetInnerHTML={{ __html: html }}
      />
    </>
  );
}
