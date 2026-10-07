import { redirect } from "next/navigation";

import { BoutonsFournisseurs } from "@/components/Fournisseurs";
import { lireFournisseurs } from "@/lib/configCompte";
import { texteErreur } from "@/lib/messagesCompte";
import { lireSessionPublique } from "@/lib/session";

import { FormulaireConnexion, FormulaireInscription } from "./formulaires";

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
        Données : adresse e-mail, mot de passe haché s&apos;il a été choisi, identifiant stable du
        fournisseur lorsqu&apos;un compte Google, Apple, GitHub ou ChatGPT est utilisé, dates de
        création et de dernière connexion, indicateur actif. Lorsqu&apos;une copie est déposée, son
        texte et la notation associée sont conservés jusqu&apos;à la suppression du compte. Pas de
        date de naissance,
        d&apos;établissement ni de téléphone. Destinataire : Render, hébergeur en région Francfort,
        sous-traitant. Un transfert vers les États-Unis peut avoir lieu ; il est couvert par le
        EU-US Data Privacy Framework.
      </p>
      <p className="mt-3">
        Durée : tant que le compte sert le service. Un compte sans connexion depuis deux ans est
        destiné à être supprimé après information, lorsque l&apos;envoi d&apos;e-mail sera en
        place. D&apos;ici là, l&apos;effacement se fait sur la page du compte, immédiatement.
        Droits : accès et portabilité (export JSON), effacement, réclamation auprès de la CNIL. Le
        cookie de session est nécessaire à l&apos;authentification et n&apos;est pas un traceur :
        pas de bannière de consentement. Le service ne s&apos;adresse pas aux moins de 15 ans.
      </p>
    </section>
  );
}

export async function Parcours({
  mode,
  erreur,
  ensuite,
  info,
}: {
  mode: "connexion" | "inscription";
  erreur?: string;
  ensuite?: string;
  info?: string;
}) {
  const session = await lireSessionPublique();
  if (session) redirect("/compte");
  const fournisseurs = await lireFournisseurs();
  const message = texteErreur(erreur);

  return (
    <div className="mx-auto max-w-3xl px-6 py-12">
      <h1 className="font-serif text-3xl tracking-tight">
        {mode === "connexion" ? "Connexion" : "Inscription"}
      </h1>
      <p className="mt-4 max-w-xl text-neutral-600">
        La consultation des sujets, rapports et corrigés ne demande pas de compte.
      </p>
      {info ? <p className="mt-4 max-w-xl text-sm text-neutral-800">{info}</p> : null}
      {message ? (
        <p className="mt-4 max-w-xl text-sm text-[#6b2d2d]" role="alert">
          {message}
        </p>
      ) : null}
      {mode === "inscription" ? <Mention /> : null}
      <section className="mt-10">
        <h2 className="font-serif text-xl">E-mail et mot de passe</h2>
        {mode === "connexion" ? (
          <FormulaireConnexion ensuite={ensuite} />
        ) : (
          <FormulaireInscription ensuite={ensuite} />
        )}
      </section>
      <BoutonsFournisseurs config={fournisseurs} depuis={mode} />
    </div>
  );
}
