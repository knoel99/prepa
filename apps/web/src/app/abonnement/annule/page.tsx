import type { Metadata } from "next";
import Link from "next/link";

import { metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Paiement annulé",
  description: "Aucun abonnement n'a été pris. Le forfait du compte ne change pas.",
  canonical: "/abonnement/annule",
  noindex: true,
});

export default function AbonnementAnnule() {
  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Paiement annulé</h1>
      <p className="mt-3 max-w-xl text-sm leading-relaxed text-gris">
        Aucun abonnement n&apos;a été pris. Le forfait du compte reste celui d&apos;avant.
      </p>
      <div className="mt-6 flex flex-wrap gap-2">
        <Link href="/tarifs" className="bouton">
          Retour aux tarifs
        </Link>
        <Link href="/compte" className="bouton">
          Voir le compte
        </Link>
      </div>
    </div>
  );
}
