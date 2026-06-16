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
    if (!loading && !user) router.replace("/connexion");
  }, [user, loading, router]);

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
        <div className="h-96 animate-pulse rounded-lg bg-stone-100" />
      </div>
    );
  }

  if (erreur) {
    return (
      <div className="mx-auto max-w-2xl px-4 py-16 text-center text-stone-600">
        Conversation introuvable.
      </div>
    );
  }

  if (!conv) {
    return (
      <div className="mx-auto max-w-2xl px-4 py-16">
        <div className="h-96 animate-pulse rounded-lg bg-stone-100" />
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-2xl px-4 py-8">
      <Link href="/tuteur" className="text-sm text-stone-500 hover:text-stone-800">
        ← Conversations
      </Link>
      <h1 className="mt-4 font-serif text-xl font-semibold text-stone-900">
        {conv.titre || `Conversation ${conv.id}`}
      </h1>
      <div className="mt-6">
        <TutorChat conversationId={conv.id} initialMessages={conv.messages} />
      </div>
    </div>
  );
}