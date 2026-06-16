import Link from "next/link";

export default function PageAbonnementSucces() {
  return (
    <div className="mx-auto max-w-md px-4 py-20 text-center">
      <h1 className="font-serif text-2xl font-semibold text-stone-900">
        Abonnement confirmé
      </h1>
      <p className="mt-4 text-stone-600">
        Votre paiement a été accepté. Les jetons seront crédités sous peu.
      </p>
      <Link
        href="/compte"
        className="mt-8 inline-block rounded-md bg-stone-900 px-6 py-2.5 text-sm font-medium text-white"
      >
        Voir mon compte
      </Link>
    </div>
  );
}