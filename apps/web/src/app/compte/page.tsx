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
    if (!loading && !user) router.replace("/connexion");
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
      <div className="mx-auto max-w-lg px-4 py-16">
        <div className="h-8 w-40 animate-pulse rounded bg-stone-100" />
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-lg px-4 py-16">
      <h1 className="font-serif text-2xl font-semibold text-stone-900">
        Mon compte
      </h1>
      <dl className="mt-8 space-y-4 rounded-lg border border-stone-200 bg-white p-6">
        <div>
          <dt className="text-sm text-stone-500">Identifiant</dt>
          <dd className="font-medium">{user.username}</dd>
        </div>
        {user.email && (
          <div>
            <dt className="text-sm text-stone-500">E-mail</dt>
            <dd>{user.email}</dd>
          </div>
        )}
        {user.filiere && (
          <div>
            <dt className="text-sm text-stone-500">Filière</dt>
            <dd>{user.filiere}</dd>
          </div>
        )}
        {plan && (
          <>
            <div>
              <dt className="text-sm text-stone-500">Offre</dt>
              <dd className="font-medium">{plan.offre.libelle}</dd>
            </div>
            <div>
              <dt className="text-sm text-stone-500">Jetons restants</dt>
              <dd className="text-2xl font-semibold text-amber-800">{plan.jetons}</dd>
            </div>
            {plan.periode_fin && (
              <div>
                <dt className="text-sm text-stone-500">Fin de période</dt>
                <dd>
                  {new Date(plan.periode_fin).toLocaleDateString("fr-FR")}
                </dd>
              </div>
            )}
          </>
        )}
      </dl>
      <div className="mt-6 flex flex-wrap gap-3">
        <Link
          href="/tarifs"
          className="rounded-md bg-stone-900 px-4 py-2 text-sm font-medium text-white"
        >
          Changer d&apos;offre
        </Link>
        <Link
          href="/tuteur"
          className="rounded-md border border-stone-300 px-4 py-2 text-sm font-medium"
        >
          Mes conversations
        </Link>
        <button
          type="button"
          onClick={logout}
          disabled={deco}
          className="rounded-md px-4 py-2 text-sm text-stone-600 hover:text-stone-900"
        >
          Déconnexion
        </button>
      </div>
    </div>
  );
}