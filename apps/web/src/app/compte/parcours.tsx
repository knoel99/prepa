import Link from "next/link";
import { redirect } from "next/navigation";

import { BoutonsFournisseurs } from "@/components/Fournisseurs";
import { lireFournisseurs } from "@/lib/configCompte";
import {
  AVANTAGES_COMPTE,
  HREF_CONFIDENTIALITE,
  LIBELLE_LIEN_CONFIDENTIALITE,
  MENTION_RGPD,
  NOM_LIEN_CONFIDENTIALITE,
} from "@/lib/inscription";
import { texteErreur } from "@/lib/messagesCompte";
import { lireSessionPublique } from "@/lib/session";

import { FormulaireConnexion, FormulaireInscription } from "./formulaires";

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
    <div className="cadre">
      <div className="carte-formulaire surface">
        <div className="carte-formulaire__entete">
          <h1 className="m-0 text-[17px] font-semibold tracking-tight">
            {mode === "connexion" ? "Connexion" : "Inscription"}
          </h1>
          {mode === "inscription" ? (
            <ul className="avantages-compte" aria-label="Avec un compte">
              {AVANTAGES_COMPTE.map((avantage) => (
                <li key={avantage}>{avantage}</li>
              ))}
            </ul>
          ) : (
            <p className="texte-aide m-0 mt-1">
              La consultation des sujets, rapports et corrigés ne demande pas de compte.
            </p>
          )}
        </div>
        <div className="carte-formulaire__corps">
          {info ? <p className="texte-info m-0 mb-4">{info}</p> : null}
          {message ? (
            <p className="texte-erreur m-0 mb-4" role="alert">
              {message}
            </p>
          ) : null}
          {mode === "inscription" ? (
            <p className="mention-rgpd">
              {MENTION_RGPD}{" "}
              <Link
                href={HREF_CONFIDENTIALITE}
                className="lien"
                aria-label={NOM_LIEN_CONFIDENTIALITE}
              >
                {LIBELLE_LIEN_CONFIDENTIALITE}
              </Link>
            </p>
          ) : null}
          <BoutonsFournisseurs config={fournisseurs} depuis={mode} />
          <section aria-label="E-mail et mot de passe">
            {mode === "connexion" ? (
              <FormulaireConnexion ensuite={ensuite} />
            ) : (
              <FormulaireInscription ensuite={ensuite} />
            )}
          </section>
        </div>
      </div>
    </div>
  );
}
