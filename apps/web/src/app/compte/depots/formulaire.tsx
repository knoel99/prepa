"use client";

import { useActionState } from "react";

import { deposerCopie, type EtatDepot } from "./actions";

const vide: EtatDepot = {};

export function FormulaireDepot({
  slugInitial,
  libelleEpreuve,
}: {
  slugInitial: string;
  libelleEpreuve: string | null;
}) {
  const [etat, action, enCours] = useActionState(deposerCopie, vide);
  const slug = etat.saisie?.slug ?? slugInitial;
  const contenu = etat.saisie?.contenu ?? "";

  return (
    <form
      action={action}
      key={`${etat.erreur ?? ""}:${contenu.length}:${slug}`}
      className="mt-8 flex max-w-xl flex-col gap-4"
    >
      <label className="flex flex-col gap-1 text-sm" htmlFor="depot-epreuve">
        <span className="text-neutral-500">Épreuve</span>
        <input
          id="depot-epreuve"
          name="epreuve"
          defaultValue={slug}
          required
          autoComplete="off"
          spellCheck={false}
          className="border border-neutral-300 px-2 py-1 font-mono text-sm"
        />
      </label>
      {libelleEpreuve ? <p className="text-sm text-neutral-600">{libelleEpreuve}</p> : null}
      <p className="text-sm text-neutral-600">
        L&apos;identifiant figure dans l&apos;adresse de la fiche, par exemple{" "}
        <span className="font-mono">x-ens_mp_maths-a_2022</span>. Vous pouvez aussi partir du lien
        « Déposer ma copie » sur l&apos;épreuve.
      </p>

      <fieldset className="flex flex-col gap-2">
        <legend className="text-sm text-neutral-500">Voie de correction</legend>
        <label className="flex items-center gap-2 text-sm" htmlFor="voie-ia">
          <input id="voie-ia" type="radio" name="voie" value="ia" defaultChecked />
          IA
        </label>
        <label className="flex items-center gap-2 text-sm text-neutral-500" htmlFor="voie-expert">
          <input id="voie-expert" type="radio" name="voie" value="expert" disabled />
          Expert humain — bientôt
        </label>
        <p className="text-sm text-neutral-600">
          Un enseignant ou un professionnel. Cette voie n&apos;est pas encore ouverte.
        </p>
      </fieldset>

      <label className="flex flex-col gap-1 text-sm" htmlFor="depot-contenu">
        <span className="text-neutral-500">Copie (Markdown)</span>
        <textarea
          id="depot-contenu"
          name="contenu"
          rows={14}
          defaultValue={contenu}
          className="border border-neutral-300 px-2 py-1 font-mono text-sm"
          placeholder="Collez votre copie…"
        />
      </label>

      <label className="flex flex-col gap-1 text-sm" htmlFor="depot-fichier">
        <span className="text-neutral-500">Ou un fichier .md, .txt ou .pdf</span>
        <input
          id="depot-fichier"
          name="fichier"
          type="file"
          accept=".md,.markdown,.txt,.pdf,text/plain,text/markdown,application/pdf"
          className="text-sm"
        />
      </label>
      <p className="text-sm text-neutral-600">
        Le PDF est lu localement. Un scan sans texte est refusé : collez alors le Markdown. 8 Mo
        maximum.
      </p>

      {etat.erreur ? (
        <p className="text-sm text-[#6b2d2d]" role="alert">
          {etat.erreur}
        </p>
      ) : null}
      <button className="btn w-fit" type="submit" disabled={enCours}>
        {enCours ? "Dépôt…" : "Déposer"}
      </button>
    </form>
  );
}
