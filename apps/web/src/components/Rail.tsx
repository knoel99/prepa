import Link from "next/link";

import { lireSessionPublique } from "@/lib/session";

import { LienRail } from "./LienRail";

export async function Rail() {
  const session = await lireSessionPublique();

  return (
    <div className="coque__chrome">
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
          <LienRail href="/tarifs" section="tarifs">
            Tarifs
          </LienRail>
          {session ? (
            <LienRail href="/compte/depots" section="depots">
              Mes dépôts
            </LienRail>
          ) : null}
        </nav>
      </header>
      <nav className="coque__compte" aria-label="Compte">
        {session ? (
          <LienRail href="/compte" section="compte">
            Compte
          </LienRail>
        ) : (
          <>
            <LienRail href="/compte/connexion" section="connexion">
              Connexion
            </LienRail>
            <LienRail href="/compte/inscription" section="inscription" miseEnAvant>
              Inscription
            </LienRail>
          </>
        )}
      </nav>
    </div>
  );
}
