import Link from "next/link";

import {
  HREF_CONTRIBUER,
  HREF_METHODE,
  HREF_SOUTENIR,
  HREF_STATISTIQUES,
  LIBELLE_CONTRIBUER,
  LIBELLE_SOUTENIR,
} from "@/lib/accueil";
import { hrefFiltres, toutSupprimer } from "@/lib/filtres";
import { MARQUE } from "@/lib/marque";
import { LIENS_LEGAUX } from "@/lib/pagesLegales";
import type { ColonnePied } from "@/lib/recherche";

/**
 * Pied de page à la façon des petites annonces : une colonne par famille (intitulé en
 * capitales → la famille, puis ses concours), calculée depuis l'instantané, puis les
 * liens du site. « Soutenir » seulement si un lien de don est configuré.
 */
export function PiedDePage({ soutenir, colonnes }: { soutenir: boolean; colonnes: readonly ColonnePied[] }) {
  const liens = [
    { href: HREF_CONTRIBUER, libelle: LIBELLE_CONTRIBUER },
    { href: HREF_METHODE, libelle: "Méthode" },
    { href: HREF_STATISTIQUES, libelle: "Statistiques" },
    ...LIENS_LEGAUX,
    ...(soutenir ? [{ href: HREF_SOUTENIR, libelle: LIBELLE_SOUTENIR }] : []),
  ];
  return (
    <footer className="pied">
      {colonnes.length > 0 ? (
        <nav aria-label="Concours par catégorie" className="pied__colonnes">
          {colonnes.map((colonne) => (
            <section key={colonne.id} className="pied__colonne">
              <h2 className="pied__famille">
                <Link href={hrefFiltres({ ...toutSupprimer(), famille: colonne.id })} prefetch={false}>
                  {colonne.libelle}
                </Link>
              </h2>
              <ul role="list">
                {colonne.concours.map((concours) => (
                  <li key={concours}>
                    <Link href={hrefFiltres({ ...toutSupprimer(), famille: colonne.id, concours: [concours] })}
                      prefetch={false}>
                      {concours}
                    </Link>
                  </li>
                ))}
              </ul>
            </section>
          ))}
        </nav>
      ) : null}
      <nav aria-label="Pied de page" className="pied__bas">
        <ul className="pied__liens" role="list">
          {liens.map((lien) => (
            <li key={lien.href}>
              <Link href={lien.href} prefetch={false}>
                {lien.libelle}
              </Link>
            </li>
          ))}
        </ul>
        <p className="pied__marque">{MARQUE}</p>
      </nav>
    </footer>
  );
}
