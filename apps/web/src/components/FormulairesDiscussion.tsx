"use client";

import { useActionState } from "react";

import {
  creerFil,
  repondre,
  signalerMessage,
  supprimerFil,
  supprimerMessage,
  type EtatDiscussion,
} from "@/app/epreuves/[slug]/actionsDiscussions";
import { CORPS_MAX, TITRE_MAX, TITRE_MIN } from "@/lib/discussions";

const vide: EtatDiscussion = {};

const CHAMP =
  "w-full rounded-md border border-[#e0e0e0] bg-white px-2.5 py-1.5 text-[13px] focus:border-[#0a0a0a] focus:outline-none";

function Retour({ etat }: { etat: EtatDiscussion }) {
  if (etat.erreur) {
    return (
      <p className="text-[12px] text-[#6b2d2d]" role="alert">
        {etat.erreur}
      </p>
    );
  }
  if (etat.info) {
    return (
      <p className="text-[12px] text-[#168a49]" role="status">
        {etat.info}
      </p>
    );
  }
  return null;
}

export function FormulaireNouveauFil({
  slug,
  ancreQuestion = null,
}: {
  slug: string;
  ancreQuestion?: string | null;
}) {
  const [etat, action, enCours] = useActionState(creerFil.bind(null, slug), vide);
  const ancre = etat.saisie?.ancre_question ?? ancreQuestion ?? "";
  return (
    <form action={action} className="mt-4 flex flex-col gap-2" aria-label="Nouveau fil">
      {ancre ? <input type="hidden" name="ancre_question" value={ancre} /> : null}
      <label className="flex flex-col gap-1" htmlFor="fil-titre">
        <span className="text-[12px] text-[#737373]">Titre</span>
        <input
          id="fil-titre"
          name="titre"
          type="text"
          required
          minLength={TITRE_MIN}
          maxLength={TITRE_MAX}
          placeholder="Question 3 : pourquoi la série converge-t-elle ?"
          defaultValue={etat.saisie?.titre ?? ""}
          className={CHAMP}
        />
      </label>
      <label className="flex flex-col gap-1" htmlFor="fil-corps">
        <span className="text-[12px] text-[#737373]">Premier message</span>
        <textarea
          id="fil-corps"
          name="corps"
          required
          maxLength={CORPS_MAX}
          rows={4}
          defaultValue={etat.saisie?.corps ?? ""}
          className={CHAMP}
        />
      </label>
      <Retour etat={etat} />
      <button type="submit" className="capsule w-fit" disabled={enCours}>
        {enCours ? "Publication…" : "Ouvrir le fil"}
      </button>
    </form>
  );
}

export function FormulaireReponse({ slug, fil }: { slug: string; fil: number }) {
  const [etat, action, enCours] = useActionState(repondre.bind(null, slug, fil), vide);
  return (
    <form action={action} className="mt-4 flex flex-col gap-2" aria-label="Répondre">
      <label className="flex flex-col gap-1" htmlFor="reponse-corps">
        <span className="text-[12px] text-[#737373]">Votre réponse</span>
        <textarea
          id="reponse-corps"
          name="corps"
          required
          maxLength={CORPS_MAX}
          rows={3}
          defaultValue={etat.saisie?.corps ?? ""}
          className={CHAMP}
        />
      </label>
      <Retour etat={etat} />
      <button type="submit" className="capsule w-fit" disabled={enCours}>
        {enCours ? "Envoi…" : "Répondre"}
      </button>
    </form>
  );
}

const LIEN_ACTION =
  "cursor-pointer border-0 bg-transparent p-0 text-[12px] text-[#737373] underline decoration-[#e0e0e0] underline-offset-2 hover:text-[#0a0a0a] hover:decoration-[#0a0a0a] disabled:opacity-50";

function BoutonAction({
  action,
  libelle,
  confirmation,
}: {
  action: (etat: EtatDiscussion) => Promise<EtatDiscussion>;
  libelle: string;
  confirmation?: string;
}) {
  const [etat, agir, enCours] = useActionState(action, vide);
  return (
    <form
      action={agir}
      className="inline-flex items-baseline gap-2"
      onSubmit={(evenement) => {
        if (confirmation && !window.confirm(confirmation)) evenement.preventDefault();
      }}
    >
      <button type="submit" className={LIEN_ACTION} disabled={enCours}>
        {libelle}
      </button>
      <Retour etat={etat} />
    </form>
  );
}

export function SupprimerMessage({
  slug,
  fil,
  message,
}: {
  slug: string;
  fil: number;
  message: number;
}) {
  return (
    <BoutonAction
      action={supprimerMessage.bind(null, slug, fil, message)}
      libelle="Supprimer"
      confirmation="Supprimer ce message ?"
    />
  );
}

export function SupprimerFil({ slug, fil }: { slug: string; fil: number }) {
  return (
    <BoutonAction
      action={supprimerFil.bind(null, slug, fil)}
      libelle="Supprimer le fil"
      confirmation="Supprimer ce fil et masquer tous ses messages ?"
    />
  );
}

export function SignalerMessage({
  slug,
  fil,
  message,
}: {
  slug: string;
  fil: number;
  message: number;
}) {
  return (
    <BoutonAction action={signalerMessage.bind(null, slug, fil, message)} libelle="Signaler" />
  );
}
