import type { Metadata } from "next";
import Link from "next/link";
import { permanentRedirect } from "next/navigation";

import { ListeEpreuves } from "@/components/CarteEpreuve";
import { ListeSessions } from "@/components/SessionsEpreuves";
import { FiltresCatalogue } from "@/components/FiltresCatalogue";
import { IDS_RECHERCHE_BANDEAU } from "@/lib/accueil";
import {
  banqueSeule,
  etatReferencable,
  hrefFiltres,
  hrefPage,
  lireFiltres,
  serialiserFiltres,
  titreRecherche,
  toutSupprimer,
  type EtatFiltres,
} from "@/lib/filtres";
import { lireInstantane } from "@/lib/instantane";
import { MENTION_LOGOS } from "@/lib/logos";
import { MARQUE } from "@/lib/marque";
import { facettes, filtrer, numerosPages, paginer, regrouperSessions, TAILLE_PAGE_SESSIONS, trier } from "@/lib/recherche";
import { DESCRIPTION_CATALOGUE, TITRE_CATALOGUE, metaPage, numeroPage, premierParam } from "@/lib/seo";

/**
 * Catalogue `/epreuves`, partagé par deux routes : `page.tsx` (recherche libre `q`,
 * rendue à chaque requête) et `liste/[cle]/page.tsx` (filtres seuls, en ISR : le proxy
 * range les paramètres dans la clé, `lib/cleVue.ts`).
 */
export type ParametresCatalogue = Record<string, string | string[] | undefined>;

/**
 * Une recherche par banque, filière et session a sa page canonique (titre et
 * description propres, plan du site) ; les autres filtres pointent vers elle.
 * Une recherche par mot-clé ou sans résultat reste hors index.
 */
export async function metadataCatalogue(sp: ParametresCatalogue): Promise<Metadata> {
  const page = numeroPage(sp.page);
  const etat = lireFiltres(sp);
  const ref = etatReferencable(etat);
  const filtre = hrefFiltres(ref) !== hrefFiltres(toutSupprimer());
  const fiches = filtre || etat.q ? await lireInstantane() : null;
  const nombre = fiches ? filtrer(fiches, etat).length : null;
  const titre = filtre && fiches ? titreRecherche(ref, facettes(fiches, ref)) : TITRE_CATALOGUE;
  const n = fiches && filtre ? filtrer(fiches, ref).length : null;
  return metaPage({
    titre: page > 1 ? `${titre}, page ${page} — ${MARQUE}` : `${titre} — ${MARQUE}`,
    titreAbsolu: true,
    titrePartage: titre,
    description:
      n !== null
        ? `${titre}. ${n.toLocaleString("fr-FR")} ${n === 1 ? "épreuve" : "épreuves"} : sujets, rapports du jury et corrigés rédigés par IA, en lecture libre.`
        : DESCRIPTION_CATALOGUE,
    canonical: hrefPage(ref, page),
    noindex: Boolean(etat.q) || nombre === 0,
  });
}

/** Pagination numérotée : précédente, numéros (avec « … »), suivante. */
function Pagination({ etat, page, pages }: { etat: EtatFiltres; page: number; pages: number }) {
  if (pages <= 1) return null;
  return (
    <nav className="pagination" aria-label="Pages du catalogue">
      {page > 1 && (
        <Link href={hrefPage(etat, page - 1)} className="pagination__lien" rel="prev">
          <span aria-hidden="true">‹</span> Page précédente
        </Link>
      )}
      <ol className="pagination__numeros">
        {numerosPages(page, pages).map((n, i) => (
          <li key={n ?? `ellipse-${i}`}>
            {n === null ? (
              <span aria-hidden="true">…</span>
            ) : (
              <Link href={hrefPage(etat, n)} className="pagination__lien" aria-current={n === page ? "page" : undefined}
                aria-label={`Page ${n}`}>
                {n}
              </Link>
            )}
          </li>
        ))}
      </ol>
      {page < pages && (
        <Link href={hrefPage(etat, page + 1)} className="pagination__lien" rel="next">
          Page suivante <span aria-hidden="true">›</span>
        </Link>
      )}
    </nav>
  );
}

/** Page de résultats : instantané filtré, trié et paginé au rendu serveur. */
export async function PageCatalogue({ sp }: { sp: ParametresCatalogue }) {
  const etat = lireFiltres(sp);
  // Ancienne galerie : même adresse, vue Sessions.
  if (premierParam(sp.affichage) === "galerie") permanentRedirect(hrefPage(etat, numeroPage(sp.page)));
  const fiches = await lireInstantane();

  if (!fiches || fiches.length === 0) {
    return (
      <div className="cadre page-catalogue">
        <h1 className="titre-page">{TITRE_CATALOGUE}</h1>
        <p className="texte-aide m-0">Le catalogue est momentanément indisponible. Réessayez dans un instant.</p>
      </div>
    );
  }

  const resultats = trier(filtrer(fiches, etat), etat.tri);
  // La recherche du bandeau garde les filtres posés (sauf la page) : champs cachés rattachés à ses formulaires.
  const gardes = [...new URLSearchParams(serialiserFiltres({ ...etat, q: "" }))];
  const total = resultats.length;
  // Vue Sessions : on pagine les tuiles ; le compteur reste le nombre d'épreuves.
  const groupes = etat.affichage === "sessions" ? regrouperSessions(resultats) : null;
  const pageListe = paginer(resultats, numeroPage(sp.page));
  const pageSessions = groupes ? paginer(groupes, numeroPage(sp.page), TAILLE_PAGE_SESSIONS) : null;
  const { page, pages } = pageSessions ?? pageListe;
  const sansBanque = banqueSeule(etat) !== null;

  const menus = facettes(fiches, etat);

  // Ordre d'une page d'annonces : puces, titre qui décrit la recherche, nombre, cartes.
  return (
    <div className="cadre page-catalogue">
      {IDS_RECHERCHE_BANDEAU.flatMap((formulaire) =>
        gardes.map(([nom, valeur], index) => (
          <input key={`${formulaire}-${index}`} type="hidden" form={formulaire} name={nom} value={valeur} />
        )),
      )}
      <FiltresCatalogue etat={etat} facettes={menus} nombre={total} />
      <div className="resultats-catalogue">
        <h1 className="resultats-catalogue__titre">{titreRecherche(etat, menus)}</h1>
        <p className="resultats-catalogue__nombre">
          {total.toLocaleString("fr-FR")} {total === 1 ? "épreuve" : "épreuves"}
          {groupes ? ` en ${groupes.length.toLocaleString("fr-FR")} ${groupes.length === 1 ? "session" : "sessions"}` : null}
        </p>
      </div>
      {total === 0 ? (
        <div className="catalogue__etat-vide border-t border-filet">
          <p className="m-0">Aucune épreuve ne correspond à ces critères.</p>
          <Link href={hrefFiltres({ ...toutSupprimer(), affichage: etat.affichage })} className="bouton">
            Effacer les filtres
          </Link>
        </div>
      ) : (
        pageSessions ? (
          <ListeSessions groupes={pageSessions.elements} sansBanque={sansBanque} />
        ) : (
          <ListeEpreuves fiches={pageListe.elements} libelle="Épreuves" sansBanque={sansBanque}
            compacte={etat.affichage === "liste"} />
        )
      )}
      <Pagination etat={etat} page={page} pages={pages} />
      <p className="catalogue__mention-logos">{MENTION_LOGOS}</p>
    </div>
  );
}
