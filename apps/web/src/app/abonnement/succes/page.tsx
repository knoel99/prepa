import Link from "next/link";

export default function PageAbonnementSucces() {
  return (
    <div className="mx-auto max-w-md px-4 py-24 text-center">
      <span className="stamp">✓ Paiement accepté</span>
      <h1 className="mt-5 font-serif text-3xl font-medium text-ink">
        Abonnement confirmé
      </h1>
      <p className="mt-4 text-ink-2">
        Vos jetons seront crédités sous quelques instants. Vous pouvez déjà
        ouvrir le tuteur.
      </p>
      <div className="mt-8 flex justify-center gap-3">
        <Link href="/tuteur" className="btn btn--primary">
          Ouvrir le tuteur
        </Link>
        <Link href="/compte" className="btn btn--ghost">
          Mon compte
        </Link>
      </div>
    </div>
  );
}
