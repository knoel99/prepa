"use client";

import Link from "next/link";
import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";
import * as api from "@/lib/api";
import { useAuth } from "@/components/AuthProvider";

const FILIERES = ["MPSI", "MP", "PCSI", "PC", "PTSI", "PT", "PSI", "BCPST", "autre"];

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
      router.push("/tuteur");
    } catch (err) {
      setErreur(err instanceof Error ? err.message : "Inscription refusée.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="mx-auto grid max-w-4xl gap-12 px-4 py-16 lg:grid-cols-2">
      <div className="lg:pt-6">
        <p className="eyebrow">Compte gratuit</p>
        <h1 className="mt-3 font-serif text-3xl font-medium text-ink">Inscription</h1>
        <p className="mt-4 max-w-sm text-ink-2">
          Le catalogue reste libre sans compte. Créez-en un pour le tuteur :
          vingt jetons offerts, un jeton par message.
        </p>
        <ul className="mt-6 space-y-2 text-sm text-ink-2">
          <li className="flex gap-2">
            <span className="text-marge">✓</span> Tuteur ancré sur chaque épreuve
          </li>
          <li className="flex gap-2">
            <span className="text-marge">✓</span> 20 jetons à l&apos;inscription
          </li>
          <li className="flex gap-2">
            <span className="text-marge">✓</span> Aucune carte requise
          </li>
        </ul>
      </div>

      <form onSubmit={submit} className="paper space-y-5 rounded-lg p-6">
        <div>
          <label htmlFor="username" className="field-label">
            Identifiant
          </label>
          <input id="username" name="username" required className="field" />
        </div>
        <div>
          <label htmlFor="email" className="field-label">
            E-mail (optionnel)
          </label>
          <input id="email" name="email" type="email" className="field" />
        </div>
        <div>
          <label htmlFor="filiere" className="field-label">
            Filière
          </label>
          <select id="filiere" name="filiere" className="field">
            <option value="">—</option>
            {FILIERES.map((f) => (
              <option key={f} value={f}>
                {f}
              </option>
            ))}
          </select>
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
            minLength={8}
            autoComplete="new-password"
            className="field"
          />
        </div>
        {erreur && <p className="mono text-sm text-marge">{erreur}</p>}
        <button type="submit" disabled={busy} className="btn btn--primary w-full">
          {busy ? "Création…" : "Créer mon compte"}
        </button>
        <p className="text-center text-sm text-ink-2">
          Déjà inscrit ?{" "}
          <Link href="/connexion" className="link">
            Connexion
          </Link>
        </p>
      </form>
    </div>
  );
}
