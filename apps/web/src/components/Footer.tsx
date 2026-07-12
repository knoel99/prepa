import Link from "next/link";

export function Footer() {
  return (
    <footer className="mt-24 border-t border-rule bg-nuit text-[#9ba1b5]">
      <div className="mx-auto grid max-w-5xl gap-8 px-4 py-12 sm:grid-cols-[1.5fr_1fr]">
        <div>
          <div className="flex items-baseline gap-2">
            <span className="font-serif text-lg font-bold text-white">
              La <em className="font-semibold">Belle</em> Copie
            </span>
            <span className="mono rounded-[3px] border border-[#3a4056] px-1.5 py-0.5 text-[0.5rem] font-semibold uppercase tracking-[0.14em] text-[#e77b6d]">
              Bêta
            </span>
          </div>
          <p className="mt-3 max-w-sm text-sm leading-relaxed text-[#c9cddc]">
            Sujets, rapports de jury et corrigés IA — rédigés au programme du bon
            millésime, relus à l&apos;aune des rapports. Lecture libre, sans compte,
            Markdown/LaTeX copiable en un clic.
          </p>
        </div>

        <nav className="flex flex-col gap-2 text-sm">
          <span className="mono mb-1 text-[0.68rem] font-semibold uppercase tracking-[0.14em] text-[#6b7288]">
            Explorer
          </span>
          <Link href="/epreuves" className="text-[#e8eaf2] hover:text-[#e77b6d]">
            Sujets et corrigés
          </Link>
          <Link href="/methode" className="text-[#e8eaf2] hover:text-[#e77b6d]">
            Progresser avec l&apos;IA
          </Link>
          <Link href="/compte" className="text-[#e8eaf2] hover:text-[#e77b6d]">
            Créer un compte
          </Link>
        </nav>
      </div>
      <div className="border-t border-[#262c3e]">
        <p className="mx-auto max-w-5xl px-4 py-4 text-xs leading-relaxed text-[#6b7288]">
          Corpus X / X-ENS · MP · 2010–2026 — autres banques en cours d&apos;ingestion.
          Pare-feu doctrinal : une épreuve ne se réfère qu&apos;aux rapports de sa propre
          banque. Les énoncés ne sont pas rehébergés : chaque épreuve renvoie au PDF
          officiel de sa banque ; les rapports de jury reproduits le sont au titre du
          CRPA, avec attribution. Les copies IA sont signalées comme telles — le mot
          « corrigé » se mérite.
        </p>
      </div>
    </footer>
  );
}
