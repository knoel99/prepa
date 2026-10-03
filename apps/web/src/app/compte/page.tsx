import type { Metadata } from "next";

import { BoutonNavigation } from "@/components/BoutonNavigation";
import { lireSessionPublique } from "@/lib/session";

import { deconnecter } from "./actions";
import { FormulaireSuppression } from "./formulaires";

export const metadata: Metadata = {
  title: "Compte",
  description: "Export et suppression du compte. La lecture du catalogue reste publique.",
};

export const dynamic = "force-dynamic";

export default async function ComptePage() {
  const session = await lireSessionPublique();

  return (
    <div className="mx-auto max-w-3xl px-6 py-12">
      <h1 className="font-serif text-3xl tracking-tight">Compte</h1>
      {session ? (
        <CompteConnecte role={session.role} motDePasse={session.motDePasse} />
      ) : (
        <>
          <p className="mt-4 max-w-xl text-neutral-600">
            La consultation des sujets, rapports et corrigés ne demande pas de compte. Le compte
            mémorise seulement l&apos;identité choisie ici.
          </p>
          <div className="mt-8 flex flex-wrap gap-2">
            <BoutonNavigation href="/compte/inscription">Inscription</BoutonNavigation>
            <BoutonNavigation href="/compte/connexion">Connexion</BoutonNavigation>
          </div>
        </>
      )}
    </div>
  );
}

function CompteConnecte({ role, motDePasse }: { role: string; motDePasse: boolean }) {
  return (
    <>
      <p className="mt-4 text-neutral-600">
        Connecté, rôle <span className="text-neutral-900">{role}</span>. L&apos;e-mail n&apos;est
        pas dans le cookie de session : il est dans l&apos;export.
      </p>
      <section className="mt-10">
        <h2 className="font-serif text-xl">Vos données</h2>
        <p className="mt-3 max-w-xl text-sm text-neutral-600">
          L&apos;export contient l&apos;e-mail, le rôle, l&apos;état du compte, les dates et les
          fournisseurs liés. Il ne contient pas le mot de passe.
        </p>
        <a className="btn btn-entete mt-4 inline-flex items-center" href="/compte/export">
          Télécharger l&apos;export JSON
        </a>
      </section>
      <section className="mt-10">
        <h2 className="font-serif text-xl">Session</h2>
        <form action={deconnecter} className="mt-4">
          <button className="btn btn-entete" type="submit">
            Se déconnecter
          </button>
        </form>
        <p className="mt-2 max-w-xl text-sm text-neutral-600">
          La déconnexion efface le cookie et révoque le jeton de renouvellement.
        </p>
      </section>
      <section className="mt-10">
        <h2 className="font-serif text-xl">Supprimer le compte</h2>
        <p className="mt-3 max-w-xl text-sm text-neutral-600">
          La suppression est immédiate. Les jetons encore valides sont révoqués.
        </p>
        <FormulaireSuppression motDePasse={motDePasse} />
      </section>
    </>
  );
}
