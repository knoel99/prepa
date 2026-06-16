"use client";

import Link from "next/link";
import { useState } from "react";
import type { Offre } from "@/lib/types";
import { useAuth } from "@/components/AuthProvider";
import * as api from "@/lib/api";

export function TarifsClient({ offres }: { offres: Offre[] }) {
  const { user } = useAuth();
  const [busy, setBusy] = useState<string | null>(null);
  const [erreur, setErreur] = useState<string | null>(null);

  async function souscrire(code: string) {
    if (!user) {
      window.location.href = "/connexion";
      return;
    }
    if (code === "gratuit") return;
    setBusy(code);
    setErreur(null);
    try {
      await api.amorcerCsrf();
      const { url } = await api.ouvrirCheckout(code);
      window.location.href = url;
    } catch (err) {
      setErreur(err instanceof Error ? err.message : "Paiement indisponible.");
      setBusy(null);
    }
  }

  if (offres.length === 0) {
    return (
      <p className="mt-12 text-center text-stone-500">
        Tarifs indisponibles (API hors ligne).
      </p>
    );
  }

  return (
    <>
      <div className="mt-12 grid gap-6 sm:grid-cols-3">
        {offres.map((o) => (
          <div
            key={o.code}
            className={`flex flex-col rounded-xl border p-6 ${
              o.code === "pro"
                ? "border-stone-900 ring-2 ring-stone-900"
                : "border-stone-200 bg-white"
            }`}
          >
            <h2 className="text-lg font-semibold">{o.libelle}</h2>
            <p className="mt-2 text-3xl font-bold text-stone-900">
              {o.est_gratuite ? "0 €" : `${o.prix_eur} €`}
              {!o.est_gratuite && (
                <span className="text-sm font-normal text-stone-500">/mois</span>
              )}
            </p>
            <p className="mt-4 text-sm text-stone-600">
              {o.jetons_mensuels} jetons par mois
            </p>
            <ul className="mt-4 flex-1 space-y-2 text-sm text-stone-600">
              <li>Catalogue illimité</li>
              <li>Tuteur IA (1 jeton / message)</li>
            </ul>
            {o.est_gratuite ? (
              user ? (
                <span className="mt-6 text-center text-sm text-stone-500">
                  Offre actuelle par défaut
                </span>
              ) : (
                <Link
                  href="/inscription"
                  className="mt-6 block rounded-md border border-stone-300 py-2.5 text-center text-sm font-medium"
                >
                  S&apos;inscrire gratuitement
                </Link>
              )
            ) : (
              <button
                type="button"
                onClick={() => souscrire(o.code)}
                disabled={busy === o.code}
                className="mt-6 rounded-md bg-stone-900 py-2.5 text-sm font-medium text-white disabled:opacity-50"
              >
                {busy === o.code ? "Redirection…" : "Souscrire"}
              </button>
            )}
          </div>
        ))}
      </div>
      {erreur && (
        <p className="mt-6 text-center text-sm text-red-700">{erreur}</p>
      )}
    </>
  );
}