import type { Metadata } from "next";
import Link from "next/link";

import { ListeEpreuves } from "@/components/CarteEpreuve";
import { JsonLd } from "@/components/JsonLd";
import { LogoBanque } from "@/components/LogoBanque";
import {
  CHAPO_ACCUEIL,
  HORS_LIGNE_RECENTES,
  HREF_CATALOGUE,
  HREF_METHODE,
  LIBELLE_LECTURE,
  TITRE_ACCUEIL,
  TITRE_CATEGORIES,
  TITRE_CONCOURS,
  TITRE_RECENTES,
  VIDE_RECENTES,
  detailTuile,
} from "@/lib/accueil";
import { FAMILLES } from "@/lib/banques";
import { hrefFiltres, toutSupprimer } from "@/lib/filtres";
import { lireInstantane } from "@/lib/instantane";
import { MENTION_LOGOS } from "@/lib/logos";
import { MARQUE } from "@/lib/marque";
import { effectifsFamilles, recentes, tuilesConcours } from "@/lib/recherche";
import { DESCRIPTION_SITE, donneesOrganisation, IMAGE_ACCUEIL_META, metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: MARQUE,
  titreAbsolu: true,
  description: DESCRIPTION_SITE,
  canonical: "/",
  image: IMAGE_ACCUEIL_META,
});

export default async function Accueil() {
  // Page statique régénérée chaque minute (cache de l'instantané).
  // ponytail : prérendue au build sans l'API (réseau privé absent au build Render), elle
  // montre « hors ligne » jusqu'à la première régénération après un déploiement ; passer
  // en rendu à la demande si c'est gênant.
  const fiches = await lireInstantane();
  const categories = fiches ? effectifsFamilles(fiches) : [];
  const tuiles = fiches ? tuilesConcours(fiches) : [];
  const groupes = [
    ...FAMILLES.map(({ id, libelle }) => ({ id, libelle, tuiles: tuiles.filter((t) => t.famille === id) })),
    { id: "autres", libelle: "Autres concours", tuiles: tuiles.filter((t) => !t.famille) },
  ].filter((groupe) => groupe.tuiles.length > 0);
  const dernieres = fiches ? recentes(fiches) : [];

  return (
    <div className="cadre accueil">
      <JsonLd data={donneesOrganisation()} />

      <section className="accueil__hero" aria-labelledby="accroche">
        <h1 id="accroche" className="accueil__titre">{TITRE_ACCUEIL}</h1>
        <p className="accueil__chapo">{CHAPO_ACCUEIL}</p>
        <form className="accueil__recherche" role="search" aria-label="Chercher dans les annales"
          action={HREF_CATALOGUE} method="get">
          <input className="champ" type="search" name="q" aria-label="Rechercher une épreuve"
            placeholder="Concours, matière, année… (ex. centrale physique)" enterKeyHint="search" />
          <button className="capsule" type="submit">Rechercher</button>
        </form>
        <Link href={HREF_CATALOGUE} className="lien accueil__lien">{LIBELLE_LECTURE}</Link>
      </section>

      {categories.length > 0 && (
        <section className="accueil__bloc" aria-labelledby="categories">
          <h2 id="categories" className="accueil__h2">{TITRE_CATEGORIES}</h2>
          <ul className="categories" role="list">
            {categories.map((categorie) => (
              <li key={categorie.id}>
                <Link href={hrefFiltres({ ...toutSupprimer(), famille: categorie.id })} className="categorie"
                  data-famille={categorie.id}>
                  <span className="categorie__nom">{categorie.libelle}</span>
                  <span className="categorie__detail">{detailTuile(categorie.nombre, categorie.corrigees)}</span>
                </Link>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section className="accueil__bloc" aria-labelledby="recentes">
        <h2 id="recentes" className="accueil__h2">{TITRE_RECENTES}</h2>
        {!fiches ? (
          <p className="texte-aide accueil__message">{HORS_LIGNE_RECENTES}</p>
        ) : dernieres.length === 0 ? (
          <p className="texte-aide accueil__message">{VIDE_RECENTES}</p>
        ) : (
          <ListeEpreuves fiches={dernieres} galerie libelle={TITRE_RECENTES} />
        )}
      </section>

      {groupes.length > 0 && (
        <details className="accueil__bloc accueil__concours" id="concours">
          <summary className="accueil__h2" id="concours-titre">{TITRE_CONCOURS}</summary>
          {groupes.map((groupe) => (
            <div key={groupe.id} className="tuiles">
              {groupes.length > 1 ? (
                <h3 id={`tuiles-${groupe.id}`} className="tuiles__famille">{groupe.libelle}</h3>
              ) : null}
              <ul className="tuiles__liste" role="list"
                aria-labelledby={groupes.length > 1 ? `tuiles-${groupe.id}` : "concours-titre"}>
                {groupe.tuiles.map((tuile) => (
                  <li key={tuile.libelle}>
                    <Link
                      href={hrefFiltres({ ...toutSupprimer(), concours: [tuile.libelle], ...(tuile.famille ? { famille: tuile.famille } : {}) })}
                      className="tuile" data-concours={tuile.libelle}>
                      <LogoBanque concours={tuile.libelle} />
                      <span className="tuile__nom">{tuile.libelle}</span>
                      <span className="tuile__detail">{detailTuile(tuile.nombre, tuile.corrigees)}</span>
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
