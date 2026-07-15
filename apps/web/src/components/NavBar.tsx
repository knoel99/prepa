"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

const LIENS = [
  { href: "/", label: "Catalogue" },
  { href: "/methode", label: "Méthode" },
];

/** Dock flottant : la capsule de verre qui porte la marque et la navigation. */
export function NavBar() {
  const pathname = usePathname();

  return (
    <header className="fixed inset-x-0 top-3 z-50 flex justify-center px-3">
      <nav
        className="verre flex w-full max-w-5xl items-center justify-between gap-6 !rounded-full px-5 py-2.5"
        aria-label="Navigation principale"
      >
        <Link href="/" className="flex items-baseline gap-2" aria-label="La Belle Copie — accueil">
          <span className="font-display text-[1.05rem] font-semibold tracking-tight text-craie">
            La <em className="font-medium text-encre not-italic sm:italic">Belle</em> Copie
          </span>
          <span className="mono hidden -translate-y-0.5 rounded-full border border-white/20 px-1.5 py-0.5 text-[0.52rem] font-semibold uppercase tracking-[0.16em] text-brume sm:inline">
            Bêta
          </span>
        </Link>

        <div className="flex items-center gap-5 sm:gap-7">
          {LIENS.map((l) => (
            <Link
              key={l.href}
              href={l.href}
              className="dock-lien"
              aria-current={pathname === l.href ? "page" : undefined}
            >
              {l.label}
            </Link>
          ))}
        </div>
      </nav>
    </header>
  );
}
