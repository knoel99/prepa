"use client";

import Link from "next/link";
import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";
import * as api from "@/lib/api";
import { useAuth } from "@/components/AuthProvider";

const FILIERES = ["", "MPSI", "MP", "PCSI", "PC", "PTSI", "PT", "PSI", "BCPST", "autre"];

export default function PageInscription() {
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
      const user = await api.inscrire({
        username: String(fd.get("username")),
        password: String(fd.get("password")),
        email: String(fd.get("email") || ""),
        filiere: String(fd.get("filiere") || ""),
      });
      setUser(user);
      await refresh();
      router.push("/compte");
    } catch (err) {
      setErreur(err instanceof Error ? err.message : "Inscription refusée.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="mx-auto max-w-sm px-4 py-16">
      <h1 className="font-serif text-2xl font-semibold text-stone-900">
        Inscription
      </h1>
      <p className="mt-2 text-sm text-stone-600">
        Compte gratuit avec 20 jetons pour essayer le tuteur.
      </p>
      <form onSubmit={submit} className="mt-8 space-y-4">
        <div>
          <label htmlFor="username" className="block text-sm font-medium text-stone-700">
            Identifiant
          </label>
          <input
            id="username"
            name="username"
            required
            className="mt-1 w-full rounded-md border border-stone-200 px-3 py-2 text-sm"
          />
        </div>
        <div>
          <label htmlFor="email" className="block text-sm font-medium text-stone-700">
            E-mail (optionnel)
          </label>
          <input
            id="email"
            name="email"
            type="email"
            className="mt-1 w-full rounded-md border border-stone-200 px-3 py-2 text-sm"
          />
        </div>
        <div>
          <label htmlFor="filiere" className="block text-sm font-medium text-stone-700">
            Filière
          </label>
          <select
            id="filiere"
            name="filiere"
            className="mt-1 w-full rounded-md border border-stone-200 px-3 py-2 text-sm"
          >
            <option value="">—</option>
            {FILIERES.filter(Boolean).map((f) => (
              <option key={f} value={f}>{f}</option>
            ))}
          </select>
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
            minLength={8}
            className="mt-1 w-full rounded-md border border-stone-200 px-3 py-2 text-sm"
          />
        </div>
        {erreur && <p className="text-sm text-red-700">{erreur}</p>}
        <button
          type="submit"
          disabled={busy}
          className="w-full rounded-md bg-stone-900 py-2.5 text-sm font-medium text-white disabled:opacity-50"
        >
          {busy ? "Création…" : "Créer mon compte"}
        </button>
      </form>
      <p className="mt-6 text-center text-sm text-stone-600">
        Déjà inscrit ?{" "}
        <Link href="/connexion" className="font-medium text-stone-900 underline">
          Connexion
        </Link>
      </p>
    </div>
  );
}