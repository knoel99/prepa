"use client";

import { FormEvent, useEffect, useRef, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import type { Message } from "@/lib/types";
import { lireFluxTuteur } from "@/lib/sse";
import { JetonsBadgeControlled } from "./JetonsBadge";

export function TutorChat({
  conversationId,
  initialMessages,
}: {
  conversationId: number;
  initialMessages: Message[];
}) {
  const router = useRouter();
  const [messages, setMessages] = useState<Message[]>(initialMessages);
  const [input, setInput] = useState("");
  const [streaming, setStreaming] = useState("");
  const [busy, setBusy] = useState(false);
  const [erreur, setErreur] = useState<string | null>(null);
  const [jetons, setJetons] = useState<number | null>(null);
  const bas = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bas.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, streaming]);

  async function envoyer(e: FormEvent) {
    e.preventDefault();
    const texte = input.trim();
    if (!texte || busy) return;

    setErreur(null);
    setBusy(true);
    setInput("");
    setMessages((m) => [
      ...m,
      {
        id: -Date.now(),
        role: "user",
        contenu: texte,
        jetons: 0,
        created_at: new Date().toISOString(),
      },
    ]);
    setStreaming("");

    try {
      let reponse = "";
      for await (const ev of lireFluxTuteur(conversationId, texte)) {
        if (ev.type === "debut") setJetons(ev.solde);
        if (ev.type === "delta") {
          reponse += ev.texte;
          setStreaming(reponse);
        }
        if (ev.type === "rembourse") setJetons(ev.solde);
        if (ev.type === "erreur") setErreur(ev.detail);
        if (ev.type === "fin") break;
      }
      if (reponse) {
        setMessages((m) => [
          ...m,
          {
            id: -Date.now() - 1,
            role: "assistant",
            contenu: reponse,
            jetons: 1,
            created_at: new Date().toISOString(),
          },
        ]);
      }
      setStreaming("");
    } catch (err) {
      const msg = err instanceof Error ? err.message : "Erreur réseau.";
      if (msg.includes("401") || msg.includes("403")) {
        router.push("/connexion");
        return;
      }
      setErreur(msg);
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="flex h-[calc(100vh-12rem)] flex-col rounded-lg border border-stone-200 bg-white">
      <div className="flex items-center justify-between border-b border-stone-100 px-4 py-2">
        <span className="text-sm text-stone-500">Tuteur IA</span>
        <JetonsBadgeControlled solde={jetons} />
      </div>

      <div className="flex-1 overflow-y-auto px-4 py-4 space-y-4">
        {messages.map((m) => (
          <div
            key={m.id}
            className={`flex ${m.role === "user" ? "justify-end" : "justify-start"}`}
          >
            <div
              className={`max-w-[85%] rounded-2xl px-4 py-2.5 text-sm leading-relaxed ${
                m.role === "user"
                  ? "bg-stone-900 text-white"
                  : "bg-stone-100 text-stone-800"
              }`}
            >
              {m.contenu}
            </div>
          </div>
        ))}
        {streaming && (
          <div className="flex justify-start">
            <div className="max-w-[85%] rounded-2xl bg-stone-100 px-4 py-2.5 text-sm text-stone-800">
              {streaming}
              <span className="ml-1 inline-block h-4 w-1 animate-pulse bg-stone-400" />
            </div>
          </div>
        )}
        <div ref={bas} />
      </div>

      {erreur && (
        <div className="mx-4 mb-2 rounded-md bg-red-50 px-3 py-2 text-sm text-red-800">
          {erreur}
          {erreur.includes("insuffisant") && (
            <>
              {" "}
              <Link href="/tarifs" className="underline">
                Voir les tarifs
              </Link>
            </>
          )}
        </div>
      )}

      <form onSubmit={envoyer} className="border-t border-stone-100 p-4 flex gap-2">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Posez votre question…"
          disabled={busy}
          className="flex-1 rounded-lg border border-stone-200 px-4 py-2.5 text-sm focus:border-stone-400 focus:outline-none"
        />
        <button
          type="submit"
          disabled={busy || !input.trim()}
          className="rounded-lg bg-stone-900 px-4 py-2.5 text-sm font-medium text-white disabled:opacity-50"
        >
          Envoyer
        </button>
      </form>
    </div>
  );
}