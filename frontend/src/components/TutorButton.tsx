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
      router.push("/connexion");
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
    <button
      type="button"
      onClick={ouvrir}
      disabled={busy}
      className="rounded-md border border-stone-300 bg-white px-4 py-2 text-sm font-medium text-stone-800 hover:bg-stone-50 disabled:opacity-50"
    >
      {busy ? "Ouverture…" : "Discuter avec le tuteur"}
    </button>
  );
}