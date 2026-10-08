import { redirect } from "next/navigation";

import { BoutonsFournisseurs } from "@/components/Fournisseurs";
import { MENTION_RGPD_AVANT_FORMULAIRE } from "@/lib/arbitrages";
import { lireFournisseurs } from "@/lib/configCompte";
import { texteErreur } from "@/lib/messagesCompte";
import { lireSessionPublique } from "@/lib/session";

import { FormulaireConnexion, FormulaireInscription } from "./formulaires";

function Mention() {
  return (
    <section className="texte-aide text-[12.5px]" aria-labelledby="mention-information">
      <h2 id="mention-information" className="titre-section text-encre">
        Mention d&apos;information
      </h2>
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

  const mentionAvant = mode === "inscription" && MENTION_RGPD_AVANT_FORMULAIRE;
  const mentionApres = mode === "inscription" && !MENTION_RGPD_AVANT_FORMULAIRE;

  return (
    <div className="cadre">
      <div className="carte-formulaire surface">
        <div className="carte-formulaire__entete">
          <h1 className="m-0 text-[17px] font-semibold tracking-tight">
            {mode === "connexion" ? "Connexion" : "Inscription"}
          </h1>
          <p className="texte-aide m-0 mt-1">
            La consultation des sujets, rapports et corrigés ne demande pas de compte.
          </p>
        </div>
        <div className="carte-formulaire__corps">
          {info ? <p className="texte-info m-0 mb-4">{info}</p> : null}
          {message ? (
            <p className="texte-erreur m-0 mb-4" role="alert">
              {message}
            </p>
          ) : null}
          {mentionAvant ? (
            <div className="mb-6">
              <Mention />
            </div>
          ) : null}
          <BoutonsFournisseurs config={fournisseurs} depuis={mode} />
          <section aria-label="E-mail et mot de passe">
            {mode === "connexion" ? (
              <FormulaireConnexion ensuite={ensuite} />
            ) : (
              <FormulaireInscription ensuite={ensuite} />
            )}
          </section>
          {mentionApres ? (
            <div className="mt-6">
              <Mention />
            </div>
          ) : null}
        </div>
      </div>
    </div>
  );
}
