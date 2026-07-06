"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { useAuth } from "./AuthProvider";
import * as api from "@/lib/api";

export function TutorButton({ slug, titre }: { slug: string; titre: string }) {
  const { user } = useAuth();
  const router = useRouter();
  const [busy, setBusy] = useState(false);

  async function ouvrir() {
    if (!user) {
      router.push(`/connexion?suite=/epreuves/${slug}`);
      return;
    }
    setBusy(true);
    try {
      await api.amorcerCsrf();
      const conv = await api.creerConversation({
        epreuve: slug,
        titre: `Tuteur — ${titre}`,
      });
      router.push(`/tuteur/${conv.id}`);
    } catch {
      router.push("/connexion");
    } finally {
      setBusy(false);
    }
  }

  return (
    <button type="button" onClick={ouvrir} disabled={busy} className="btn btn--marge">
      {busy ? "Ouverture…" : "Demander au tuteur"}
    </button>
  );
}