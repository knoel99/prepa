"use client";

import Link from "next/link";
import { useAuth } from "./AuthProvider";
import { JetonsBadge } from "./JetonsBadge";

export function NavBar() {
  const { user, loading } = useAuth();

  return (
    <header className="border-b border-stone-200 bg-white/90 backdrop-blur sticky top-0 z-50">
      <nav className="mx-auto flex max-w-5xl items-center justify-between gap-4 px-4 py-3">
        <Link href="/" className="font-semibold tracking-tight text-stone-900">
          prepa
        </Link>
        <div className="flex items-center gap-4 text-sm">
          <Link href="/epreuves" className="text-stone-600 hover:text-stone-900">
            Catalogue
          </Link>
          <Link href="/tarifs" className="text-stone-600 hover:text-stone-900">
            Tarifs
          </Link>
          {user && (
            <Link href="/tuteur" className="text-stone-600 hover:text-stone-900">
              Tuteur
            </Link>
          )}
          {!loading && user ? (
            <>
              <JetonsBadge />
              <Link href="/compte" className="text-stone-600 hover:text-stone-900">
                {user.username}
              </Link>
            </>
          ) : !loading ? (
            <Link
              href="/connexion"
              className="rounded-md bg-stone-900 px-3 py-1.5 text-white hover:bg-stone-700"
            >
              Connexion
            </Link>
          ) : null}
        </div>
      </nav>
    </header>
  );
}