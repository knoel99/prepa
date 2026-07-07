import Link from "next/link";

export function Footer() {
  return (
    <footer className="mt-24 border-t border-rule">
      <div className="mx-auto grid max-w-5xl gap-8 px-4 py-12 sm:grid-cols-[1.5fr_1fr_1fr]">
        <div>
          <div className="flex items-baseline gap-1.5">
            <span className="font-serif text-lg font-semibold text-ink">prepa</span>
            <span className="mono text-[0.55rem] uppercase tracking-[0.2em] text-marge">
              X·ENS
            </span>
          </div>
          <p className="mt-3 max-w-xs text-sm leading-relaxed text-ink-2">
            Copies IA et corrigés d&apos;épreuves X / X-ENS, écrits au programme
            officiel et calés sur les rapports de jury.
          </p>
        </div>

        <nav className="flex flex-col gap-2 text-sm">
          <span className="eyebrow mb-1">Étudier</span>
          <Link href="/epreuves" className="text-ink-2 hover:text-ink">
            Catalogue
          </Link>
          <Link href="/methode" className="text-ink-2 hover:text-ink">
            Méthode
          </Link>
          <Link href="/tuteur" className="text-ink-2 hover:text-ink">
            Tuteur IA
          </Link>
          <Link href="/tarifs" className="text-ink-2 hover:text-ink">
            Tarifs
          </Link>
        </nav>

        <nav className="flex flex-col gap-2 text-sm">
          <span className="eyebrow mb-1">Compte</span>
          <Link href="/connexion" className="text-ink-2 hover:text-ink">
            Connexion
          </Link>
          <Link href="/inscription" className="text-ink-2 hover:text-ink">
            Inscription
          </Link>
        </nav>
      </div>
      <div className="border-t border-rule">
        <p className="mx-auto max-w-5xl px-4 py-4 text-xs text-ink-2">
          Corpus X / X-ENS · filière MP · 2010–2024. Pare-feu doctrinal : une
          épreuve de l&apos;X ne se réfère qu&apos;à du matériau X / X-ENS.
        </p>
      </div>
    </footer>
  );
}
