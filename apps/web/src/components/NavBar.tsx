import Link from "next/link";

export function NavBar() {
  return (
    <header className="sticky top-0 z-50 border-b border-rule bg-paper/90 backdrop-blur supports-[backdrop-filter]:bg-paper/75">
      <nav className="mx-auto flex max-w-6xl items-center justify-between gap-6 px-4 py-3">
        <Link href="/" className="group flex items-baseline gap-2" aria-label="La Belle Copie — accueil">
          <span className="font-serif text-xl font-bold tracking-tight text-ink">
            La <em className="font-semibold text-encre">Belle</em> Copie
          </span>
          <span className="mono -translate-y-0.5 rounded-[3px] border border-[#c7cfec] px-1.5 py-0.5 text-[0.55rem] font-semibold uppercase tracking-[0.14em] text-encre">
            Bêta
          </span>
        </Link>

        <div className="flex items-center gap-5 sm:gap-7">
          <Link href="/" className="nav-lien">
            Catalogue
          </Link>
          <Link href="/methode" className="nav-lien">
            Méthode
          </Link>
        </div>
      </nav>
    </header>
  );
}
