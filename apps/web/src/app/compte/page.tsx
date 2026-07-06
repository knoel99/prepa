"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { useAuth } from "@/components/AuthProvider";
import * as api from "@/lib/api";
import type { MonPlan } from "@/lib/types";

export default function PageCompte() {
  const { user, loading, setUser } = useAuth();
  const router = useRouter();
  const [plan, setPlan] = useState<MonPlan | null>(null);
  const [deco, setDeco] = useState(false);

  useEffect(() => {
    if (!loading && !user) router.replace("/connexion?suite=/compte");
  }, [user, loading, router]);

  useEffect(() => {
    if (!user) return;
    api.monPlan().then(setPlan).catch(() => setPlan(null));
  }, [user]);

  async function logout() {
    setDeco(true);
    try {
      await api.deconnecter();
      setUser(null);
      router.push("/");
    } finally {
      setDeco(false);
    }
  }

  if (loading || !user) {
    return (
      <div className="mx-auto max-w-3xl px-4 py-16">
        <div className="h-8 w-40 animate-pulse rounded bg-panel" />
      </div>
    );
  }

  const bas = plan !== null && plan.jetons <= 3;

  return (
    <div className="mx-auto max-w-3xl px-4 py-14">
      <p className="eyebrow">Compte</p>
      <h1 className="mt-3 font-serif text-3xl font-medium text-ink">
        Bonjour, {user.username}
      </h1>

      <div className="mt-8 grid gap-4 sm:grid-cols-2">
        {/* Jetons */}
        <div className="paper seyes flex flex-col justify-between rounded-lg p-6">
          <p className="eyebrow">Jetons du tuteur</p>
          <p
            className={`mt-2 font-serif text-5xl font-semibold tabular-nums ${
              bas ? "text-marge" : "text-ink"
            }`}
          >
            {plan ? plan.jetons : "—"}
          </p>
          <Link href="/tarifs" className="mono mt-4 text-[0.78rem] text-ink-2 hover:text-ink">
            {bas ? "Recharger →" : "Gérer mon offre →"}
          </Link>
        </div>

        {/* Offre */}
        <div className="paper flex flex-col gap-3 rounded-lg p-6">
          <div>
            <p className="eyebrow">Offre</p>
            <p className="mt-1 font-serif text-xl text-ink">
              {plan ? plan.offre.libelle : "—"}
            </p>
          </div>
          {user.filiere && (
            <div>
              <p className="eyebrow">Filière</p>
              <p className="mono mt-1 text-sm text-ink">{user.filiere}</p>
            </div>
          )}
          {plan?.periode_fin && (
            <div>
              <p className="eyebrow">Renouvellement</p>
              <p className="mono mt-1 text-sm text-ink">
                {new Date(plan.periode_fin).toLocaleDateString("fr-FR")}
              </p>
            </div>
          )}
        </div>
      </div>

      <div className="mt-6 flex flex-wrap gap-3">
        <Link href="/tuteur" className="btn btn--primary">
          Mes conversations
        </Link>
        <Link href="/epreuves" className="btn btn--ghost">
          Catalogue
        </Link>
        <Link href="/tarifs" className="btn btn--ghost">
          Changer d&apos;offre
        </Link>
        <button
          type="button"
          onClick={logout}
          disabled={deco}
          className="mono ml-auto self-center text-sm text-ink-2 hover:text-marge"
        >
          {deco ? "…" : "Déconnexion"}
        </button>
      </div>
    </div>
  );
}
