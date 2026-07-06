"use client";

import { FormEvent, useEffect, useRef, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import type { Message } from "@/lib/types";
import { lireFluxTuteur } from "@/lib/sse";
import { CopieViewer } from "./CopieViewer";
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
    <div className="paper flex h-[calc(100vh-14rem)] flex-col rounded-lg">
      <div className="flex items-center justify-between border-b border-rule px-4 py-2.5">
        <span className="eyebrow">Tuteur IA</span>
        <JetonsBadgeControlled solde={jetons} />
      </div>

      <div className="flex-1 space-y-5 overflow-y-auto px-4 py-5">
        {messages.length === 0 && !streaming && (
          <p className="mono mx-auto max-w-xs pt-10 text-center text-sm text-ink-2">
            Posez une première question — sur une question précise du sujet, une
            méthode, ou un point du programme.
          </p>
        )}
        {messages.map((m) =>
          m.role === "user" ? (
            <div key={m.id} className="flex justify-end">
              <p className="max-w-[85%] whitespace-pre-wrap rounded-2xl rounded-br-sm bg-ink px-4 py-2.5 text-sm leading-relaxed text-paper">
                {m.contenu}
              </p>
            </div>
          ) : (
            <div key={m.id} className="flex justify-start">
              <div className="max-w-[90%] rounded-2xl rounded-bl-sm bg-panel px-4 py-1 text-[0.95rem]">
                <CopieViewer contenu={m.contenu} />
              </div>
            </div>
          ),
        )}
        {streaming && (
          <div className="flex justify-start">
            <p className="max-w-[90%] whitespace-pre-wrap rounded-2xl rounded-bl-sm bg-panel px-4 py-2.5 text-[0.95rem] leading-relaxed text-ink">
              {streaming}
              <span className="ml-0.5 inline-block h-4 w-1.5 animate-pulse bg-marge align-middle" />
            </p>
          </div>
        )}
        <div ref={bas} />
      </div>

      {erreur && (
        <div className="mx-4 mb-2 rounded-md bg-marge-wash px-3 py-2 text-sm text-marge">
          {erreur}
          {erreur.includes("insuffisant") && (
            <>
              {" "}
              <Link href="/tarifs" className="link">
                Voir les tarifs
              </Link>
            </>
          )}
        </div>
      )}

      <form onSubmit={envoyer} className="flex gap-2 border-t border-rule p-3">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Posez votre question…"
          disabled={busy}
          className="field flex-1"
        />
        <button
          type="submit"
          disabled={busy || !input.trim()}
          className="btn btn--primary"
        >
          Envoyer
        </button>
      </form>
    </div>
  );
}
