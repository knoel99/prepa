import type { Metadata } from "next";
import Link from "next/link";

import { ouvrirPortail, souscrire } from "@/app/abonnement/actions";
import {
  HREF_INSCRIPTION_TARIFS,
  decisionTarif,
  pageTarifs,
  reponseMoyensPaiement,
  type DecisionTarif,
} from "@/config/forfaits";
import { lireAbonnement, paiementOuvert } from "@/lib/abonnement";
import { lireSessionPublique } from "@/lib/session";
import { metaPage, premierParam } from "@/lib/seo";
import { MARQUE } from "@/lib/marque";

const offre = pageTarifs();

export const metadata: Metadata = metaPage({
  titre: offre.titre,
  titrePartage: `Tarifs · ${MARQUE}`,
  description: offre.description,
  canonical: "/tarifs",
});

export const dynamic = "force-dynamic";

export default async function Tarifs({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const session = await lireSessionPublique();
  const [pret, etat] = await Promise.all([
    paiementOuvert(),
    session ? lireAbonnement() : Promise.resolve(null),
  ]);
  const forfaitCompte = session ? (etat?.forfait ?? "gratuit") : null;
  const paiementIndisponible = premierParam((await searchParams).paiement) === "indisponible";

  return (
    <div className="cadre mx-auto w-full max-w-6xl">
      <h1 className="titre-page">{offre.titre}</h1>
      <p className="mt-3 max-w-xl text-sm leading-relaxed text-gris">{offre.phrase}</p>
      {paiementIndisponible ? (
        <p className="texte-info mt-3">Le paiement est indisponible pour le moment.</p>
      ) : null}
      <div className="grille-forfaits">
        {offre.cartes.map((carte) => (
          <article
            key={carte.id}
            className={carte.misEnAvant ? "forfait forfait--avant" : "forfait"}
          >
            <header>
              <h2 className="titre-section">{carte.nom}</h2>
              <p className="texte-aide mt-1 mb-0">{carte.ligne}</p>
            </header>
            <p className="forfait__prix">
              {carte.prix}
              {carte.periode ? <span className="forfait__periode">{carte.periode}</span> : null}
            </p>
            {carte.engagement ? <p className="texte-aide m-0">{carte.engagement}</p> : null}
            <ul className="forfait__points">
              {carte.points.map((point) => (
                <li key={point}>{point}</li>
              ))}
            </ul>
            <div className="forfait__action">
              <ActionForfait
                misEnAvant={carte.misEnAvant}
                decision={decisionTarif(carte.id, { paiementOuvert: pret, forfaitCompte })}
              />
            </div>
          </article>
        ))}
      </div>
      <p className="texte-aide mt-4 mb-0 max-w-xl">{offre.note}</p>
      <section className="mt-12 max-w-xl" aria-labelledby="questions-tarifs">
        <h2 id="questions-tarifs" className="titre-section">
          Questions
        </h2>
        <dl className="mt-4 flex flex-col gap-4">
          {offre.questions.map((question) => (
            <div key={question.question}>
              <dt className="text-sm font-semibold">{question.question}</dt>
              <dd className="mt-1 mb-0 text-sm text-gris">
                {question.question === "Quels moyens de paiement ?"
                  ? reponseMoyensPaiement(pret)
                  : question.reponse}
                {question.lien ? (
                  <>
                    {" "}
                    <Link href={question.lien.href} prefetch={false} className="lien">
                      {question.lien.libelle}
                    </Link>
                  </>
                ) : null}
              </dd>
            </div>
          ))}
        </dl>
      </section>
    </div>
  );
}

function classeAction(misEnAvant: boolean, inscription: boolean): string {
  if (inscription) return "bouton bouton--large";
  return misEnAvant ? "capsule capsule--large" : "bouton bouton--large";
}

function ActionForfait({
  misEnAvant,
  decision,
}: {
  misEnAvant: boolean;
  decision: DecisionTarif;
}) {
  if (decision.type === "lien") {
    const inscription = decision.href === HREF_INSCRIPTION_TARIFS;
    return (
      <Link
        href={decision.href}
        prefetch={false}
        className={classeAction(misEnAvant, inscription)}
      >
        {decision.libelle}
      </Link>
    );
  }
  if (decision.type === "attente" || decision.type === "actuel") {
    return (
      <button type="button" className={classeAction(misEnAvant, false)} disabled>
        {decision.libelle}
      </button>
    );
  }
  if (decision.type === "portail") {
    return (
      <form action={ouvrirPortail}>
        <button type="submit" className={classeAction(misEnAvant, false)}>
          {decision.libelle}
        </button>
      </form>
    );
  }
  return (
    <form action={souscrire}>
      <input type="hidden" name="forfait" value={decision.forfait} />
      <button type="submit" className={classeAction(misEnAvant, false)}>
        {decision.libelle}
      </button>
    </form>
  );
}
