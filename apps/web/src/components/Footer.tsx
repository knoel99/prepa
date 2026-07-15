import Link from "next/link";

export function Footer() {
  return (
    <footer className="mx-auto mt-24 w-full max-w-6xl px-4 pb-6">
      <div className="verre p-8">
        <div className="grid gap-8 sm:grid-cols-[1.5fr_1fr]">
          <div>
            <p className="font-display text-lg font-semibold text-craie">
              La <em className="font-medium text-encre">Belle</em> Copie
            </p>
            <p className="mt-3 max-w-sm text-sm leading-relaxed text-brume">
              Sujets, rapports de jury et corrigés IA — rédigés au programme du bon
              millésime, relus à l&apos;aune des rapports. Lecture libre, sans compte,
              Markdown/LaTeX copiable en un clic.
            </p>
          </div>

          <nav className="flex flex-col gap-2 text-sm" aria-label="Pied de page">
            <span className="eyebrow mb-1">Explorer</span>
            <Link href="/" className="w-fit text-craie transition hover:text-encre">
              Sujets et corrigés
            </Link>
            <Link href="/methode" className="w-fit text-craie transition hover:text-encre">
              La méthode
            </Link>
          </nav>
        </div>

        <p className="mt-8 border-t border-white/10 pt-5 text-xs leading-relaxed text-brume/70">
          Corpus X / X-ENS · MP · 2010–2026 — autres banques en cours d&apos;ingestion. Une
          épreuve ne se réfère qu&apos;aux rapports de sa propre banque. Les énoncés ne sont
          pas réhébergés : chaque épreuve renvoie au PDF officiel de sa banque ; les
          rapports de jury reproduits le sont au titre du CRPA, avec attribution. Les
          copies IA sont signalées comme telles — le mot « corrigé » se mérite.
        </p>
      </div>
    </footer>
  );
}
