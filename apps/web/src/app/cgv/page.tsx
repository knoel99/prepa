import type { Metadata } from "next";
import Link from "next/link";

import { ANCRE_RETRACTATION, PLACEHOLDER_KIM } from "@/lib/pagesLegales";
import { metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Conditions générales de vente",
  description: "Conditions de vente et droit de rétractation de 14 jours.",
  canonical: "/cgv",
});

export default function ConditionsGenerales() {
  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Conditions générales de vente</h1>
      <div className="mt-6 flex flex-col gap-4">
        <section className="surface p-5">
          <h2 className="titre-section">Objet</h2>
          <p className="mt-3">
            La lecture publique et le compte sont gratuits. Aucun prix n&apos;est publié. Ces
            conditions régiront une fourniture numérique payante le jour où elle existera. La
            section{" "}
            <a className="lien" href={`#${ANCRE_RETRACTATION}`}>
              Droit de rétractation
            </a>{" "}
            en fixe le délai.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Vendeur</h2>
          <p className="mt-3">{PLACEHOLDER_KIM}</p>
          <p className="mt-3">
            <Link href="/mentions-legales" prefetch={false} className="lien">
              Mentions légales
            </Link>
          </p>
        </section>

        <section className="surface p-5" id={ANCRE_RETRACTATION}>
          <h2 className="titre-section">Droit de rétractation</h2>
          <p className="mt-3">
            Vous disposez de 14 jours calendaires à compter de la conclusion du contrat.
          </p>
          <p className="mt-3">
            Vous l&apos;exercez par une déclaration dénuée d&apos;ambiguïté envoyée au contact des{" "}
            <Link href="/mentions-legales" prefetch={false} className="lien">
              mentions légales
            </Link>
            , qui est {PLACEHOLDER_KIM}.
          </p>
          <p className="mt-3">
            Si vous demandez qu&apos;un contenu numérique non fourni sur un support matériel
            commence immédiatement, et que vous acceptez expressément que le droit de rétractation
            s&apos;éteigne dès le début de l&apos;exécution, ce droit s&apos;éteint à cet instant.
          </p>
          <p className="mt-3">
            Aucun formulaire de commande et aucune case de ce type n&apos;existent aujourd&apos;hui.
          </p>
          <p className="mt-3">
            Aucun médiateur n&apos;est désigné tant qu&apos;aucune offre payante n&apos;est publiée.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Droit applicable</h2>
          <p className="mt-3">Le droit français.</p>
        </section>
      </div>
    </div>
  );
}
