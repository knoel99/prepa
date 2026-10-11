import type { Metadata } from "next";
import Link from "next/link";

import { ouvrirPortail } from "@/app/abonnement/actions";
import { nomForfait } from "@/config/forfaits";
import { lireAbonnement, type EtatAbonnement } from "@/lib/abonnement";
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
  const params = await searchParams;
  const confirme = premierParam(params.confirme) === "1";
  const paiementIndisponible = premierParam(params.paiement) === "indisponible";
  const etat = session ? await lireAbonnement() : null;

  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Compte</h1>
      {session ? (
        <CompteConnecte
          role={session.role}
          motDePasse={session.motDePasse}
          confirme={confirme}
          etat={etat}
          paiementIndisponible={paiementIndisponible}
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

function phraseAbonnement(etat: EtatAbonnement): string {
  if (etat.statut === "resilie") return "Forfait Gratuit. L'abonnement est résilié.";
  const nom = nomForfait(etat.forfait);
  if (etat.statut === "impaye") {
    return `Forfait ${nom}. Le dernier paiement n'a pas abouti : le portail permet de le mettre à jour.`;
  }
  return `Forfait ${nom}.`;
}

function CompteConnecte({
  role,
  motDePasse,
  confirme,
  etat,
  paiementIndisponible,
}: {
  role: string;
  motDePasse: boolean;
  confirme: boolean;
  etat: EtatAbonnement | null;
  paiementIndisponible: boolean;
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
          <h2 className="titre-section">Abonnement</h2>
          {etat ? (
            <>
              <p className="mt-3 max-w-xl text-sm text-gris">{phraseAbonnement(etat)}</p>
              {etat.portail ? (
                <>
                  <p className="mt-2 max-w-xl text-sm text-gris">
                    Le portail Stripe permet de changer de forfait ou de résilier.
                  </p>
                  <form action={ouvrirPortail} className="mt-4">
                    <button className="bouton" type="submit">
                      Gérer l&apos;abonnement
                    </button>
                  </form>
                </>
              ) : (
                <div className="mt-4">
                  <Link href="/tarifs" className="bouton">
                    Voir les forfaits
                  </Link>
                </div>
              )}
            </>
          ) : (
            <p className="mt-3 max-w-xl text-sm text-gris">
              Le forfait n&apos;a pas pu être lu. Réessayez dans un instant.
            </p>
          )}
          {paiementIndisponible ? (
            <p className="texte-info mt-3">Le portail de paiement est indisponible pour le moment.</p>
          ) : null}
        </section>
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
