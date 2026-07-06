"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useAuth } from "./AuthProvider";
import * as api from "@/lib/api";

function Jeton({ solde }: { solde: number }) {
  const bas = solde <= 3;
  return (
    <Link
      href="/tarifs"
      title="Jetons du tuteur"
      className={`mono rounded-full px-2.5 py-0.5 text-[0.72rem] font-medium tabular-nums ring-1 transition ${
        bas
          ? "bg-marge-wash text-marge ring-marge/30 hover:ring-marge"
          : "bg-panel text-ink-2 ring-rule hover:text-ink"
      }`}
    >
      {solde} jeton{solde > 1 ? "s" : ""}
    </Link>
  );
}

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
  return <Jeton solde={jetons} />;
}

/** Variante pilotée (chat tuteur), sans lien pour ne pas casser le flux. */
export function JetonsBadgeControlled({ solde }: { solde: number | null }) {
  if (solde === null) return null;
  return (
    <span className="mono rounded-full bg-panel px-2.5 py-0.5 text-[0.72rem] font-medium tabular-nums text-ink-2 ring-1 ring-rule">
      {solde} jeton{solde > 1 ? "s" : ""}
    </span>
  );
}
