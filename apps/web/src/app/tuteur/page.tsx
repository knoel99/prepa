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
    if (!loading && !user) router.replace("/connexion?suite=/tuteur");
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
        <div className="h-8 w-48 animate-pulse rounded bg-panel" />
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-2xl px-4 py-12">
      <div className="flex items-end justify-between border-b border-rule pb-5">
        <div>
          <p className="eyebrow">Tuteur IA</p>
          <h1 className="mt-2 font-serif text-3xl font-medium text-ink">
            Mes conversations
          </h1>
        </div>
        <button type="button" onClick={nouvelle} className="btn btn--primary">
          Nouvelle
        </button>
      </div>

      <ul className="mt-8 space-y-2.5">
        {fetching && <li className="h-16 animate-pulse rounded-lg bg-panel" />}
        {!fetching && conversations.length === 0 && (
          <li className="paper seyes rounded-lg p-10 text-center">
            <p className="font-serif text-lg text-ink">Aucune conversation</p>
            <p className="mt-2 text-sm text-ink-2">
              Ouvrez le tuteur depuis une épreuve pour l&apos;ancrer sur le bon
              sujet, ou lancez-en une libre.
            </p>
            <Link href="/epreuves" className="btn btn--ghost mt-5">
              Parcourir le catalogue
            </Link>
          </li>
        )}
        {conversations.map((c) => (
          <li key={c.id}>
            <Link
              href={`/tuteur/${c.id}`}
              className="paper flex items-center justify-between gap-3 rounded-lg px-4 py-3.5 transition hover:-translate-y-0.5"
            >
              <div className="min-w-0">
                <p className="truncate font-serif text-lg text-ink">
                  {c.titre || `Conversation ${c.id}`}
                </p>
                {c.epreuve && (
                  <p className="mono mt-0.5 text-[0.7rem] text-ink-2">{c.epreuve}</p>
                )}
              </div>
              <span className="mono shrink-0 text-[0.7rem] text-ink-2">
                {c.messages.length} msg
              </span>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
