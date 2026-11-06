import Link from "next/link";

import {
  CONSIGNE_SPECIMEN,
  ETIQUETTE_CORRIGE,
  ETIQUETTE_ENONCE,
  ETIQUETTE_JURY,
  MENTION_SPECIMEN,
  PASTILLE_SPECIMEN,
  PRECISION_JURY,
  TITRE_SPECIMEN,
} from "@/lib/accueil";
import { BADGE_IA_NON_VERIFIE } from "@/lib/badgeCorrige";
import type { SpecimenHtml } from "@/lib/specimenCorrige";

/**
 * Spécimen de l'accueil : une question du corrigé guidé de démonstration, posée
 * sur une feuille de copie. Énoncé, corrigé guidé (indications et solution
 * repliées), puis rapport du jury replié en dernier : il dévoile l'indication 1.
 * Le HTML vient des fixtures versionnées (`lireSpecimen`), jamais d'une saisie.
 * Composant serveur : les replis sont des `<details>` natifs.
 */
export function SpecimenCorrige({
  specimen,
  lien,
}: {
  specimen: SpecimenHtml;
  lien: { href: string; libelle: string };
}) {
  return (
    <section className="specimen" aria-labelledby="specimen-titre">
      <div className="specimen__entete">
        <h2 id="specimen-titre" className="specimen__titre">
          {TITRE_SPECIMEN}
        </h2>
        <span className="pastille pastille--neutre">{PASTILLE_SPECIMEN}</span>
      </div>
      <p className="specimen__consigne">{CONSIGNE_SPECIMEN}</p>
      <article className="specimen__feuille" aria-labelledby="specimen-question">
        <div className="specimen__bandeau">
          <h3 id="specimen-question" className="specimen__question">
            {specimen.question}
          </h3>
          <p className="badge-ia">{BADGE_IA_NON_VERIFIE}</p>
        </div>
        <div className="specimen__corps">
          <div className="specimen__piece">
            <p className="specimen__etiquette">{ETIQUETTE_ENONCE}</p>
            <div
              className="copie-prose specimen__notations"
              dangerouslySetInnerHTML={{ __html: specimen.notations }}
            />
            <div className="copie-prose" dangerouslySetInnerHTML={{ __html: specimen.enonce }} />
          </div>
          <div className="specimen__piece">
            <p className="specimen__etiquette">{ETIQUETTE_CORRIGE}</p>
            <div className="copie-prose" dangerouslySetInnerHTML={{ __html: specimen.corrige }} />
          </div>
          <details className="specimen__jury">
            <summary>
              <span>
                {ETIQUETTE_JURY}
                <span className="specimen__jury-precision"> · {PRECISION_JURY}</span>
              </span>
            </summary>
            <div
              className="copie-prose specimen__jury-corps"
              dangerouslySetInnerHTML={{ __html: specimen.jury }}
            />
          </details>
        </div>
      </article>
      <p className="specimen__mention">{MENTION_SPECIMEN}</p>
      <p className="specimen__suite">
        <Link href={lien.href} className="lien specimen__lien">
          {lien.libelle}
        </Link>
      </p>
    </section>
  );
}
