import type { Metadata } from "next";
import Link from "next/link";

import { ListeEpreuves } from "@/components/CarteEpreuve";
import { FiltresCatalogue } from "@/components/FiltresCatalogue";
import { IDS_RECHERCHE_BANDEAU } from "@/lib/accueil";
import {
  banqueSeule,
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
import { derniereSession, facettes, filtrer, numerosPages, paginer, trier } from "@/lib/recherche";
import { DESCRIPTION_CATALOGUE, TITRE_CATALOGUE, metaPage, numeroPage } from "@/lib/seo";

type Props = { searchParams: Promise<Record<string, string | string[] | undefined>> };

export async function generateMetadata({ searchParams }: Props): Promise<Metadata> {
  const page = numeroPage((await searchParams).page);
  return metaPage({
    titre: page > 1 ? `${TITRE_CATALOGUE}, page ${page} — ${MARQUE}` : `${TITRE_CATALOGUE} — ${MARQUE}`,
    titreAbsolu: true,
    description: DESCRIPTION_CATALOGUE,
    canonical: page > 1 ? `/epreuves?page=${page}` : "/epreuves",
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
export default async function Catalogue({ searchParams }: Props) {
  const sp = await searchParams;
  const etat = lireFiltres(sp);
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
  const { elements, page, pages, total } = paginer(resultats, numeroPage(sp.page));

  const menus = facettes(fiches, etat);

  // Ordre d'une page d'annonces : puces, titre qui décrit la recherche, nombre, cartes.
  return (
    <div className="cadre page-catalogue">
      {IDS_RECHERCHE_BANDEAU.flatMap((formulaire) =>
        gardes.map(([nom, valeur], index) => (
          <input key={`${formulaire}-${index}`} type="hidden" form={formulaire} name={nom} value={valeur} />
        )),
      )}
      <FiltresCatalogue etat={etat} facettes={menus} nombre={total} page={page} />
      <div className="resultats-catalogue">
        <h1 className="resultats-catalogue__titre">{titreRecherche(etat, menus)}</h1>
        <p className="resultats-catalogue__nombre">{total.toLocaleString("fr-FR")} {total === 1 ? "épreuve" : "épreuves"}</p>
      </div>
      {elements.length === 0 ? (
        <div className="catalogue__etat-vide border-t border-filet">
          <p className="m-0">Aucune épreuve ne correspond à ces critères.</p>
          <Link href={hrefFiltres({ ...toutSupprimer(), affichage: etat.affichage })} className="bouton">
            Effacer les filtres
          </Link>
        </div>
      ) : (
        <ListeEpreuves fiches={elements} galerie={etat.affichage === "galerie"} libelle="Épreuves"
          recente={derniereSession(fiches)} sansBanque={banqueSeule(etat) !== null} />
      )}
      <Pagination etat={etat} page={page} pages={pages} />
      <p className="catalogue__mention-logos">{MENTION_LOGOS}</p>
    </div>
  );
}
