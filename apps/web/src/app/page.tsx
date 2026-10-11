import type { Metadata } from "next";
import Link from "next/link";
import { permanentRedirect } from "next/navigation";

import { pageTarifs } from "@/config/forfaits";
import { listerEpreuves } from "@/lib/api";
import {
  DETAIL_APPEL,
  ETAPES_ACCUEIL,
  HREF_CATALOGUE,
  HREF_FORFAITS,
  HREF_INSCRIPTION,
  LIBELLE_CATALOGUE,
  LIBELLE_CTA,
  LIBELLE_FORFAITS,
  LIENS_PIED,
  POINTS_ACCUEIL,
  QUESTIONS_ACCUEIL,
  SURTITRE_ACCUEIL,
  TITRE_ACCUEIL,
  TITRE_APPEL,
  apercuEpreuves,
  sousTitreAccueil,
} from "@/lib/accueil";
import { cibleAncienCatalogue } from "@/lib/filtres";
import { libelleBanque } from "@/lib/banques";
import { libelleFiliere } from "@/lib/filieres";
import { libelleMatiere } from "@/lib/libelleMatiere";
import {
  DESCRIPTION_SITE,
  donneesOrganisation,
  IMAGE_ACCUEIL_META,
  metaPage,
} from "@/lib/seo";
import type { EpreuveList } from "@/lib/types";
import { JsonLd } from "@/components/JsonLd";

export const metadata: Metadata = metaPage({
  titre: "La Belle Copie",
  titreAbsolu: true,
  description: DESCRIPTION_SITE,
  canonical: "/",
  image: IMAGE_ACCUEIL_META,
});

export default async function Accueil({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const sp = await searchParams;
  const ancienne = cibleAncienCatalogue(sp);
  if (ancienne) permanentRedirect(ancienne);

  let nombre: number | null = null;
  let apercu: EpreuveList[] = [];
  let horsLigne = false;
  try {
    // Première page : le `count` est l'effectif du catalogue, sans tout charger.
    const page = await listerEpreuves();
    nombre = Number.isInteger(page.count) ? page.count : null;
    apercu = apercuEpreuves(page.results);
  } catch {
    horsLigne = true;
    nombre = null;
  }
  const sousTitre = nombre === null ? null : sousTitreAccueil(nombre);
  const offre = pageTarifs();

  return (
    <div className="cadre landing">
      <JsonLd data={donneesOrganisation()} />
      <section className="landing__hero surface" aria-labelledby="accroche">
        <p className="landing__sur">{SURTITRE_ACCUEIL}</p>
        <h1 id="accroche" className="landing__titre">
          {TITRE_ACCUEIL}
        </h1>
        {sousTitre ? <p className="landing__sous">{sousTitre}</p> : null}
        <div className="landing__ctas">
          <Link href={HREF_INSCRIPTION} prefetch={false} className="capsule landing__cta">
            {LIBELLE_CTA}
          </Link>
          <Link href={HREF_FORFAITS} className="lien landing__forfait">
            {LIBELLE_FORFAITS}
          </Link>
        </div>
      </section>

      <section aria-labelledby="benefices">
        <h2 id="benefices" className="titre-section">
          Ce que vous y trouvez
        </h2>
        <ul className="landing__grille">
          {POINTS_ACCUEIL.map((point) => (
            <li key={point.titre}>
              <b>{point.titre}</b>
              <span>{point.detail}</span>
            </li>
          ))}
        </ul>
      </section>

      <section aria-labelledby="methode">
        <h2 id="methode" className="titre-section">
          Comment ça marche
        </h2>
        <ol className="landing__etapes">
          {ETAPES_ACCUEIL.map((etape) => (
            <li key={etape.titre}>
              <b>{etape.titre}</b>
              <span>{etape.detail}</span>
            </li>
          ))}
        </ol>
      </section>

      <section aria-labelledby="apercu">
        <div className="landing__entete">
          <h2 id="apercu" className="titre-section">
            Quelques épreuves
          </h2>
          <Link href={HREF_CATALOGUE} className="lien">
            {LIBELLE_CATALOGUE}
          </Link>
        </div>
        {horsLigne ? (
          <p className="texte-aide">
            Le catalogue n&apos;a pas répondu. La liste reste sur la page des épreuves.
          </p>
        ) : apercu.length === 0 ? (
          <p className="texte-aide">Aucune épreuve n&apos;est publiée pour le moment.</p>
        ) : (
          <ul className="landing__apercu">
            {apercu.map((ep) => (
              <li key={ep.slug}>
                <Link href={`/epreuves/${ep.slug}`} className="landing__fiche surface">
                  <span className="landing__fiche-titre">{libelleMatiere(ep.matiere)}</span>
                  <span className="landing__fiche-meta">
                    {libelleBanque(ep.concours)} · {libelleFiliere(ep.filiere)} · {ep.annee}
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        )}
      </section>

      <section aria-labelledby="forfaits">
        <div className="landing__entete">
          <h2 id="forfaits" className="titre-section">
            Forfaits
          </h2>
          <Link href={HREF_FORFAITS} className="lien">
            {LIBELLE_FORFAITS}
          </Link>
        </div>
        <p className="landing__sous">{offre.phrase}</p>
        <div className="grille-forfaits">
          {offre.cartes.map((carte) => (
            <article
              key={carte.id}
              className={carte.misEnAvant ? "forfait forfait--avant" : "forfait"}
            >
              <h3 className="titre-section">{carte.nom}</h3>
              <p className="forfait__prix">
                {carte.prix}
                {carte.periode ? <span className="forfait__periode"> {carte.periode}</span> : null}
              </p>
              <p className="texte-aide m-0">{carte.ligne}</p>
            </article>
          ))}
        </div>
      </section>

      <section aria-labelledby="questions">
        <h2 id="questions" className="titre-section">
          Questions
        </h2>
        <dl className="landing__faq">
          {QUESTIONS_ACCUEIL.map((question) => (
            <div key={question.question}>
              <dt>{question.question}</dt>
              <dd>{question.reponse}</dd>
            </div>
          ))}
        </dl>
      </section>

      <section className="landing__appel surface" aria-labelledby="appel">
        <h2 id="appel" className="titre-section">
          {TITRE_APPEL}
        </h2>
        <p className="landing__sous">{DETAIL_APPEL}</p>
        <Link href={HREF_INSCRIPTION} prefetch={false} className="capsule landing__cta">
          {LIBELLE_CTA}
        </Link>
      </section>

      <footer className="landing__pied">
        <Link href="/" className="landing__pied-marque">
          La Belle Copie
        </Link>
        <nav aria-label="Pied de page">
          <ul>
            {LIENS_PIED.map((lien) => (
              <li key={lien.href}>
                <Link href={lien.href}>{lien.libelle}</Link>
              </li>
            ))}
          </ul>
        </nav>
      </footer>
    </div>
  );
}
