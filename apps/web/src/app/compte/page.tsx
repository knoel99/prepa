import type { Metadata } from "next";
import Link from "next/link";

import { BoutonNavigation } from "@/components/BoutonNavigation";
import { lireSessionPublique } from "@/lib/session";
import { premierParam } from "@/lib/seo";

import { deconnecter } from "./actions";
import { FormulaireMotDePasse, FormulaireSuppression, FormulaireVerification } from "./formulaires";

export const metadata: Metadata = {
  title: "Compte",
  description:
    "Mot de passe, export et suppression du compte. La lecture du catalogue reste publique.",
};

export const dynamic = "force-dynamic";

export default async function ComptePage({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const session = await lireSessionPublique();
  const confirme = premierParam((await searchParams).confirme) === "1";

  return (
    <div className="mx-auto max-w-3xl px-6 py-12">
      <h1 className="font-serif text-3xl tracking-tight">Compte</h1>
      {session ? (
        <CompteConnecte
          role={session.role}
          motDePasse={session.motDePasse}
          confirme={confirme}
        />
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

function libelleRole(role: string): string {
  return role === "verifie" ? "vérifié" : role;
}

function CompteConnecte({
  role,
  motDePasse,
  confirme,
}: {
  role: string;
  motDePasse: boolean;
  confirme: boolean;
}) {
  return (
    <>
      <p className="mt-4 text-neutral-600">
        Connecté, rôle <span className="text-neutral-900">{libelleRole(role)}</span>. L&apos;e-mail
        n&apos;est pas dans le cookie de session : il est dans l&apos;export.
      </p>
      <p className="mt-3">
        <Link href="/entrainement" className="underline">
          S&apos;entraîner : générer un sujet inédit
        </Link>
      </p>
      {confirme && role === "verifie" ? (
        <p className="mt-3 text-sm text-neutral-800">Adresse confirmée. Le rôle vérifié est attribué.</p>
      ) : null}
      <section className="mt-10">
        <h2 className="font-serif text-xl">Mes dépôts</h2>
        <p className="mt-3 max-w-xl text-sm text-neutral-600">
          Déposez votre copie sur une épreuve du catalogue. La voie IA renvoie un retour structuré
          sur le barème 6+1. La voie expert humain n&apos;est pas encore ouverte.
        </p>
        <div className="mt-4">
          <BoutonNavigation href="/compte/depots">Voir mes dépôts</BoutonNavigation>
        </div>
      </section>
      <section className="mt-10">
        <h2 className="font-serif text-xl">Rôle vérifié</h2>
        {role === "verifie" ? (
          <p className="mt-3 max-w-xl text-sm text-neutral-600">
            Adresse confirmée. Ce rôle permet de valider un corrigé.
          </p>
        ) : (
          <FormulaireVerification />
        )}
      </section>
      <section className="mt-10">
        <h2 className="font-serif text-xl">Vos données</h2>
        <p className="mt-3 max-w-xl text-sm text-neutral-600">
          Export de vos données : e-mail, rôle, état du compte, dates, fournisseurs liés, sujets
          d&apos;entraînement, dépôts de copies et discussions auxquelles vous avez participé. Le
          mot de passe n&apos;est pas inclus.
        </p>
        <a className="btn btn-entete mt-4 inline-flex items-center" href="/compte/export">
          Télécharger l&apos;export de vos données
        </a>
      </section>
      <section className="mt-10">
        <h2 className="font-serif text-xl">Mot de passe</h2>
        <FormulaireMotDePasse motDePasse={motDePasse} />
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
