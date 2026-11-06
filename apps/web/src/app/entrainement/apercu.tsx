import Link from "next/link";

import { ETIQUETTE } from "@/lib/entrainement";
import {
  HREF_CONNEXION_ENTRAINEMENT,
  HREF_INSCRIPTION_ENTRAINEMENT,
  PROMESSE_APERCU,
  apercuSujetExemple,
} from "@/lib/apercuEntrainement";
import { htmlCopie } from "@/lib/htmlCopie";

/**
 * Visiteur sans compte : extrait statique, promesse, inscription.
 * `prefetch={false}` : le flux RSC de l'inscription avec `ensuite` ne se ferme pas.
 */
export function ApercuAnonyme() {
  const apercu = apercuSujetExemple();
  const html = htmlCopie(apercu.extrait);

  return (
    <div className="apercu-sujet">
      <section className="mt-4" aria-label="Aperçu d'un sujet">
        <p className="apercu-sujet__origine">{apercu.mention}</p>
        <div className="surface feuille apercu-sujet__feuille">
          <div
            className="copie-prose apercu-sujet__corps"
            dangerouslySetInnerHTML={{ __html: html }}
          />
        </div>
      </section>
      <p className="apercu-sujet__promesse">{PROMESSE_APERCU}</p>
      <div className="apercu-sujet__actions">
        <Link
          href={HREF_INSCRIPTION_ENTRAINEMENT}
          prefetch={false}
          className="capsule"
        >
          Créer mon compte
        </Link>
        <Link href={HREF_CONNEXION_ENTRAINEMENT} prefetch={false} className="bouton">
          J&apos;ai déjà un compte
        </Link>
      </div>
      <p className="texte-aide mt-3 mb-0">
        Les sujets générés portent la mention «&nbsp;{ETIQUETTE}&nbsp;».
      </p>
    </div>
  );
}
