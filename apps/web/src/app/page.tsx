import type { Metadata } from "next";
import Link from "next/link";
import { permanentRedirect } from "next/navigation";

import { IconeFleche } from "@/components/IconesAccueil";
import { JsonLd } from "@/components/JsonLd";
import { LogoBanque } from "@/components/LogoBanque";
import { Pastille } from "@/components/Pastille";
import {
  CHAPO_ACCUEIL,
  HORS_LIGNE_RECENTES,
  HREF_CATALOGUE,
  HREF_METHODE,
  LIBELLE_LECTURE,
  PLACEHOLDER_RECHERCHE,
  TITRE_ACCUEIL,
  TITRE_CONCOURS,
  TITRE_PLUS_VUS,
  TITRE_RECENTES,
  VIDE_RECENTES,
  detailTuile,
  lireCatalogueAccueil,
  piecesEpreuve,
} from "@/lib/accueil";
import { lireAccueil, listerEpreuves } from "@/lib/api";
import { MENTION_LOGOS } from "@/lib/logos";
import { groupesTuiles, lireAccueilVues, plusVus, tuilesConcours } from "@/lib/tuiles";
import { formaterVues } from "@/lib/vues";
import type { EpreuveList } from "@/lib/types";
import { libelleBanque } from "@/lib/banques";
import { cibleAncienCatalogue } from "@/lib/filtres";
import { libelleFiliere } from "@/lib/filieres";
import { libelleMatiere } from "@/lib/libelleMatiere";
import { DESCRIPTION_SITE, donneesOrganisation, IMAGE_ACCUEIL_META, metaPage } from "@/lib/seo";
import { MARQUE } from "@/lib/marque";

export const metadata: Metadata = metaPage({
  titre: MARQUE,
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

  // Première page du catalogue (triée -annee) et agrégat des vues, en parallèle.
  const [page, brutVues] = await Promise.all([
    listerEpreuves().catch(() => null),
    lireAccueil().catch(() => null),
  ]);
  const { horsLigne, recentes } = lireCatalogueAccueil(page);
  const vues = lireAccueilVues(brutVues);
  const groupes = vues ? groupesTuiles(tuilesConcours(vues.concours)) : [];
  const lesPlusVus = vues ? plusVus(vues.plusVues) : [];
  // Avant les premières vues (déploiement), la section garde les épreuves récentes.
  const fiches: EpreuveList[] = lesPlusVus.length > 0 ? lesPlusVus : recentes;

  return (
    <div className="cadre accueil">
      <JsonLd data={donneesOrganisation()} />

      <section className="accueil__hero" aria-labelledby="accroche">
        <h1 id="accroche" className="accueil__titre">{TITRE_ACCUEIL}</h1>
        <p className="accueil__chapo">{CHAPO_ACCUEIL}</p>
        <form className="accueil__recherche" role="search" aria-label="Chercher dans les annales"
          action={HREF_CATALOGUE} method="get">
          <input className="champ" type="search" name="q" aria-label="Rechercher une épreuve"
            placeholder={PLACEHOLDER_RECHERCHE} enterKeyHint="search" />
          <button className="capsule" type="submit">Rechercher</button>
        </form>
        <Link href={HREF_CATALOGUE} className="lien accueil__lien">{LIBELLE_LECTURE}</Link>
      </section>

      <section className="accueil__bloc" aria-labelledby="recentes">
        <h2 id="recentes" className="accueil__h2">
          {lesPlusVus.length > 0 ? TITRE_PLUS_VUS : TITRE_RECENTES}
        </h2>
        {horsLigne ? (
          <p className="texte-aide accueil__message">{HORS_LIGNE_RECENTES}</p>
        ) : fiches.length === 0 ? (
          <p className="texte-aide accueil__message">{VIDE_RECENTES}</p>
        ) : (
          <ul className="accueil__fiches" role="list">
            {fiches.map((ep) => (
              <li key={ep.slug}>
                <Link href={`/epreuves/${ep.slug}`} className="accueil__fiche">
                  <span className="accueil__fiche-titre">{libelleMatiere(ep.matiere)}</span>
                  <IconeFleche className="accueil__fiche-fleche" />
                  <span className="accueil__fiche-meta">
                    {libelleBanque(ep.concours)} · {libelleFiliere(ep.filiere)} · {ep.annee}
                    {formaterVues(ep.nb_vues) ? ` · ${formaterVues(ep.nb_vues)}` : ""}
                  </span>
                  <span className="accueil__fiche-pieces">
                    {piecesEpreuve(ep).map((p) => (
                      <Pastille key={p.libelle} ton={p.ton}>
                        {p.libelle}
                      </Pastille>
                    ))}
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        )}
      </section>

      {groupes.length > 0 && (
        <details className="accueil__bloc accueil__concours" id="concours">
          <summary className="accueil__h2" id="concours-titre">{TITRE_CONCOURS}</summary>
          {groupes.map((groupe) => (
            <div key={groupe.id} className="tuiles">
              {groupes.length > 1 ? (
                <h3 id={`tuiles-${groupe.id}`} className="tuiles__famille">
                  {groupe.libelle}
                </h3>
              ) : null}
              <ul
                className="tuiles__liste"
                role="list"
                aria-labelledby={groupes.length > 1 ? `tuiles-${groupe.id}` : "concours-titre"}
              >
                {groupe.tuiles.map((tuile) => (
                  <li key={tuile.libelle}>
                    <Link href={tuile.href} className="tuile" data-concours={tuile.libelle}>
                      <LogoBanque concours={tuile.concours} />
                      <span className="tuile__nom">{tuile.libelle}</span>
                      <span className="tuile__detail">
                        {detailTuile(tuile.nbEpreuves, tuile.nbCorrigees, formaterVues(tuile.nbVues))}
                      </span>
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
          ))}
          <p className="tuiles__mention">{MENTION_LOGOS}</p>
        </details>
      )}

      <p className="accueil__methode" id="methode">
        <Link href={HREF_METHODE} className="lien">Comment les corrigés sont rédigés</Link>
      </p>
    </div>
  );
}
