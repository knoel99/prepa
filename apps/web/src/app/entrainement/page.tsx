import type { Metadata } from "next";
import Link from "next/link";

import { dateCourte } from "@/lib/discussions";
import {
  ETIQUETTE,
  hrefPartie,
  libelleConcoursInedit,
  libelleMode,
} from "@/lib/entrainement";
import { libelleFiliere } from "@/lib/filieres";
import { aideActive } from "@/lib/aideServeur";
import { lireSessionPublique } from "@/lib/session";

import { FormulaireSujet } from "./formulaire";
import { chargerListe } from "./lecture";

export const metadata: Metadata = {
  title: "S'entraîner",
  description:
    "Générer un sujet d'entraînement inédit, au format concours. Ce n'est pas une annale officielle.",
};

export const dynamic = "force-dynamic";

export default async function PageEntrainement() {
  const session = await lireSessionPublique();
  const charge = session ? await chargerListe() : null;

  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">S&apos;entraîner</h1>
      <p className="mt-4 max-w-xl rounded-lg border border-filet bg-surface px-3 py-2 text-sm leading-relaxed">
        <strong>{ETIQUETTE}.</strong> Ces sujets ne sont pas des annales officielles. Le catalogue
        des sujets authentiques reste à part.
      </p>
      {session ? (
        <>
          <FormulaireSujet />
          {(await aideActive()) ? (
            <p className="mt-3 max-w-lg text-sm text-gris">
              Un modèle gratuit rédige le sujet. Ce n&apos;est pas une annale officielle.
            </p>
          ) : (
            <p className="mt-3 max-w-lg text-sm text-gris">
              La clé OpenRouter est absente : un exemple hors-ligne est enregistré, aucun modèle
              n&apos;est appelé.
            </p>
          )}
          <section className="mt-12">
            <h2 className="titre-section">Vos sujets inédits</h2>
            {charge?.erreur ? (
              <p className="mt-3 text-sm text-danger" role="alert">
                {charge.erreur}
              </p>
            ) : null}
            {charge && charge.sujets.length === 0 && !charge.erreur ? (
              <p className="mt-3 text-sm text-gris">Aucun sujet pour l&apos;instant.</p>
            ) : null}
            {charge && charge.sujets.length > 0 ? (
              <ul className="mt-4 divide-y divide-filet border-y border-filet">
                {charge.sujets.map((sujet) => (
                  <li key={sujet.slug} className="py-3">
                    <Link href={hrefPartie(sujet.slug, "sujet")} className="lien">
                      {libelleConcoursInedit(sujet.concours)} {libelleFiliere(sujet.filiere)}{" "}
                      {sujet.matiere} {sujet.annee}
                    </Link>
                    <p className="mt-1 text-sm text-gris">
                      {sujet.etiquette}
                      {sujet.theme ? ` — ${sujet.theme}` : ""} — {libelleMode(sujet.mode)} —{" "}
                      {dateCourte(sujet.cree_le)}
                    </p>
                  </li>
                ))}
              </ul>
            ) : null}
          </section>
        </>
      ) : (
        <>
          <p className="mt-4 max-w-xl text-gris">
            La génération est liée au compte, pour retrouver le sujet ensuite. La lecture du
            catalogue, elle, reste ouverte.
          </p>
          <div className="mt-8 flex flex-wrap gap-2">
            <Link href="/compte/connexion?ensuite=/entrainement" className="bouton">
              Connexion
            </Link>
            <Link href="/compte/inscription?ensuite=/entrainement" className="bouton">
              Inscription
            </Link>
          </div>
        </>
      )}
    </div>
  );
}
