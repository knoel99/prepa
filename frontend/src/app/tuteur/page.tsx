"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { useAuth } from "@/components/AuthProvider";
import * as api from "@/lib/api";
import type { Conversation } from "@/lib/types";

export default function PageTuteur() {
  const { user, loading } = useAuth();
  const router = useRouter();
  const [conversations, setConversations] = useState<Conversation[]>([]);
  const [fetching, setFetching] = useState(true);

  useEffect(() => {
    if (!loading && !user) router.replace("/connexion");
  }, [user, loading, router]);

  useEffect(() => {
    if (!user) return;
    api
      .listerConversations()
      .then(setConversations)
      .catch(() => setConversations([]))
      .finally(() => setFetching(false));
  }, [user]);

  async function nouvelle() {
    await api.amorcerCsrf();
    const conv = await api.creerConversation({ titre: "Nouvelle conversation" });
    router.push(`/tuteur/${conv.id}`);
  }

  if (loading || !user) {
    return (
      <div className="mx-auto max-w-2xl px-4 py-16">
        <div className="h-8 w-48 animate-pulse rounded bg-stone-100" />
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-2xl px-4 py-10">
      <div className="flex items-center justify-between">
        <h1 className="font-serif text-2xl font-semibold text-stone-900">
          Tuteur
        </h1>
        <button
          type="button"
          onClick={nouvelle}
          className="rounded-md bg-stone-900 px-4 py-2 text-sm font-medium text-white"
        >
          Nouvelle conversation
        </button>
      </div>
      <p className="mt-2 text-sm text-stone-600">
        Posez vos questions sur une épreuve ou un thème de prépa.
      </p>
      <ul className="mt-8 space-y-2">
        {fetching && (
          <li className="h-14 animate-pulse rounded-lg bg-stone-100" />
        )}
        {!fetching && conversations.length === 0 && (
          <li className="rounded-lg border border-dashed border-stone-200 p-8 text-center text-stone-500">
            Aucune conversation. Créez-en une ou ouvrez le tuteur depuis une
            épreuve.
          </li>
        )}
        {conversations.map((c) => (
          <li key={c.id}>
            <Link
              href={`/tuteur/${c.id}`}
              className="block rounded-lg border border-stone-200 bg-white px-4 py-3 hover:border-stone-300"
            >
              <span className="font-medium text-stone-900">
                {c.titre || `Conversation ${c.id}`}
              </span>
              {c.epreuve && (
                <span className="ml-2 text-xs text-stone-500">{c.epreuve}</span>
              )}
              <span className="mt-1 block text-xs text-stone-400">
                {c.messages.length} message{c.messages.length > 1 ? "s" : ""}
              </span>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}