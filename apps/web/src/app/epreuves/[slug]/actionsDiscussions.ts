"use server";

import { refresh } from "next/cache";
import { redirect } from "next/navigation";

import {
  erreurCorps,
  erreurSaisieFil,
  hrefDiscussions,
  messageErreurApi,
  slugValide,
} from "@/lib/discussions";
import { erreurModification } from "@/lib/editionHumaine";
import { normaliserBlocs } from "@/lib/questionBlocs";
import { entetesInternes, origineApi } from "@/lib/origine";
import { poserSecretFront } from "@/lib/secretFront";
import { jetonAcces } from "@/lib/session";

/**
 * Écritures des discussions. Le navigateur n'a jamais le jeton : il reste dans
 * le cookie scellé, et ces actions le posent en `Authorization: Bearer` vers
 * Django, avec le secret du front. Django décide qui peut quoi (auteur, staff) :
 * ces actions ne font que relayer et traduire les refus.
 */

export type EtatDiscussion = {
  erreur?: string;
  info?: string;
  /** Saisie renvoyée après un refus : React vide le formulaire à chaque envoi. */
  saisie?: {
    titre?: string;
    corps?: string;
    ancre_question?: string;
    blocs?: string;
    contenu?: string;
  };
};

const NON_CONNECTE = "Connectez-vous pour écrire dans les discussions.";

function idValide(id: unknown): id is number {
  return typeof id === "number" && Number.isSafeInteger(id) && id > 0;
}

async function appeler(
  chemin: string,
  methode: "POST" | "DELETE" | "PATCH",
  corps?: unknown,
): Promise<{ ok: true; donnees: unknown } | { ok: false; erreur: string }> {
  const access = await jetonAcces();
  if (!access) return { ok: false, erreur: NON_CONNECTE };
  const entetes = entetesInternes({ Authorization: `Bearer ${access}` });
  if (corps !== undefined) entetes.set("Content-Type", "application/json");
  poserSecretFront(entetes);
  let reponse: Response;
  try {
    reponse = await fetch(`${origineApi()}/api/catalog/discussions/${chemin}`, {
      method: methode,
      headers: entetes,
      body: corps === undefined ? undefined : JSON.stringify(corps),
      cache: "no-store",
    });
  } catch {
    return { ok: false, erreur: "Les discussions n'ont pas répondu. Réessayez." };
  }
  if (reponse.ok) {
    const donnees = reponse.status === 204 ? null : await reponse.json().catch(() => null);
    return { ok: true, donnees };
  }
  if (reponse.status === 401) return { ok: false, erreur: "Session expirée : reconnectez-vous." };
  if (reponse.status === 429) {
    return { ok: false, erreur: "Trop d'écritures d'affilée : réessayez dans une minute." };
  }
  if (reponse.status === 404) return { ok: false, erreur: "Ce fil ou ce message n'existe plus." };
  const brut = await reponse.json().catch(() => null);
  return { ok: false, erreur: messageErreurApi(brut, "Action refusée.") };
}

export async function creerFil(
  slug: string,
  _etat: EtatDiscussion,
  form: FormData,
): Promise<EtatDiscussion> {
  if (!slugValide(slug)) return { erreur: "Épreuve inconnue." };
  const saisie = {
    titre: String(form.get("titre") ?? ""),
    corps: String(form.get("corps") ?? ""),
    ancre_question: String(form.get("ancre_question") ?? ""),
    blocs: String(form.get("blocs") ?? ""),
  };
  const invalide = erreurSaisieFil({
    titre: saisie.titre,
    corps: saisie.corps,
    ancreQuestion: saisie.ancre_question,
    blocs: saisie.blocs,
  });
  if (invalide) return { erreur: invalide, saisie };
  const ancre = saisie.ancre_question.trim();
  const blocs = normaliserBlocs(saisie.blocs);
  if (!blocs.ok) return { erreur: blocs.erreur, saisie };
  const resultat = await appeler(`epreuves/${encodeURIComponent(slug)}/`, "POST", {
    titre: saisie.titre.trim(),
    corps: saisie.corps.trim(),
    ...(ancre ? { ancre_question: ancre } : {}),
    ...(blocs.ids.length > 0 ? { blocs: blocs.ids } : {}),
  });
  if (!resultat.ok) return { erreur: resultat.erreur, saisie };
  const id = (resultat.donnees as { id?: unknown } | null)?.id;
  redirect(hrefDiscussions(slug, idValide(id) ? id : null));
}

/**
 * Mode humain (issue #86). Le navigateur envoie le texte rédigé et les ids
 * de `QuestionBlocs`. On ne crée pas de fil : `blocs` et `ancre_question`
 * d'une question étudiante restent intacts. Le Markdown source non plus.
 */
export async function soumettreModification(
  slug: string,
  _etat: EtatDiscussion,
  form: FormData,
): Promise<EtatDiscussion> {
  if (!slugValide(slug)) return { erreur: "Épreuve inconnue." };
  const saisie = {
    contenu: String(form.get("contenu") ?? ""),
    blocs: String(form.get("blocs") ?? ""),
  };
  const origine = String(form.get("origine") ?? "");
  const invalide = erreurModification({ ...saisie, origine });
  if (invalide) return { erreur: invalide, saisie };
  const blocs = normaliserBlocs(saisie.blocs);
  if (!blocs.ok) return { erreur: blocs.erreur, saisie };
  const resultat = await appeler(`epreuves/${encodeURIComponent(slug)}/modifications/`, "POST", {
    blocs: blocs.ids,
    contenu: saisie.contenu.trim(),
  });
  if (!resultat.ok) return { erreur: resultat.erreur, saisie };
  return { info: "Modification soumise." };
}

export async function repondre(
  slug: string,
  fil: number,
  _etat: EtatDiscussion,
  form: FormData,
): Promise<EtatDiscussion> {
  if (!slugValide(slug) || !idValide(fil)) return { erreur: "Fil inconnu." };
  const corps = String(form.get("corps") ?? "");
  const invalide = erreurCorps(corps);
  if (invalide) return { erreur: invalide, saisie: { corps } };
  const resultat = await appeler(`fils/${fil}/messages/`, "POST", { corps: corps.trim() });
  if (!resultat.ok) return { erreur: resultat.erreur, saisie: { corps } };
  // Même adresse : une redirection ne relirait pas le fil, on rafraîchit la page.
  refresh();
  return {};
}

/** Soft-delete d'un message : son auteur ou le staff (vérifié par Django). */
export async function supprimerMessage(
  slug: string,
  fil: number,
  message: number,
): Promise<EtatDiscussion> {
  if (!slugValide(slug) || !idValide(fil) || !idValide(message)) return { erreur: "Message inconnu." };
  const resultat = await appeler(`messages/${message}/`, "DELETE");
  if (!resultat.ok) return { erreur: resultat.erreur };
  refresh();
  return {};
}

/** Soft-delete d'un fil entier : son auteur ou le staff (vérifié par Django). */
export async function supprimerFil(
  slug: string,
  fil: number,
): Promise<EtatDiscussion> {
  if (!slugValide(slug) || !idValide(fil)) return { erreur: "Fil inconnu." };
  const resultat = await appeler(`fils/${fil}/`, "DELETE");
  if (!resultat.ok) return { erreur: resultat.erreur };
  redirect(hrefDiscussions(slug));
}

/** Staff seulement (vérifié par Django) : marque un message pour la modération. */
export async function signalerMessage(
  slug: string,
  fil: number,
  message: number,
): Promise<EtatDiscussion> {
  if (!slugValide(slug) || !idValide(fil) || !idValide(message)) return { erreur: "Message inconnu." };
  const resultat = await appeler(`messages/${message}/`, "PATCH", { signale: true });
  if (!resultat.ok) return { erreur: resultat.erreur };
  // Le drapeau n'apparaît pas dans la lecture publique : on le confirme ici.
  return { info: "Signalé à la modération." };
}
