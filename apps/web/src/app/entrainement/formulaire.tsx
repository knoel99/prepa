"use client";

import { useActionState } from "react";

import { ANNEES, EPREUVES } from "@/lib/entrainement";

import { genererSujet, type EtatSujet } from "./actions";

const vide: EtatSujet = {};

export function FormulaireSujet() {
  const [etat, action, enCours] = useActionState(genererSujet, vide);
  return (
    <form action={action} className="mt-6 flex max-w-lg flex-col gap-3">
      <label className="flex flex-col gap-1 text-sm" htmlFor="epreuve">
        <span className="text-gris">Épreuve</span>
        <select
          id="epreuve"
          name="epreuve"
          defaultValue="A"
          className="champ"
        >
          {EPREUVES.map((ligne) => (
            <option key={ligne.valeur} value={ligne.valeur}>
              {ligne.libelle}
            </option>
          ))}
        </select>
      </label>
      <label className="flex flex-col gap-1 text-sm" htmlFor="annee">
        <span className="text-gris">Session de style</span>
        <select
          id="annee"
          name="annee"
          defaultValue="2026"
          className="champ"
        >
          {ANNEES.map((annee) => (
            <option key={annee} value={annee}>
              {annee}
            </option>
          ))}
        </select>
      </label>
      <label className="flex flex-col gap-1 text-sm" htmlFor="theme">
        <span className="text-gris">Thème (facultatif)</span>
        <input
          id="theme"
          name="theme"
          type="text"
          maxLength={200}
          placeholder="réduction des endomorphismes"
          className="champ"
        />
      </label>
      {etat.erreur ? (
        <p className="text-sm text-danger" role="alert">
          {etat.erreur}
        </p>
      ) : null}
      <button className="capsule w-fit" type="submit" disabled={enCours}>
        {enCours ? "Génération…" : "Générer un sujet"}
      </button>
    </form>
  );
}
