import Link from "next/link";

import { LIENS_LEGAUX } from "@/lib/pagesLegales";

export function PiedDePage() {
  return (
    <footer className="coque__pied">
      <nav aria-label="Informations légales">
        <ul className="pied__liens">
          {LIENS_LEGAUX.map((lien) => (
            <li key={lien.href}>
              <Link href={lien.href} prefetch={false} className="lien">
                {lien.libelle}
              </Link>
            </li>
          ))}
        </ul>
      </nav>
    </footer>
  );
}
