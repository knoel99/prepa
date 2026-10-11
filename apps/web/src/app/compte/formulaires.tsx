"use client";

import Link from "next/link";
import { useActionState, useState } from "react";

import { LIBELLE_QUINZE } from "@/lib/inscription";

import {
  changerMotDePasse,
  confirmerAdresse,
  connecter,
  demanderReinitialisation,
  demanderVerification,
  inscrire,
  reinitialiserMotDePasse,
  supprimerCompte,
  type EtatFormulaire,
} from "./actions";

const vide: EtatFormulaire = {};

function Champ({
  id,
  label,
  type,
  autoComplete,
  name,
}: {
  id: string;
  label: string;
  type: string;
  autoComplete: string;
  name: string;
}) {
  return (
    <label className="champ-groupe" htmlFor={id}>
      <span className="champ-groupe__libelle">{label}</span>
      <input
        id={id}
        name={name}
        type={type}
        autoComplete={autoComplete}
        required
        className="champ"
      />
    </label>
  );
}

export function FormulaireConnexion({ ensuite }: { ensuite?: string }) {
  const [etat, action, enCours] = useActionState(connecter, vide);
  return (
    <form action={action} className="flex flex-col gap-4">
      {ensuite ? <input type="hidden" name="ensuite" value={ensuite} /> : null}
      <Champ id="login-email" name="email" label="E-mail" type="email" autoComplete="username" />
      <Champ
        id="login-password"
        name="password"
        label="Mot de passe"
        type="password"
        autoComplete="current-password"
      />
      <p className="m-0 text-[13px]">
        <Link href="/compte/reinitialisation" className="lien text-gris">
          Mot de passe oublié
        </Link>
      </p>
      {etat.erreur ? (
        <p className="texte-erreur m-0" role="alert">
          {etat.erreur}
        </p>
      ) : null}
      <button className="capsule capsule--large" type="submit" disabled={enCours}>
        Se connecter
      </button>
    </form>
  );
}

function ChampMotDePasse({
  id,
  label,
  autoComplete,
  name,
}: {
  id: string;
  label: string;
  autoComplete: string;
  name: string;
}) {
  const [visible, setVisible] = useState(false);
  return (
    <div className="champ-groupe">
      <label className="champ-groupe__libelle" htmlFor={id}>
        {label}
      </label>
      <div className="champ-motdepasse">
        <input
          id={id}
          name={name}
          type={visible ? "text" : "password"}
          autoComplete={autoComplete}
          required
          className="champ"
        />
        <button
          type="button"
          className="champ-motdepasse__bascule"
          aria-pressed={visible}
          aria-label={visible ? "Masquer le mot de passe" : "Afficher le mot de passe"}
          onClick={() => setVisible((etat) => !etat)}
        >
          {visible ? "Masquer" : "Afficher"}
        </button>
      </div>
    </div>
  );
}

export function FormulaireInscription({ ensuite }: { ensuite?: string }) {
  const [etat, action, enCours] = useActionState(inscrire, vide);
  return (
    <form action={action} className="flex flex-col gap-4">
      {ensuite ? <input type="hidden" name="ensuite" value={ensuite} /> : null}
      <Champ id="signup-email" name="email" label="E-mail" type="email" autoComplete="email" />
      <ChampMotDePasse
        id="signup-password"
        name="password"
        label="Mot de passe"
        autoComplete="new-password"
      />
      <label className="flex items-start gap-2 text-[13px]" htmlFor="quinze">
        <input id="quinze" name="quinze" type="checkbox" value="oui" className="mt-1 accent-accent-encre" required />
        <span>{LIBELLE_QUINZE}</span>
      </label>
      {etat.erreur ? (
        <p className="texte-erreur m-0" role="alert">
          {etat.erreur}
        </p>
      ) : null}
      <button className="capsule capsule--large" type="submit" disabled={enCours}>
        Créer le compte
      </button>
    </form>
  );
}

export function FormulaireVerification() {
  const [etat, action, enCours] = useActionState(demanderVerification, vide);
  return (
    <form action={action} className="mt-3 flex max-w-sm flex-col gap-3">
      <p className="text-sm text-gris">
        Le rôle vérifié est attribué après confirmation d&apos;une adresse d&apos;un domaine
        autorisé : académie (ac-*.fr), éducation nationale, enseignement supérieur, CNRS, Inria,
        Inserm ou CEA.
      </p>
      {etat.erreur ? <p className="text-sm text-danger">{etat.erreur}</p> : null}
      {etat.info ? <p className="text-sm text-encre-douce">{etat.info}</p> : null}
      <button className="capsule w-fit" type="submit" disabled={enCours}>
        Recevoir le lien de confirmation
      </button>
    </form>
  );
}

export function FormulaireConfirmation({ jeton }: { jeton: string }) {
  const [etat, action, enCours] = useActionState(confirmerAdresse, vide);
  if (!jeton) {
    return <p className="mt-4 text-sm text-danger">Ce lien de confirmation est incomplet.</p>;
  }
  return (
    <form action={action} className="mt-4 flex max-w-sm flex-col gap-3">
      <input type="hidden" name="jeton" value={jeton} />
      <p className="text-sm text-gris">
        Confirmez que cette adresse est la vôtre. Le lien ne sert qu&apos;une fois.
      </p>
      {etat.erreur ? <p className="text-sm text-danger">{etat.erreur}</p> : null}
      <button className="capsule w-fit" type="submit" disabled={enCours}>
        Confirmer cette adresse
      </button>
    </form>
  );
}

export function FormulaireOubli() {
  const [etat, action, enCours] = useActionState(demanderReinitialisation, vide);
  return (
    <form action={action} className="mt-4 flex max-w-sm flex-col gap-3">
      <p className="text-sm text-gris">
        Indiquez l&apos;adresse du compte. Si un mot de passe y est associé, un lien
        de réinitialisation est envoyé. Le message est le même dans le cas contraire.
      </p>
      <Champ id="reset-email" name="email" label="E-mail" type="email" autoComplete="email" />
      {etat.erreur ? <p className="text-sm text-danger">{etat.erreur}</p> : null}
      {etat.info ? <p className="text-sm text-encre-douce">{etat.info}</p> : null}
      <button className="capsule w-fit" type="submit" disabled={enCours}>
        Envoyer le lien
      </button>
    </form>
  );
}

export function FormulaireNouveauMotDePasse({ jeton }: { jeton: string }) {
  const [etat, action, enCours] = useActionState(reinitialiserMotDePasse, vide);
  if (!jeton) {
    return <p className="mt-4 text-sm text-danger">Ce lien de réinitialisation est incomplet.</p>;
  }
  return (
    <form action={action} className="mt-4 flex max-w-sm flex-col gap-3">
      <input type="hidden" name="jeton" value={jeton} />
      <p className="text-sm text-gris">
        Choisissez un mot de passe d&apos;au moins 8 caractères. Le lien ne sert qu&apos;une fois.
      </p>
      <Champ
        id="reset-password"
        name="password"
        label="Nouveau mot de passe"
        type="password"
        autoComplete="new-password"
      />
      <Champ
        id="reset-confirmation"
        name="confirmation"
        label="Confirmation"
        type="password"
        autoComplete="new-password"
      />
      {etat.erreur ? <p className="text-sm text-danger">{etat.erreur}</p> : null}
      <button className="capsule w-fit" type="submit" disabled={enCours}>
        Enregistrer le mot de passe
      </button>
    </form>
  );
}

export function FormulaireMotDePasse({ motDePasse = true }: { motDePasse?: boolean }) {
  const [etat, action, enCours] = useActionState(changerMotDePasse, vide);
  if (!motDePasse) {
    return (
      <p className="mt-3 max-w-xl text-sm text-gris">
        Ce compte n&apos;a pas de mot de passe : il est ouvert par un fournisseur.
      </p>
    );
  }
  return (
    <form action={action} className="mt-3 flex max-w-sm flex-col gap-3">
      <p className="text-sm text-gris">
        Le mot de passe actuel est exigé. Au moins 8 caractères. Les autres sessions sont closes.
      </p>
      <Champ
        id="change-password"
        name="password"
        label="Mot de passe actuel"
        type="password"
        autoComplete="current-password"
      />
      <Champ
        id="change-nouveau"
        name="nouveau"
        label="Nouveau mot de passe"
        type="password"
        autoComplete="new-password"
      />
      <Champ
        id="change-confirmation"
        name="confirmation"
        label="Confirmation"
        type="password"
        autoComplete="new-password"
      />
      {etat.erreur ? <p className="text-sm text-danger">{etat.erreur}</p> : null}
      {etat.info ? <p className="text-sm text-encre-douce">{etat.info}</p> : null}
      <button className="capsule w-fit" type="submit" disabled={enCours}>
        Changer le mot de passe
      </button>
    </form>
  );
}

export function FormulaireSuppression({ motDePasse = true }: { motDePasse?: boolean }) {
  const [etat, action, enCours] = useActionState(supprimerCompte, vide);
  if (!motDePasse) {
    return (
      <form action={action} className="mt-3 flex max-w-sm flex-col gap-3">
        <p className="text-sm text-gris">
          Ce compte n&apos;a pas de mot de passe. La suppression demande une confirmation.
        </p>
        {etat.erreur ? <p className="text-sm text-danger">{etat.erreur}</p> : null}
        <button className="capsule w-fit" type="submit" name="confirmation" value="supprimer" disabled={enCours}>
          Supprimer le compte
        </button>
      </form>
    );
  }
  return (
    <form action={action} className="mt-3 flex max-w-sm flex-col gap-3">
      <Champ
        id="delete-password"
        name="password"
        label="Mot de passe"
        type="password"
        autoComplete="current-password"
      />
      {etat.erreur ? <p className="text-sm text-danger">{etat.erreur}</p> : null}
      <button className="capsule w-fit" type="submit" disabled={enCours}>
        Supprimer le compte
      </button>
    </form>
  );
}
