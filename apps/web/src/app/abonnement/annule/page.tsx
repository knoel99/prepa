import Link from "next/link";

export default function PageAbonnementAnnule() {
  return (
    <div className="mx-auto max-w-md px-4 py-20 text-center">
      <h1 className="font-serif text-2xl font-semibold text-stone-900">
        Paiement annulé
      </h1>
      <p className="mt-4 text-stone-600">
        Aucun prélèvement n&apos;a été effectué.
      </p>
      <Link
        href="/tarifs"
        className="mt-8 inline-block rounded-md border border-stone-300 px-6 py-2.5 text-sm font-medium"
      >
        Retour aux tarifs
      </Link>
    </div>
  );
}