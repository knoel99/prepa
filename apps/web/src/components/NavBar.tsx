import Link from "next/link";

import { lireSessionPublique } from "@/lib/session";

import { BoutonNavigation } from "./BoutonNavigation";

export async function NavBar() {
  const session = await lireSessionPublique();

  return (
    <header className="border-b border-neutral-200">
      <div className="mx-auto flex max-w-3xl flex-wrap items-center justify-between gap-x-4 gap-y-2 px-4 py-3 sm:px-6">
        <Link href="/" className="text-lg tracking-tight">
          La Belle Copie
        </Link>
        <nav className="entete-compte" aria-label="Compte">
          {session ? (
            <BoutonNavigation href="/compte">Compte</BoutonNavigation>
          ) : (
            <>
              <BoutonNavigation href="/compte/inscription">Inscription</BoutonNavigation>
              <BoutonNavigation href="/compte/connexion">Connexion</BoutonNavigation>
            </>
          )}
        </nav>
      </div>
    </header>
  );
}
