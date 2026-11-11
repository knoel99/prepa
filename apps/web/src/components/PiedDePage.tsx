import Link from "next/link";

import { HREF_CONTRIBUER, HREF_SOUTENIR } from "@/lib/accueil";
import { LIENS_LEGAUX } from "@/lib/pagesLegales";
import type { ChoixTheme } from "@/lib/theme";

import { ThemePied } from "./ThemePied";

const LIENS_PIED = [
  { href: HREF_CONTRIBUER, libelle: "Contribuer" },
  { href: HREF_SOUTENIR, libelle: "Soutenir" },
  ...LIENS_LEGAUX,
] as const;

/** Liens du site et légaux, puis le thème (il a quitté le bandeau au bureau). */
export function PiedDePage({ theme }: { theme: ChoixTheme }) {
  return (
    <footer className="coque__pied">
      <nav aria-label="Pied de page">
        <ul className="pied__liens">
          {LIENS_PIED.map((lien) => (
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
