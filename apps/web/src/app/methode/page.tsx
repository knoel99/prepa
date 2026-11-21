import type { Metadata } from "next";

import { IconeFleche } from "@/components/IconesAccueil";
import { Pastille } from "@/components/Pastille";
import { SpecimenCorrige } from "@/components/SpecimenCorrige";
import {
  LEAD_METHODE,
  LEGENDE_SORTIE,
  LIMITES_ACCUEIL,
  MODES_ACCUEIL,
  NOTE_MODES,
  PASTILLE_SORTIE,
  SOURCES_CORRIGE,
  TITRE_LIMITES,
  TITRE_METHODE,
  TITRE_QUESTIONS,
  TITRE_SORTIE,
  lienSpecimen,
  lireCatalogueAccueil,
  questionsAccueil,
} from "@/lib/accueil";
import { listerEpreuves } from "@/lib/api";
import { metaPage } from "@/lib/seo";
import { lireSpecimen } from "@/lib/specimenCorrige";

export const metadata: Metadata = metaPage({
  titre: "Méthode",
  description: LEAD_METHODE,
  canonical: "/methode",
});

export default async function Methode() {
  const specimen = lireSpecimen();
  const { guide } = lireCatalogueAccueil(specimen ? await listerEpreuves().catch(() => null) : null);

  return (
    <div className="cadre accueil">
      <section aria-labelledby="methode-titre">
        <h1 id="methode-titre" className="titre-page">
          {TITRE_METHODE}
        </h1>
        <p className="accueil__lead">{LEAD_METHODE}</p>
        <div className="flux">
          <div className="flux__sources">
            {SOURCES_CORRIGE.map((groupe) => (
              <div key={groupe.id} className="flux__groupe">
                <p id={`flux-${groupe.id}`} className="flux__legende">
                  {groupe.legende}
                </p>
                <ul className="flux__entrees" role="list" aria-labelledby={`flux-${groupe.id}`}>
                  {groupe.pieces.map((p) => (
                    <li
                      key={p.id}
                      className={p.id === "rapport" ? "flux__piece flux__piece--jury" : "flux__piece"}
                    >
                      <h2 className="flux__titre">{p.titre}</h2>
                      <p className="flux__texte">{p.detail}</p>
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
          <div className="flux__fleche" aria-hidden="true">
            <IconeFleche />
          </div>
          <div className="flux__groupe flux__groupe--sortie">
            <p className="flux__legende">{LEGENDE_SORTIE}</p>
            <div className="flux__piece flux__piece--ia">
              <div className="flux__haut">
                <h2 className="flux__titre">{TITRE_SORTIE}</h2>
                <Pastille ton="ia">{PASTILLE_SORTIE}</Pastille>
              </div>
              <dl className="flux__modes">
                {MODES_ACCUEIL.map((m) => (
                  <div key={m.mode}>
                    <dt>{m.mode}</dt>
                    <dd>{m.detail}</dd>
                  </div>
                ))}
              </dl>
              <p className="flux__note">{NOTE_MODES}</p>
            </div>
          </div>
        </div>
        <aside className="limites" aria-labelledby="limites-titre">
          <h2 id="limites-titre" className="limites__titre">
            {TITRE_LIMITES}
          </h2>
          <ul className="limites__liste" role="list">
            {LIMITES_ACCUEIL.map((l) => (
              <li key={l.titre}>
                <b>{l.titre}</b> {l.detail}
              </li>
            ))}
          </ul>
        </aside>
      </section>

      {specimen && <SpecimenCorrige specimen={specimen} lien={lienSpecimen(guide)} />}

      <section className="accueil__bloc accueil__questions" aria-labelledby="questions">
        <h2 id="questions" className="accueil__h2">
          {TITRE_QUESTIONS}
        </h2>
        <div className="faq">
          {questionsAccueil().map((q) => (
            <details key={q.question} className="faq__item">
              <summary className="faq__question">{q.question}</summary>
              <p className="faq__reponse">{q.reponse}</p>
            </details>
          ))}
        </div>
      </section>
    </div>
  );
}
