import Link from "next/link";

import { HREF_CONTRIBUER, HREF_SOUTENIR, LIBELLE_CONTRIBUER, LIBELLE_SOUTENIR } from "@/lib/accueil";
import { LIENS_LEGAUX } from "@/lib/pagesLegales";
import type { ChoixTheme } from "@/lib/theme";

import { ThemePied } from "./ThemePied";

/**
 * Liens du site et légaux, puis le thème (il a quitté le bandeau au bureau).
 * « Soutenir » seulement si un lien de don est configuré ; /soutenir reste accessible par URL.
 */
export function PiedDePage({ theme, soutenir }: { theme: ChoixTheme; soutenir: boolean }) {
  const liens = [
    { href: HREF_CONTRIBUER, libelle: LIBELLE_CONTRIBUER },
    ...(soutenir ? [{ href: HREF_SOUTENIR, libelle: LIBELLE_SOUTENIR }] : []),
    ...LIENS_LEGAUX,
  ];
  return (
    <footer className="coque__pied">
      <nav aria-label="Pied de page">
        <ul className="pied__liens">
          {liens.map((lien) => (
            <li key={lien.href}>
              <Link href={lien.href} prefetch={false} className="lien">
                {lien.libelle}
              </Link>
            </li>
          ))}
        </ul>
      </nav>
      <ThemePied theme={theme} />
    </footer>
  );
}
