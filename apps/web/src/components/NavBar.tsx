"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

function NavLink({ href, label }: { href: string; label: string }) {
  const pathname = usePathname();
  const active = pathname === href || pathname.startsWith(`${href}/`);
  return (
    <Link
      href={href}
      className={`font-serif text-[1.02rem] transition-colors ${
        active ? "text-encre" : "text-ink hover:text-encre"
      }`}
    >
      {label}
    </Link>
  );
}

export function NavBar() {
  return (
    <header className="sticky top-0 z-50 border-b border-rule bg-paper/95 backdrop-blur">
      <nav className="mx-auto flex max-w-5xl items-center justify-between gap-6 px-4 py-3">
        <Link href="/" className="group flex items-baseline gap-2">
          <span className="font-serif text-xl font-bold tracking-tight text-ink">
            La <em className="font-semibold">Belle</em> Copie
          </span>
          <span className="mono -translate-y-0.5 rounded-[3px] border border-[#c7cfec] px-1.5 py-0.5 text-[0.55rem] font-semibold uppercase tracking-[0.14em] text-encre">
            Bêta
          </span>
        </Link>

        <div className="flex items-center gap-6">
          <div className="hidden items-center gap-7 sm:flex">
            <NavLink href="/epreuves" label="Sujets et corrigés" />
            <NavLink href="/methode" label="Progresser avec l'IA" />
          </div>
          <Link href="/compte" className="btn btn--primary">
            Créer un compte
          </Link>
        </div>
      </nav>
    </header>
  );
}
