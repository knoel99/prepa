import Link from "next/link";

import { lireSessionPublique } from "@/lib/session";

import { LienRail } from "./LienRail";

export async function Rail() {
  const session = await lireSessionPublique();

  return (
    <header className="rail">
      <Link href="/" className="rail__marque">
        La Belle Copie
      </Link>
      <nav className="rail__nav" aria-label="Navigation principale">
        <LienRail href="/" section="catalogue">
          Catalogue
        </LienRail>
        <LienRail href="/entrainement" section="entrainement">
          S&apos;entraîner
        </LienRail>
        <LienRail href="/methode" section="methode">
          Méthode
        </LienRail>
        {session ? (
          <LienRail href="/compte/depots" section="depots">
            Mes dépôts
          </LienRail>
        ) : null}
      </nav>
      <nav className="rail__bas" aria-label="Compte">
        {session ? (
          <LienRail href="/compte" section="compte">
            Compte
          </LienRail>
        ) : (
          <>
            <LienRail href="/compte/connexion" section="connexion">
              Connexion
            </LienRail>
            <LienRail href="/compte/inscription" section="inscription">
              Inscription
            </LienRail>
          </>
        )}
      </nav>
    </header>
  );
}
