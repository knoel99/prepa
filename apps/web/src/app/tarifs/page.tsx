import type { Metadata } from "next";
import Link from "next/link";

import { pageTarifs } from "@/config/forfaits";
import { metaPage } from "@/lib/seo";

const offre = pageTarifs();

export const metadata: Metadata = metaPage({
  titre: offre.titre,
  titrePartage: "Tarifs · La Belle Copie",
  description: offre.description,
  canonical: "/tarifs",
});

export default function Tarifs() {
  return (
    <div className="cadre mx-auto w-full max-w-6xl">
      <h1 className="titre-page">{offre.titre}</h1>
      <p className="mt-3 max-w-xl text-sm leading-relaxed text-gris">{offre.phrase}</p>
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
              {carte.action.type === "lien" ? (
                <Link href={carte.action.href} prefetch={false} className="bouton bouton--large">
                  {carte.action.libelle}
                </Link>
              ) : (
                <button
                  type="button"
                  className={carte.misEnAvant ? "capsule capsule--large" : "bouton bouton--large"}
                  disabled
                >
                  {carte.action.libelle}
                </button>
              )}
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
                {question.reponse}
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
