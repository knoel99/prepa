"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

function NavLink({ href, label }: { href: string; label: string }) {
  const pathname = usePathname();
  const active = pathname === href || pathname.startsWith(`${href}/`);
  return (
    <Link
      href={href}
      className={`mono text-[0.8rem] tracking-wide transition-colors ${
        active ? "text-ink" : "text-ink-2 hover:text-ink"
      }`}
    >
      {label}
    </Link>
  );
}

export function NavBar() {
  return (
    <header className="sticky top-0 z-50 border-b border-rule bg-paper/85 backdrop-blur">
      <nav className="mx-auto flex max-w-5xl items-center justify-between gap-6 px-4 py-3">
        <Link href="/" className="group flex items-baseline gap-1.5">
          <span className="font-serif text-xl font-semibold tracking-tight text-ink">
            La Belle Copie
          </span>
          <span className="mono text-[0.6rem] uppercase tracking-[0.2em] text-marge">
            X·ENS
          </span>
        </Link>

        <div className="flex items-center gap-5">
          <NavLink href="/epreuves" label="Catalogue" />
          <NavLink href="/methode" label="Méthode" />
        </div>
      </nav>
    </header>
  );
}
