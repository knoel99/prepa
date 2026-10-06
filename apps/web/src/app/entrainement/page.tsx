import type { Metadata } from "next";
import Link from "next/link";

import { BoutonNavigation } from "@/components/BoutonNavigation";
import { dateCourte } from "@/lib/discussions";
import {
  ETIQUETTE,
  hrefPartie,
  libelleConcoursInedit,
  libelleMode,
} from "@/lib/entrainement";
import { libelleFiliere } from "@/lib/filieres";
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
    <div className="mx-auto max-w-3xl px-6 py-12">
      <h1 className="font-serif text-3xl tracking-tight">S&apos;entraîner</h1>
      <p className="mt-4 max-w-xl border border-[#ededed] bg-[#fafafa] px-3 py-2 text-sm leading-relaxed">
        <strong>{ETIQUETTE}.</strong> Ces sujets ne sont pas des annales officielles. Le catalogue
        des sujets authentiques reste à part.
      </p>
      {session ? (
        <>
          <FormulaireSujet />
          <section className="mt-12">
            <h2 className="font-serif text-xl">Vos sujets inédits</h2>
            {charge?.erreur ? (
              <p className="mt-3 text-sm text-[#6b2d2d]" role="alert">
                {charge.erreur}
              </p>
            ) : null}
            {charge && charge.sujets.length === 0 && !charge.erreur ? (
              <p className="mt-3 text-sm text-neutral-600">Aucun sujet pour l&apos;instant.</p>
            ) : null}
            {charge && charge.sujets.length > 0 ? (
              <ul className="mt-4 divide-y divide-[#ededed] border-y border-[#ededed]">
                {charge.sujets.map((sujet) => (
                  <li key={sujet.slug} className="py-3">
                    <Link href={hrefPartie(sujet.slug, "sujet")} className="underline">
                      {libelleConcoursInedit(sujet.concours)} {libelleFiliere(sujet.filiere)}{" "}
                      {sujet.matiere} {sujet.annee}
                    </Link>
                    <p className="mt-1 text-sm text-neutral-600">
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
          <p className="mt-4 max-w-xl text-neutral-600">
            La génération est liée au compte, pour retrouver le sujet ensuite. La lecture du
            catalogue, elle, reste ouverte.
          </p>
          <div className="mt-8 flex flex-wrap gap-2">
            <BoutonNavigation href="/compte/connexion?ensuite=/entrainement">
              Connexion
            </BoutonNavigation>
            <BoutonNavigation href="/compte/inscription?ensuite=/entrainement">
              Inscription
            </BoutonNavigation>
          </div>
        </>
      )}
    </div>
  );
}
