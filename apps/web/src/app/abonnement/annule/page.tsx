import Link from "next/link";

export default function PageAbonnementAnnule() {
  return (
    <div className="mx-auto max-w-md px-4 py-24 text-center">
      <p className="eyebrow text-marge">Paiement annulé</p>
      <h1 className="mt-4 font-serif text-3xl font-medium text-ink">
        Aucun prélèvement
      </h1>
      <p className="mt-4 text-ink-2">
        La transaction a été interrompue. Rien n&apos;a été débité.
      </p>
      <div className="mt-8 flex justify-center">
        <Link href="/tarifs" className="btn btn--ghost">
          Retour aux tarifs
        </Link>
      </div>
    </div>
  );
}
