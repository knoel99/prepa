import type { Metadata } from "next";
import Link from "next/link";
import { permanentRedirect } from "next/navigation";

import { IconeCoche, IconeFleche, IconeUsage } from "@/components/IconesAccueil";
import { JsonLd } from "@/components/JsonLd";
import { LogoBanque } from "@/components/LogoBanque";
import { Pastille } from "@/components/Pastille";
import { SpecimenCorrige } from "@/components/SpecimenCorrige";
import {
  CHAPO_ACCUEIL,
  HORS_LIGNE_RECENTES,
  HREF_CATALOGUE,
  HREF_CONTRIBUER,
  HREF_SOUTENIR,
  LEAD_METHODE,
  LEGENDE_SORTIE,
  LIBELLE_CATALOGUE,
  LEAD_COMPTE,
  LEAD_CONCOURS,
  TITRE_CONCOURS,
  TITRE_PLUS_VUS,
  detailTuile,
  LIBELLE_CONTRIBUER,
  LIBELLE_DON,
  LIBELLE_LECTURE,
  LIMITES_ACCUEIL,
  MICRO_SOUTIEN,
  MODES_ACCUEIL,
  NOTE_MODES,
  PASTILLE_SORTIE,
  REPERES_ACCUEIL,
  SOURCES_CORRIGE,
  TITRE_ACCUEIL,
  TITRE_APPEL,
  TITRE_COMPTE,
  TITRE_LIMITES,
  TITRE_METHODE,
  TITRE_QUESTIONS,
  TITRE_RECENTES,
  TITRE_SORTIE,
  VIDE_RECENTES,
  DETAIL_APPEL,
  USAGES_COMPTE,
  lireCatalogueAccueil,
  lienSpecimen,
  piecesEpreuve,
  questionsAccueil,
  surtitreAccueil,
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
import { lireSpecimen } from "@/lib/specimenCorrige";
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
  const { horsLigne, nombre, recentes, guide } = lireCatalogueAccueil(page);
  const vues = lireAccueilVues(brutVues);
  const groupes = vues ? groupesTuiles(tuilesConcours(vues.concours)) : [];
  const lesPlusVus = vues ? plusVus(vues.plusVues) : [];
  // Avant les premières vues (déploiement), la section garde les épreuves récentes.
  const fiches: EpreuveList[] = lesPlusVus.length > 0 ? lesPlusVus : recentes;
  const specimen = lireSpecimen();

  return (
    <div className="cadre accueil">
      <JsonLd data={donneesOrganisation()} />

      <section
        className={specimen ? "accueil__hero" : "accueil__hero accueil__hero--seul"}
        aria-labelledby="accroche"
      >
        <div className="accueil__accroche">
          <p className="accueil__sur">{surtitreAccueil(nombre)}</p>
          <h1 id="accroche" className="accueil__titre">
            {TITRE_ACCUEIL}
          </h1>
          <p className="accueil__chapo">{CHAPO_ACCUEIL}</p>
          <div className="accueil__actions">
            <Link href={HREF_CATALOGUE} className="capsule accueil__cta">
              {LIBELLE_LECTURE}
            </Link>
            <Link href={HREF_CONTRIBUER} className="bouton accueil__cta accueil__cta--second">
              {LIBELLE_CONTRIBUER}
            </Link>
          </div>
          <ul className="accueil__reperes" role="list">
            {REPERES_ACCUEIL.map((texte) => (
              <li key={texte}>
                <IconeCoche />
                {texte}
              </li>
            ))}
          </ul>
        </div>
        {specimen ? <SpecimenCorrige specimen={specimen} lien={lienSpecimen(guide)} /> : null}
      </section>

      {groupes.length > 0 ? (
        <section className="accueil__bloc" id="concours" aria-labelledby="concours-titre">
          <div className="accueil__tete">
            <h2 id="concours-titre" className="accueil__h2">
              {TITRE_CONCOURS}
            </h2>
            <Link href={HREF_CATALOGUE} className="lien accueil__lien">
              {LIBELLE_CATALOGUE}
            </Link>
          </div>
          <p className="accueil__lead">{LEAD_CONCOURS}</p>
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
        </section>
      ) : null}

      <section className="accueil__bloc" aria-labelledby="recentes">
        <div className="accueil__tete">
          <h2 id="recentes" className="accueil__h2">
            {lesPlusVus.length > 0 ? TITRE_PLUS_VUS : TITRE_RECENTES}
          </h2>
          <Link href={HREF_CATALOGUE} className="lien accueil__lien">
            {LIBELLE_CATALOGUE}
          </Link>
        </div>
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

      <section className="accueil__bloc" id="methode" aria-labelledby="methode-titre">
        <h2 id="methode-titre" className="accueil__h2">
          {TITRE_METHODE}
        </h2>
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
                      <h3 className="flux__titre">{p.titre}</h3>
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
                <h3 className="flux__titre">{TITRE_SORTIE}</h3>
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
          <h3 id="limites-titre" className="limites__titre">
            {TITRE_LIMITES}
          </h3>
          <ul className="limites__liste" role="list">
            {LIMITES_ACCUEIL.map((l) => (
              <li key={l.titre}>
                <b>{l.titre}</b> {l.detail}
              </li>
            ))}
          </ul>
        </aside>
      </section>

      <section className="accueil__bloc accueil__compte" aria-labelledby="compte">
        <div className="accueil__compte-tete">
          <h2 id="compte" className="accueil__h2">
            {TITRE_COMPTE}
          </h2>
          <p className="accueil__lead">{LEAD_COMPTE}</p>
        </div>
        <ul className="usages" role="list">
          {USAGES_COMPTE.map((u) => (
            <li key={u.id} className="usages__item">
              <IconeUsage id={u.id} className="usages__icone" />
              <h3 className="usages__titre">{u.titre}</h3>
              <p className="usages__texte">{u.detail}</p>
              {u.lien ? (
                <Link href={u.lien.href} className="lien usages__lien">
                  {u.lien.libelle}
                </Link>
              ) : null}
            </li>
          ))}
        </ul>
        <div className="accueil__compte-action">
          <div className="accueil__actions">
            <Link href={HREF_SOUTENIR} className="capsule accueil__cta">
              {LIBELLE_DON}
            </Link>
          </div>
          <p className="accueil__micro">{MICRO_SOUTIEN}</p>
        </div>
      </section>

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

      <section className="accueil__appel" aria-labelledby="appel">
        <div>
          <h2 id="appel" className="accueil__h2">
            {TITRE_APPEL}
          </h2>
          <p className="accueil__lead">{DETAIL_APPEL}</p>
        </div>
        <div className="accueil__actions">
          <Link href={HREF_CATALOGUE} className="capsule accueil__cta">
            {LIBELLE_LECTURE}
          </Link>
          <Link href={HREF_SOUTENIR} className="lien accueil__second">
            {LIBELLE_DON}
          </Link>
        </div>
      </section>
    </div>
  );
}
