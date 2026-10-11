"use client";

import { useActionState } from "react";

import { demanderAide, type EtatAide } from "@/app/epreuves/[slug]/actionsAide";
import type { CibleAide } from "@/lib/aide";

const vide: EtatAide = {};

export function DemandeAide({
  slug,
  cible,
  active,
  connecte,
}: {
  slug: string;
  cible: CibleAide;
  active: boolean;
  connecte: boolean;
}) {
  const [etat, action, enCours] = useActionState(demanderAide.bind(null, slug, cible), vide);
  const ensuite = `/epreuves/${slug}?doc=${cible === "question" ? "sujet" : "copie"}`;
  const titre = cible === "question" ? "Aide sur une question" : "Aide sur le corrigé";

  return (
    <section className="mt-8 max-w-lg" aria-labelledby={`aide-${cible}`}>
      <h2 id={`aide-${cible}`} className="titre-section">
        {titre}
      </h2>
      {!connecte ? (
        <p className="mt-3 text-sm text-gris">
          <a className="lien" href={`/compte/connexion?ensuite=${encodeURIComponent(ensuite)}`}>
            Connectez-vous
          </a>{" "}
          pour demander une explication.
        </p>
      ) : !active ? (
        <p className="mt-3 text-sm text-gris">
          L&apos;aide par modèle gratuit n&apos;est pas activée sur ce serveur.
        </p>
      ) : (
        <form action={action} className="mt-3 flex flex-col gap-3">
          <label className="flex flex-col gap-1 text-sm" htmlFor={`ancre-${cible}`}>
            <span className="text-gris">Question (facultatif)</span>
            <input
              id={`ancre-${cible}`}
              name="ancre"
              type="text"
              inputMode="text"
              maxLength={3}
              placeholder="2a"
              className="champ"
              autoComplete="off"
            />
          </label>
          <label className="flex flex-col gap-1 text-sm" htmlFor={`demande-${cible}`}>
            <span className="text-gris">Votre question</span>
            <textarea
              id={`demande-${cible}`}
              name="demande"
              required
              maxLength={2000}
              rows={4}
              className="champ"
              placeholder="Je ne vois pas pourquoi ce passage est vrai."
            />
          </label>
          {etat.erreur ? (
            <p className="text-sm text-danger" role="alert">
              {etat.erreur}
            </p>
          ) : null}
          <button className="capsule w-fit" type="submit" disabled={enCours}>
            {enCours ? "Explication…" : "Demander une explication"}
          </button>
        </form>
      )}
      {etat.reponse ? (
        <div className="surface feuille mt-4" role="status">
          <p className="whitespace-pre-wrap text-sm leading-relaxed">{etat.reponse}</p>
          <p className="mt-3 text-xs text-gris">Modèle {etat.modele}</p>
        </div>
      ) : null}
    </section>
  );
}
