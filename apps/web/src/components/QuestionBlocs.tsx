"use client";

import Link from "next/link";
import { useActionState, useEffect, useId, useRef, useState, type RefObject } from "react";
import { createPortal } from "react-dom";

import { creerFil, type EtatDiscussion } from "@/app/epreuves/[slug]/actionsDiscussions";
import { ancreDeLaSelection, libelleBlocs, type RepereBloc } from "@/lib/questionBlocs";
import { EVENEMENT_SELECTION_BLOCS, blocsSelectionnes, type DetailSelectionBlocs } from "@/lib/selectionBlocs";

/**
 * Barre de question sur les blocs sélectionnés (issue #88).
 *
 * Note pour #86 et #87 : ajouter l'action ici, à côté de « Poser une
 * question ». Les ids viennent de `bellecopie:selection-blocs`
 * (`detail.ids`, ordre du document). Ne pas relire l'URL : la sélection
 * n'y est pas. Le fil créé porte ces ids dans `blocs`, et `ancre_question`
 * si un titre précède le premier bloc.
 */

const vide: EtatDiscussion = {};

const CHAMP =
  "w-full rounded-md border border-[#e0e0e0] bg-white px-2.5 py-1.5 text-[13px] focus:border-[#0a0a0a] focus:outline-none";

function reperes(article: ParentNode): RepereBloc[] {
  return [...article.querySelectorAll("[data-bloc]")].map((el) => ({
    id: el.getAttribute("data-bloc") ?? "",
    ancre: el.getAttribute("data-ancre"),
  }));
}

export function QuestionBlocs({
  articleRef,
  slug,
  connecte,
  pret,
}: {
  articleRef: RefObject<HTMLElement | null>;
  slug: string;
  connecte: boolean;
  /** HTML de la copie : la sélection repart à zéro quand il change. */
  pret: string | null;
}) {
  const [ids, setIds] = useState<string[]>([]);
  const [ancre, setAncre] = useState<string | null>(null);
  const [ouvert, setOuvert] = useState(false);
  const titreRef = useRef<HTMLInputElement>(null);
  const titreId = useId();
  const corpsId = useId();
  const [etat, action, enCours] = useActionState(creerFil.bind(null, slug), vide);

  useEffect(() => {
    const article = articleRef.current;
    if (!article || pret === null) return;
    const lire = (evenement: Event) => {
      const detail = (evenement as CustomEvent<DetailSelectionBlocs>).detail;
      const suivants = detail?.ids ? [...detail.ids] : blocsSelectionnes(article);
      setIds(suivants);
      setAncre(ancreDeLaSelection(reperes(article), suivants));
      if (suivants.length === 0) setOuvert(false);
    };
    article.addEventListener(EVENEMENT_SELECTION_BLOCS, lire);
    return () => article.removeEventListener(EVENEMENT_SELECTION_BLOCS, lire);
  }, [articleRef, pret]);

  useEffect(() => {
    if (ouvert) titreRef.current?.focus();
  }, [ouvert]);

  if (ids.length === 0) return null;

  const libelle = libelleBlocs(ids);
  const plusieurs = ids.length > 1;
  const barre = (
      <div className="question-bloc" role="region" aria-label="Question sur les blocs sélectionnés">
        <div className="question-bloc__cadre">
          <div className="question-bloc__ligne">
            <p className="question-bloc__resume">
              <span className="question-bloc__compte">
                {ids.length === 1 ? "1 bloc sélectionné" : `${ids.length} blocs sélectionnés`}
              </span>
              <span className="question-bloc__meta">{libelle}</span>
            </p>
            {connecte && !ouvert ? (
              <button
                type="button"
                className="capsule question-bloc__action"
                aria-expanded={false}
                onClick={() => setOuvert(true)}
              >
                Poser une question
              </button>
            ) : null}
          </div>

          {connecte && ouvert ? (
            <form action={action} className="question-bloc__form" aria-label="Question sur la sélection">
              <input type="hidden" name="blocs" value={ids.join(" ")} />
              {ancre ? <input type="hidden" name="ancre_question" value={ancre} /> : null}
              <label className="question-bloc__champ" htmlFor={titreId}>
                <span>Titre</span>
                <input
                  ref={titreRef}
                  id={titreId}
                  name="titre"
                  type="text"
                  required
                  minLength={3}
                  maxLength={200}
                  placeholder={plusieurs ? "Pourquoi ces étapes ?" : "Pourquoi cette étape ?"}
                  defaultValue={etat.saisie?.titre ?? ""}
                  className={CHAMP}
                />
              </label>
              <label className="question-bloc__champ" htmlFor={corpsId}>
                <span>Question</span>
                <textarea
                  id={corpsId}
                  name="corps"
                  required
                  maxLength={10000}
                  rows={4}
                  placeholder="Ce qui bloque dans le déroulé."
                  defaultValue={etat.saisie?.corps ?? ""}
                  className={CHAMP}
                />
              </label>
              {etat.erreur ? (
                <p className="question-bloc__erreur" role="alert">
                  {etat.erreur}
                </p>
              ) : null}
              <div className="question-bloc__actions">
                <button type="submit" className="capsule question-bloc__action" disabled={enCours}>
                  {enCours ? "Publication…" : "Publier la question"}
                </button>
                <button
                  type="button"
                  className="question-bloc__annuler"
                  onClick={() => setOuvert(false)}
                >
                  Annuler
                </button>
              </div>
            </form>
          ) : null}

          {!connecte ? (
            <p className="question-bloc__invite">
              <Link href="/compte/connexion">Connectez-vous</Link>
              {" ou "}
              <Link href="/compte/inscription">créez un compte</Link>
              {" pour poser une question sur "}
              {plusieurs ? "ces blocs" : "ce bloc"}. La lecture reste ouverte.
            </p>
          ) : null}
        </div>
      </div>
  );

  return (
    <>
      <div className={ouvert ? "question-bloc-reserve question-bloc-reserve--ouverte" : "question-bloc-reserve"} />
      {createPortal(barre, document.body)}
    </>
  );
}
