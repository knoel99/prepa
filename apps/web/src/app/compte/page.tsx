import type { Metadata } from "next";
import Link from "next/link";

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
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Compte</h1>
      {session ? (
        <CompteConnecte
          role={session.role}
          motDePasse={session.motDePasse}
          confirme={confirme}
        />
      ) : (
        <>
          <p className="mt-2 max-w-xl text-[14px] text-gris">
            La consultation des sujets, rapports et corrigés ne demande pas de compte. Le compte
            mémorise seulement l&apos;identité choisie ici.
          </p>
          <div className="mt-6 flex flex-wrap gap-2">
            <Link href="/compte/inscription" className="bouton">Inscription</Link>
            <Link href="/compte/connexion" className="bouton">Connexion</Link>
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
      <p className="mt-2 text-[14px] text-gris">
        Connecté, rôle <span className="text-encre">{libelleRole(role)}</span>. L&apos;e-mail
        n&apos;est pas dans le cookie de session : il est dans l&apos;export.
      </p>
      <p className="mt-2 text-[14px]">
        <Link href="/entrainement" className="lien">
          S&apos;entraîner : générer un sujet inédit
        </Link>
      </p>
      {confirme && role === "verifie" ? (
        <p className="texte-info mt-3">Adresse confirmée. Le rôle vérifié est attribué.</p>
      ) : null}
      <div className="mt-6 flex flex-col gap-4">
        <section className="surface p-5 sm:p-6">
          <h2 className="titre-section">Mes dépôts</h2>
          <p className="mt-3 max-w-xl text-sm text-gris">
            Déposez votre copie sur une épreuve du catalogue. La voie IA renvoie un retour structuré
            sur le barème 6+1. La voie expert humain n&apos;est pas encore ouverte.
          </p>
          <div className="mt-4">
            <Link href="/compte/depots" className="bouton">
              Voir mes dépôts
            </Link>
          </div>
        </section>
        <section className="surface p-5 sm:p-6">
          <h2 className="titre-section">Rôle vérifié</h2>
          {role === "verifie" ? (
            <p className="mt-3 max-w-xl text-sm text-gris">
              Adresse confirmée. Ce rôle permet de valider un corrigé.
            </p>
          ) : (
            <FormulaireVerification />
          )}
        </section>
        <section className="surface p-5 sm:p-6">
          <h2 className="titre-section">Vos données</h2>
          <p className="mt-3 max-w-xl text-sm text-gris">
            Export de vos données : e-mail, rôle, état du compte, dates, fournisseurs liés, sujets
            d&apos;entraînement, dépôts de copies et discussions auxquelles vous avez participé. Le
            mot de passe n&apos;est pas inclus.
          </p>
          <a className="bouton mt-4" href="/compte/export">
            Télécharger l&apos;export de vos données
          </a>
        </section>
        <section className="surface p-5 sm:p-6">
          <h2 className="titre-section">Mot de passe</h2>
          <FormulaireMotDePasse motDePasse={motDePasse} />
        </section>
        <section className="surface p-5 sm:p-6">
          <h2 className="titre-section">Session</h2>
          <form action={deconnecter} className="mt-4">
            <button className="bouton" type="submit">
              Se déconnecter
            </button>
          </form>
          <p className="mt-2 max-w-xl text-sm text-gris">
            La déconnexion efface le cookie et révoque le jeton de renouvellement.
          </p>
        </section>
        <section className="surface p-5 sm:p-6">
          <h2 className="titre-section">Supprimer le compte</h2>
          <p className="mt-3 max-w-xl text-sm text-gris">
            La suppression est immédiate. Les jetons encore valides sont révoqués.
          </p>
          <FormulaireSuppression motDePasse={motDePasse} />
        </section>
      </div>
    </>
  );
}
