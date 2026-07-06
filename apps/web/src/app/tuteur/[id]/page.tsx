"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { useAuth } from "@/components/AuthProvider";
import { TutorChat } from "@/components/TutorChat";
import * as api from "@/lib/api";
import type { Conversation } from "@/lib/types";

export default function PageConversation() {
  const { id } = useParams<{ id: string }>();
  const pk = Number(id);
  const { user, loading } = useAuth();
  const router = useRouter();
  const [conv, setConv] = useState<Conversation | null>(null);
  const [erreur, setErreur] = useState(false);

  useEffect(() => {
    if (!loading && !user) router.replace(`/connexion?suite=/tuteur/${id}`);
  }, [user, loading, router, id]);

  useEffect(() => {
    if (!user || !Number.isFinite(pk)) return;
    api
      .detailConversation(pk)
      .then(setConv)
      .catch(() => setErreur(true));
  }, [user, pk]);

  if (loading || !user) {
    return (
      <div className="mx-auto max-w-2xl px-4 py-16">
        <div className="h-96 animate-pulse rounded-lg bg-panel" />
      </div>
    );
  }

  if (erreur) {
    return (
      <div className="mx-auto max-w-2xl px-4 py-16 text-center">
        <p className="font-serif text-lg text-ink">Conversation introuvable</p>
        <Link href="/tuteur" className="link mono mt-4 inline-block text-sm">
          ← Retour aux conversations
        </Link>
      </div>
    );
  }

  if (!conv) {
    return (
      <div className="mx-auto max-w-2xl px-4 py-16">
        <div className="h-96 animate-pulse rounded-lg bg-panel" />
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-2xl px-4 py-8">
      <Link href="/tuteur" className="mono text-xs text-ink-2 hover:text-ink">
        ← Conversations
      </Link>
      <h1 className="mt-3 font-serif text-2xl font-medium text-ink">
        {conv.titre || `Conversation ${conv.id}`}
      </h1>
      {conv.epreuve && (
        <p className="mono mt-1 text-[0.72rem] text-ink-2">
          ancrée sur {conv.epreuve}
        </p>
      )}
      <div className="mt-6">
        <TutorChat conversationId={conv.id} initialMessages={conv.messages} />
      </div>
    </div>
  );
}