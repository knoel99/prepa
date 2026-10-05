"use client";

import { useActionState } from "react";

import {
  annulerValidation,
  validerCorrige,
  type EtatValidation,
} from "@/app/epreuves/[slug]/actionsValidation";
import { TEXTE_BADGE_VALIDATION, lignesValidation } from "@/lib/validationCorrige";
import type { CopieDetail } from "@/lib/types";

const vide: EtatValidation = {};

export function PanneauValidation({
  slug,
  copies,
  role,
}: {
  slug: string;
  copies: Pick<CopieDetail, "id" | "avec_rapport_jury" | "validation">[];
  role: string | null;
}) {
  const lignes = lignesValidation(copies, role);
  if (lignes.length === 0) return null;
  return (
    <ul className="mt-3 flex flex-col gap-2" aria-label="Validation des corrigés">
      {lignes.map((ligne, index) => (
        <li key={ligne.id} className="flex flex-wrap items-center gap-2">
          {lignes.length > 1 ? (
            <span className="text-[12px] text-[#737373]">Corrigé {index + 1}</span>
          ) : null}
          {ligne.badge ? (
            <span className="inline-flex items-center rounded-full border border-[#1a1a1a] px-2 py-0.5 text-[11px] font-medium tracking-wide">
              {TEXTE_BADGE_VALIDATION}
            </span>
          ) : null}
          {ligne.action === "valider" ? (
            <Formulaire
              action={validerCorrige.bind(null, slug, ligne.id)}
              libelle="Valider ce corrigé"
            />
          ) : null}
          {ligne.action === "annuler" ? (
            <Formulaire
              action={annulerValidation.bind(null, slug, ligne.id)}
              libelle="Annuler la validation"
            />
          ) : null}
        </li>
      ))}
    </ul>
  );
}

function Formulaire({
  action,
  libelle,
}: {
  action: (etat: EtatValidation, form: FormData) => Promise<EtatValidation>;
  libelle: string;
}) {
  const [etat, envoyer, enCours] = useActionState(action, vide);
  return (
    <form action={envoyer} className="flex flex-wrap items-center gap-2">
      <button className="btn" type="submit" disabled={enCours}>
        {libelle}
      </button>
      {etat.erreur ? (
        <p className="text-[12px] text-[#6b2d2d]" role="alert">
          {etat.erreur}
        </p>
      ) : null}
    </form>
  );
}
