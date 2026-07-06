"use client";

import Link from "next/link";
import { FormEvent, Suspense, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import * as api from "@/lib/api";
import { useAuth } from "@/components/AuthProvider";

function FormulaireConnexion() {
  const router = useRouter();
  const sp = useSearchParams();
  const { setUser, refresh } = useAuth();
  const [erreur, setErreur] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const suite = sp.get("suite") || "/compte";

  async function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setErreur(null);
    setBusy(true);
    const fd = new FormData(e.currentTarget);
    try {
      await api.amorcerCsrf();
      const user = await api.connecter({
        username: String(fd.get("username")),
        password: String(fd.get("password")),
      });
      setUser(user);
      await refresh();
      router.push(suite);
    } catch (err) {
      setErreur(err instanceof Error ? err.message : "Identifiants invalides.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="mx-auto max-w-sm px-4 py-20">
      <p className="eyebrow">Compte</p>
      <h1 className="mt-3 font-serif text-3xl font-medium text-ink">Connexion</h1>
      <form onSubmit={submit} className="mt-8 space-y-5">
        <div>
          <label htmlFor="username" className="field-label">
            Identifiant
          </label>
          <input id="username" name="username" required autoComplete="username" className="field" />
        </div>
        <div>
          <label htmlFor="password" className="field-label">
            Mot de passe
          </label>
          <input
            id="password"
            name="password"
            type="password"
            required
            autoComplete="current-password"
            className="field"
          />
        </div>
        {erreur && <p className="mono text-sm text-marge">{erreur}</p>}
        <button type="submit" disabled={busy} className="btn btn--primary w-full">
          {busy ? "Connexion…" : "Se connecter"}
        </button>
      </form>
      <p className="mt-6 text-center text-sm text-ink-2">
        Pas encore de compte ?{" "}
        <Link href="/inscription" className="link">
          S&apos;inscrire
        </Link>
      </p>
    </div>
  );
}

export default function PageConnexion() {
  return (
    <Suspense fallback={<div className="mx-auto max-w-sm px-4 py-20" />}>
      <FormulaireConnexion />
    </Suspense>
  );
}
