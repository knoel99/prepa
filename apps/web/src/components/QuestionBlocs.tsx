"use client";

import Link from "next/link";
import { useActionState, useEffect, useId, useRef, useState, type RefObject } from "react";
import { createPortal } from "react-dom";

import { creerFil, soumettreModification, type EtatDiscussion } from "@/app/epreuves/[slug]/actionsDiscussions";
import { contenuDesBlocs, type LignesBloc } from "@/lib/editionHumaine";
import { ancreDeLaSelection, libelleBlocs, type RepereBloc } from "@/lib/questionBlocs";
import { EVENEMENT_SELECTION_BLOCS, blocsSelectionnes, type DetailSelectionBlocs } from "@/lib/selectionBlocs";

/**
 * Barre des blocs sélectionnés.
 *
 * #88 — « Poser une question » ouvre un fil. Les ids partent dans
 * `DiscussionThread.blocs`, et `ancre_question` si un titre précède.
 * #86 — « Modifier » : la personne rédige le contenu et le soumet.
 * Ce n'est pas un fil, et la copie d'origine n'est pas réécrite.
 *
 * Note pour #87 : ajouter l'action ici, à côté de « Poser une question »
 * et « Modifier ». Les ids viennent de `bellecopie:selection-blocs`
 * (`detail.ids`, ordre du document). Ne pas relire l'URL. Ne pas écrire
 * `DiscussionThread.blocs` ni `ancre_question`. Ne pas réécrire le
 * Markdown source : un chat de rédaction serait un troisième panneau.
 */

const vide: EtatDiscussion = {};

const CHAMP =
  "w-full rounded-md border border-[#e0e0e0] bg-white px-2.5 py-1.5 text-[13px] focus:border-[#0a0a0a] focus:outline-none";

type Panneau = "question" | "humain" | null;

function reperes(article: ParentNode): RepereBloc[] {
  return [...article.querySelectorAll("[data-bloc]")].map((el) => ({
    id: el.getAttribute("data-bloc") ?? "",
    ancre: el.getAttribute("data-ancre"),
  }));
}

function lignesDesBlocs(article: ParentNode): LignesBloc[] {
  return [...article.querySelectorAll("[data-bloc]")].map((el) => {
    const fin = el.getAttribute("data-ligne-fin");
    return {
      id: el.getAttribute("data-bloc") ?? "",
      ligne: Number(el.getAttribute("data-ligne")),
      ligneFin: fin == null ? null : Number(fin),
    };
  });
}

export function QuestionBlocs({
  articleRef,
  slug,
  markdown,
  connecte,
  pret,
}: {
  articleRef: RefObject<HTMLElement | null>;
  slug: string;
  /** Markdown d'origine : le mode humain en reprend les lignes choisies. */
  markdown: string;
  connecte: boolean;
  /** HTML de la copie : la sélection repart à zéro quand il change. */
  pret: string | null;
}) {
  const [ids, setIds] = useState<string[]>([]);
  const [ancre, setAncre] = useState<string | null>(null);
  const [panneau, setPanneau] = useState<Panneau>(null);
  const [origine, setOrigine] = useState("");
  const titreRef = useRef<HTMLInputElement>(null);
  const contenuRef = useRef<HTMLTextAreaElement>(null);
  const titreId = useId();
  const corpsId = useId();
  const contenuId = useId();
  const [etat, action, enCours] = useActionState(creerFil.bind(null, slug), vide);
  const [etatHumain, actionHumain, humainEnCours] = useActionState(soumettreModification.bind(null, slug), vide);
  const cleIds = ids.join(" ");
  const clePrecedente = useRef(cleIds);
  const humainEnCoursAvant = useRef(false);

  useEffect(() => {
    const article = articleRef.current;
    if (!article || pret === null) return;
    const lire = (evenement: Event) => {
      const detail = (evenement as CustomEvent<DetailSelectionBlocs>).detail;
      const suivants = detail?.ids ? [...detail.ids] : blocsSelectionnes(article);
      setIds(suivants);
      setAncre(ancreDeLaSelection(reperes(article), suivants));
      if (suivants.length === 0) setPanneau(null);
    };
    article.addEventListener(EVENEMENT_SELECTION_BLOCS, lire);
    return () => article.removeEventListener(EVENEMENT_SELECTION_BLOCS, lire);
  }, [articleRef, pret]);

  useEffect(() => {
    if (clePrecedente.current === cleIds) return;
    clePrecedente.current = cleIds;
    setPanneau(null);
  }, [cleIds]);

  useEffect(() => {
    if (panneau === "question") titreRef.current?.focus();
    if (panneau === "humain") contenuRef.current?.focus();
  }, [panneau]);

  useEffect(() => {
    if (humainEnCoursAvant.current && !humainEnCours && etatHumain.info) setPanneau(null);
    humainEnCoursAvant.current = humainEnCours;
  }, [humainEnCours, etatHumain.info]);

  if (ids.length === 0) return null;

  const libelle = libelleBlocs(ids);
  const plusieurs = ids.length > 1;
  const ouvrirHumain = () => {
    const article = articleRef.current;
    setOrigine(article ? contenuDesBlocs(markdown, lignesDesBlocs(article), ids) : "");
    setPanneau("humain");
  };
  const barre = (
      <div className="question-bloc" role="region" aria-label="Actions sur les blocs sélectionnés">
        <div className="question-bloc__cadre">
          <div className="question-bloc__ligne">
            <p className="question-bloc__resume">
              <span className="question-bloc__compte">
                {ids.length === 1 ? "1 bloc sélectionné" : `${ids.length} blocs sélectionnés`}
              </span>
              <span className="question-bloc__meta">{libelle}</span>
            </p>
            {connecte && panneau === null ? (
              <div className="question-bloc__boutons">
                <button
                  type="button"
                  className="capsule question-bloc__action"
                  onClick={() => setPanneau("question")}
                >
                  Poser une question
                </button>
                <button
                  type="button"
                  className="capsule question-bloc__action"
                  onClick={ouvrirHumain}
                >
                  Modifier
                </button>
              </div>
            ) : null}
          </div>

          {connecte && panneau === "question" ? (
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
                  onClick={() => setPanneau(null)}
                >
                  Annuler
                </button>
              </div>
            </form>
          ) : null}

          {connecte && panneau === "humain" ? (
            <form action={actionHumain} className="question-bloc__form" aria-label="Modification des blocs sélectionnés">
              <input type="hidden" name="blocs" value={ids.join(" ")} />
              <input type="hidden" name="origine" value={origine} />
              <p className="question-bloc__aide">
                Vous rédigez vous-même. La copie source reste en place.
              </p>
              <label className="question-bloc__champ" htmlFor={contenuId}>
                <span>Contenu</span>
                <textarea
                  ref={contenuRef}
                  id={contenuId}
                  name="contenu"
                  required
                  rows={6}
                  spellCheck={false}
                  defaultValue={etatHumain.saisie?.contenu ?? origine}
                  className={`${CHAMP} question-bloc__contenu`}
                />
              </label>
              {etatHumain.erreur ? (
                <p className="question-bloc__erreur" role="alert">
                  {etatHumain.erreur}
                </p>
              ) : null}
              <div className="question-bloc__actions">
                <button type="submit" className="capsule question-bloc__action" disabled={humainEnCours}>
                  {humainEnCours ? "Envoi…" : "Soumettre la modification"}
                </button>
                <button
                  type="button"
                  className="question-bloc__annuler"
                  onClick={() => setPanneau(null)}
                >
                  Annuler
                </button>
              </div>
            </form>
          ) : null}

          {connecte && panneau === null && etatHumain.info ? (
            <p className="question-bloc__info" role="status">
              {etatHumain.info}
            </p>
          ) : null}

          {!connecte ? (
            <p className="question-bloc__invite">
              <Link href="/compte/connexion">Connectez-vous</Link>
              {" ou "}
              <Link href="/compte/inscription">créez un compte</Link>
              {" pour poser une question ou modifier "}
              {plusieurs ? "ces blocs" : "ce bloc"}. La lecture reste ouverte.
            </p>
          ) : null}
        </div>
      </div>
  );

  return (
    <>
      <div className={panneau ? "question-bloc-reserve question-bloc-reserve--ouverte" : "question-bloc-reserve"} />
      {createPortal(barre, document.body)}
    </>
  );
}
