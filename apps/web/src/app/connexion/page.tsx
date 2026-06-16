"use client";

import Link from "next/link";
import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";
import * as api from "@/lib/api";
import { useAuth } from "@/components/AuthProvider";

export default function PageConnexion() {
  const router = useRouter();
  const { setUser, refresh } = useAuth();
  const [erreur, setErreur] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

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
      router.push("/compte");
    } catch (err) {
      setErreur(
        err instanceof Error ? err.message : "Identifiants invalides.",
      );
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="mx-auto max-w-sm px-4 py-16">
      <h1 className="font-serif text-2xl font-semibold text-stone-900">
        Connexion
      </h1>
      <form onSubmit={submit} className="mt-8 space-y-4">
        <div>
          <label htmlFor="username" className="block text-sm font-medium text-stone-700">
            Identifiant
          </label>
          <input
            id="username"
            name="username"
            required
            autoComplete="username"
            className="mt-1 w-full rounded-md border border-stone-200 px-3 py-2 text-sm"
          />
        </div>
        <div>
          <label htmlFor="password" className="block text-sm font-medium text-stone-700">
            Mot de passe
          </label>
          <input
            id="password"
            name="password"
            type="password"
            required
            autoComplete="current-password"
            className="mt-1 w-full rounded-md border border-stone-200 px-3 py-2 text-sm"
          />
        </div>
        {erreur && (
          <p className="text-sm text-red-700">{erreur}</p>
        )}
        <button
          type="submit"
          disabled={busy}
          className="w-full rounded-md bg-stone-900 py-2.5 text-sm font-medium text-white disabled:opacity-50"
        >
          {busy ? "Connexion…" : "Se connecter"}
        </button>
      </form>
      <p className="mt-6 text-center text-sm text-stone-600">
        Pas encore de compte ?{" "}
        <Link href="/inscription" className="font-medium text-stone-900 underline">
          S&apos;inscrire
        </Link>
      </p>
    </div>
  );
}