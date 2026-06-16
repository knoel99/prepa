"use client";

import { useEffect, useState } from "react";
import { useAuth } from "./AuthProvider";
import * as api from "@/lib/api";

export function JetonsBadge() {
  const { user } = useAuth();
  const [jetons, setJetons] = useState<number | null>(null);

  useEffect(() => {
    if (!user) {
      setJetons(null);
      return;
    }
    api.monPlan().then((p) => setJetons(p.jetons)).catch(() => setJetons(null));
  }, [user]);

  if (jetons === null) return null;

  return (
    <span className="rounded-full bg-amber-50 px-2.5 py-0.5 text-xs font-medium text-amber-800 ring-1 ring-amber-200">
      {jetons} jeton{jetons > 1 ? "s" : ""}
    </span>
  );
}

/** Permet au chat tuteur de rafraîchir l'affichage des jetons. */
export function JetonsBadgeControlled({ solde }: { solde: number | null }) {
  if (solde === null) return null;
  return (
    <span className="rounded-full bg-amber-50 px-2.5 py-0.5 text-xs font-medium text-amber-800 ring-1 ring-amber-200">
      {solde} jeton{solde > 1 ? "s" : ""}
    </span>
  );
}