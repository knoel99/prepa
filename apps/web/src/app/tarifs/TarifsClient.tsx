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
      window.location.href = "/connexion?suite=/tarifs";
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
      <p className="mono mt-12 text-center text-marge">
        Tarifs indisponibles — API hors ligne.
      </p>
    );
  }

  return (
    <>
      <div className="mt-12 grid gap-5 sm:grid-cols-3">
        {offres.map((o) => {
          const vedette = o.code === "pro";
          return (
            <div
              key={o.code}
              className={`flex flex-col rounded-lg p-6 ${
                vedette
                  ? "paper border-2 !border-ink"
                  : "border border-rule bg-white"
              }`}
            >
              {vedette && (
                <span className="stamp mb-3 self-start">Recommandé</span>
              )}
              <h2 className="font-serif text-xl font-medium text-ink">{o.libelle}</h2>
              <p className="mt-3 font-serif text-4xl font-semibold tabular-nums text-ink">
                {o.est_gratuite ? "0 €" : `${o.prix_eur} €`}
                {!o.est_gratuite && (
                  <span className="mono text-sm font-normal text-ink-2"> /mois</span>
                )}
              </p>
              <p className="mono mt-3 text-[0.8rem] text-ink-2">
                {o.jetons_mensuels} jetons par mois
              </p>
              <ul className="mt-5 flex-1 space-y-2 text-sm text-ink-2">
                <li className="flex gap-2">
                  <span className="text-marge">✓</span> Catalogue illimité
                </li>
                <li className="flex gap-2">
                  <span className="text-marge">✓</span> Tuteur IA · 1 jeton / message
                </li>
              </ul>
              {o.est_gratuite ? (
                user ? (
                  <span className="mono mt-6 text-center text-[0.78rem] text-ink-2">
                    Offre par défaut
                  </span>
                ) : (
                  <Link href="/inscription" className="btn btn--ghost mt-6">
                    S&apos;inscrire
                  </Link>
                )
              ) : (
                <button
                  type="button"
                  onClick={() => souscrire(o.code)}
                  disabled={busy === o.code}
                  className="btn btn--primary mt-6"
                >
                  {busy === o.code ? "Redirection…" : "Souscrire"}
                </button>
              )}
            </div>
          );
        })}
      </div>
      {erreur && <p className="mono mt-6 text-center text-sm text-marge">{erreur}</p>}
    </>
  );
}
