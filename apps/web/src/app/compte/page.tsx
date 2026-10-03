import type { Metadata } from "next";

import { lireSessionPublique } from "@/lib/session";

import { deconnecter } from "./actions";
import { FormulaireConnexion, FormulaireInscription, FormulaireSuppression } from "./formulaires";

export const metadata: Metadata = {
  title: "Compte",
  description: "Connexion par mot de passe, export et suppression du compte.",
};

export const dynamic = "force-dynamic";

function Mention() {
  return (
    <section className="mt-10 max-w-xl text-sm leading-relaxed text-neutral-600">
      <h2 className="font-serif text-xl text-neutral-900">Mention d&apos;information</h2>
      <p className="mt-3">
        L&apos;éditeur de La Belle Copie est responsable du traitement. Le compte sert à vous
        identifier lorsque une fonction le demande. La lecture du catalogue reste ouverte sans
        compte. Base légale : exécution du service demandé (article 6(1)(b) du RGPD).
      </p>
      <p className="mt-3">
        Données : adresse e-mail, mot de passe haché, dates de création et de dernière connexion,
        indicateur actif. Pas de date de naissance, d&apos;établissement ni de téléphone.
        Destinataire : Render, hébergeur en région Francfort, sous-traitant. Un transfert vers les
        États-Unis peut avoir lieu ; il est couvert par le EU-US Data Privacy Framework.
      </p>
      <p className="mt-3">
        Durée : tant que le compte sert le service. Un compte sans connexion depuis deux ans est
        destiné à être supprimé après information, lorsque l&apos;envoi d&apos;e-mail sera en
        place. D&apos;ici là, l&apos;effacement se fait sur cette page, immédiatement. Droits :
        accès et portabilité (export JSON), effacement, réclamation auprès de la CNIL. Le cookie de
        session est nécessaire à l&apos;authentification et n&apos;est pas un traceur : pas de
        bannière de consentement. Le service ne s&apos;adresse pas aux moins de 15 ans.
      </p>
    </section>
  );
}

export default async function ComptePage() {
  const session = await lireSessionPublique();

  return (
    <div className="mx-auto max-w-3xl px-6 py-12">
      <h1 className="font-serif text-3xl tracking-tight">Compte</h1>
      {session ? (
        <CompteConnecte role={session.role} />
      ) : (
        <>
          <p className="mt-4 max-w-xl text-neutral-600">
            La consultation des sujets, rapports et corrigés ne demande pas de compte. Le compte
            mémorise seulement l&apos;identité choisie ici.
          </p>
          <section className="mt-10">
            <h2 className="font-serif text-xl">Connexion</h2>
            <FormulaireConnexion />
          </section>
          <Mention />
          <section className="mt-10">
            <h2 className="font-serif text-xl">Inscription</h2>
            <FormulaireInscription />
          </section>
        </>
      )}
    </div>
  );
}

function CompteConnecte({ role }: { role: string }) {
  return (
    <>
      <p className="mt-4 text-neutral-600">
        Connecté, rôle <span className="text-neutral-900">{role}</span>. L&apos;e-mail n&apos;est
        pas dans le cookie de session : il est dans l&apos;export.
      </p>
      <section className="mt-10">
        <h2 className="font-serif text-xl">Vos données</h2>
        <p className="mt-3 max-w-xl text-sm text-neutral-600">
          L&apos;export contient l&apos;e-mail, le rôle, l&apos;état du compte et les dates.
          Il ne contient pas le mot de passe.
        </p>
        <a className="btn mt-4 inline-block" href="/compte/export">
          Télécharger l&apos;export JSON
        </a>
      </section>
      <section className="mt-10">
        <h2 className="font-serif text-xl">Session</h2>
        <form action={deconnecter} className="mt-4">
          <button className="btn" type="submit">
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
        <FormulaireSuppression />
      </section>
    </>
  );
}
