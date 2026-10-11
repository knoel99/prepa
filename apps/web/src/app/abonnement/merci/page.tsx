import type { Metadata } from "next";
import Link from "next/link";

import { metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Paiement reçu",
  description: "Stripe confirme l'abonnement. Le forfait apparaît ensuite sur le compte.",
  canonical: "/abonnement/merci",
  noindex: true,
});

export default function AbonnementMerci() {
  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Paiement reçu</h1>
      <p className="mt-3 max-w-xl text-sm leading-relaxed text-gris">
        Stripe confirme l&apos;abonnement. Le forfait s&apos;affiche sur le compte dès que cette
        confirmation arrive, en général en quelques secondes.
      </p>
      <div className="mt-6 flex flex-wrap gap-2">
        <Link href="/compte" className="bouton">
          Voir le compte
        </Link>
        <Link href="/tarifs" className="bouton">
          Retour aux tarifs
        </Link>
      </div>
    </div>
  );
}
