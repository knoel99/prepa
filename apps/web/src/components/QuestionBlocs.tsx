"use client";

import Link from "next/link";
import { useActionState, useEffect, useId, useRef, useState, type KeyboardEvent, type RefObject } from "react";
import { createPortal } from "react-dom";

import {
  creerFil,
  demanderRedaction,
  soumettreModification,
  soumettreRedaction,
  type EtatDiscussion,
} from "@/app/epreuves/[slug]/actionsDiscussions";
import { contenuDesBlocs, type LignesBloc } from "@/lib/editionHumaine";
import { ancreDeLaSelection, libelleBlocs, type RepereBloc } from "@/lib/questionBlocs";
import { type EtatRedaction } from "@/lib/redactionIa";
import {
  ATTRIBUT_BARRE_SELECTION,
  EVENEMENT_SELECTION_BLOCS,
  EVENEMENT_VIDER_SELECTION,
  blocsSelectionnes,
  type DetailSelectionBlocs,
} from "@/lib/selectionBlocs";

/**
 * Barre des blocs sélectionnés.
 *
 * #88 — « Poser une question » ouvre un fil. Les ids partent dans
 * `DiscussionThread.blocs`, et `ancre_question` si un titre précède.
 * #86 — « Modifier » : la personne rédige le contenu et le soumet.
 * #87 — « Demander à l'IA » : troisième panneau, un chat écrit.
 * L'IA répond dans le chat, ou la personne rédige le bloc. Ni fil,
 * ni `ancre_question`, ni réécriture du Markdown source. Pas de badge.
 */

const vide: EtatDiscussion = {};
const videRedaction: EtatRedaction = {};

const CHAMP =
  "champ";

type Panneau = "question" | "humain" | "ia" | null;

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
  const demandeRef = useRef<HTMLTextAreaElement>(null);
  const titreId = useId();
  const corpsId = useId();
  const contenuId = useId();
  const demandeId = useId();
  const blocId = useId();
  const [etat, action, enCours] = useActionState(creerFil.bind(null, slug), vide);
  const [etatHumain, actionHumain, humainEnCours] = useActionState(soumettreModification.bind(null, slug), vide);
  const [etatIa, actionIa, iaEnCours] = useActionState(demanderRedaction.bind(null, slug), videRedaction);
  const [etatDepot, actionDepot, depotEnCours] = useActionState(
    soumettreRedaction.bind(null, slug),
    videRedaction,
  );
  const cleIds = ids.join(" ");
  const clePrecedente = useRef(cleIds);
  const humainEnCoursAvant = useRef(false);
  const depotEnCoursAvant = useRef(false);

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
    if (panneau === "ia") demandeRef.current?.focus();
  }, [panneau]);

  useEffect(() => {
    if (humainEnCoursAvant.current && !humainEnCours && etatHumain.info) setPanneau(null);
    humainEnCoursAvant.current = humainEnCours;
  }, [humainEnCours, etatHumain.info]);

  useEffect(() => {
    if (depotEnCoursAvant.current && !depotEnCours && etatDepot.info) setPanneau(null);
    depotEnCoursAvant.current = depotEnCours;
  }, [depotEnCours, etatDepot.info]);

  if (ids.length === 0) return null;

  const aligné = etatIa.session === cleIds ? etatIa : undefined;
  const fil = aligné?.messages ?? [];
  const redactionId = aligné?.redactionId;
  const proposition = aligné?.brouillon ?? "";
  const dernierIa = [...fil].reverse().find((message) => message.role === "ia");

  const libelle = libelleBlocs(ids);
  const plusieurs = ids.length > 1;
  const ouvrirHumain = () => {
    const article = articleRef.current;
    setOrigine(article ? contenuDesBlocs(markdown, lignesDesBlocs(article), ids) : "");
    setPanneau("humain");
  };
  const ouvrirIa = () => {
    const article = articleRef.current;
    setOrigine(article ? contenuDesBlocs(markdown, lignesDesBlocs(article), ids) : "");
    setPanneau("ia");
  };
  const occupe = iaEnCours || depotEnCours;
  /** Désélectionne tout : la barre disparaît, le foyer revient à la copie. */
  const fermer = () => {
    const article = articleRef.current;
    if (!article) return;
    article.dispatchEvent(new CustomEvent(EVENEMENT_VIDER_SELECTION));
    article.querySelector<HTMLElement>('[data-bloc][tabindex="0"]')?.focus({ preventScroll: true });
  };
  const surTouche = (event: KeyboardEvent<HTMLDivElement>) => {
    if (event.key !== "Escape") return;
    // Échap ferme d'abord le panneau ouvert, puis, au second appui, la barre.
    event.preventDefault();
    if (panneau !== null) setPanneau(null);
    else fermer();
  };
  const barre = (
      <div
        className={panneau === "ia" ? "question-bloc question-bloc--chat" : "question-bloc"}
        role="region"
        aria-label="Actions sur les blocs sélectionnés"
        {...{ [ATTRIBUT_BARRE_SELECTION]: "" }}
        onKeyDown={surTouche}
      >
        <div className="question-bloc__cadre">
          <div className="question-bloc__ligne">
            <p className="question-bloc__resume">
              <span className="question-bloc__compte">
                {ids.length === 1 ? "1 bloc sélectionné" : `${ids.length} blocs sélectionnés`}
              </span>
              <span className="question-bloc__meta">{libelle}</span>
            </p>
            <button
              type="button"
              className="question-bloc__fermer"
              onClick={fermer}
              aria-label="Fermer et désélectionner"
              title="Fermer (Échap)"
            >
              <span aria-hidden="true">×</span>
            </button>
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
                <button type="button" className="capsule question-bloc__action" onClick={ouvrirIa}>
                  Demander à l’IA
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

          {connecte && panneau === "ia" ? (
            <div className="question-bloc__form" aria-label="Chat de rédaction">
              <p className="question-bloc__aide">
                Vous demandez par écrit. La réponse s’écrit dans ce chat et remplit le bloc. Vous
                pouvez aussi le rédiger vous-même. La copie source reste en place.
              </p>
              <div
                role="log"
                aria-live="polite"
                aria-relevant="additions"
                aria-label="Messages du chat"
                className="question-bloc__fil"
              >
                {fil.map((message) => (
                  <p
                    key={message.id}
                    className={
                      message.role === "ia"
                        ? "question-bloc__bulle question-bloc__bulle--ia"
                        : "question-bloc__bulle"
                    }
                  >
                    <span className="question-bloc__role">
                      {message.role === "ia" ? "IA" : "Vous"}
                    </span>
                    {message.corps}
                  </p>
                ))}
              </div>
              <form action={actionIa} className="question-bloc__form" aria-label="Demande écrite">
                <input type="hidden" name="blocs" value={ids.join(" ")} />
                <input type="hidden" name="origine" value={origine} />
                <input type="hidden" name="session" value={cleIds} />
                {redactionId ? (
                  <input type="hidden" name="redaction_id" value={String(redactionId)} />
                ) : null}
                <label className="question-bloc__champ" htmlFor={demandeId}>
                  <span>Demande</span>
                  <textarea
                    key={`${cleIds}:${fil.length}`}
                    ref={demandeRef}
                    id={demandeId}
                    name="demande"
                    required
                    rows={3}
                    maxLength={10000}
                    placeholder={plusieurs ? "Rédigez ces étapes." : "Rédigez cette étape."}
                    defaultValue={aligné?.erreur ? (aligné.saisie?.demande ?? "") : ""}
                    className={CHAMP}
                  />
                </label>
                {aligné?.erreur ? (
                  <p className="question-bloc__erreur" role="alert">
                    {aligné?.erreur}
                  </p>
                ) : null}
                <div className="question-bloc__actions">
                  <button type="submit" className="capsule question-bloc__action" disabled={occupe}>
                    {iaEnCours ? "Envoi…" : "Envoyer"}
                  </button>
                </div>
              </form>
              <form action={actionDepot} className="question-bloc__form" aria-label="Texte du bloc">
                <input type="hidden" name="blocs" value={ids.join(" ")} />
                <input type="hidden" name="origine" value={origine} />
                <input type="hidden" name="session" value={cleIds} />
                {redactionId ? (
                  <input type="hidden" name="redaction_id" value={String(redactionId)} />
                ) : null}
                <label className="question-bloc__champ" htmlFor={blocId}>
                  <span>Bloc</span>
                  <textarea
                    key={`${cleIds}:${dernierIa?.id ?? "origine"}`}
                    id={blocId}
                    name="contenu"
                    required
                    rows={6}
                    spellCheck={false}
                    defaultValue={proposition || origine}
                    className={`${CHAMP} question-bloc__contenu`}
                  />
                </label>
                {etatDepot.session === cleIds && etatDepot.erreur ? (
                  <p className="question-bloc__erreur" role="alert">
                    {etatDepot.erreur}
                  </p>
                ) : null}
                <div className="question-bloc__actions">
                  <button type="submit" className="capsule question-bloc__action" disabled={occupe}>
                    {depotEnCours ? "Envoi…" : "Soumettre la rédaction"}
                  </button>
                  <button type="button" className="question-bloc__annuler" onClick={() => setPanneau(null)}>
                    Annuler
                  </button>
                </div>
              </form>
            </div>
          ) : null}

          {connecte && panneau === null && etatHumain.info ? (
            <p className="question-bloc__info" role="status">
              {etatHumain.info}
            </p>
          ) : null}
          {connecte && panneau === null && etatDepot.info ? (
            <p className="question-bloc__info" role="status">
              {etatDepot.info}
            </p>
          ) : null}

          {!connecte ? (
            <p className="question-bloc__invite">
              <Link href="/compte/connexion">Connectez-vous</Link>
              {" ou "}
              <Link href="/compte/inscription">créez un compte</Link>
              {" pour poser une question, modifier ou demander une rédaction sur "}
              {plusieurs ? "ces blocs" : "ce bloc"}. La lecture reste ouverte.
            </p>
          ) : null}
        </div>
      </div>
  );

  return (
    <>
      <div
        className={
          panneau === "ia"
            ? "question-bloc-reserve question-bloc-reserve--chat"
            : panneau
              ? "question-bloc-reserve question-bloc-reserve--ouverte"
              : "question-bloc-reserve"
        }
      />
      {createPortal(barre, document.body)}
    </>
  );
}
