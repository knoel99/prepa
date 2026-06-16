import Link from "next/link";

export default function Accueil() {
  return (
    <div className="mx-auto max-w-3xl px-4 py-16 text-center">
      <h1 className="font-serif text-4xl font-semibold tracking-tight text-stone-900 sm:text-5xl">
        Copies IA de concours, ancrées sur les rapports de jury
      </h1>
      <p className="mt-6 text-lg leading-relaxed text-stone-600">
        Corrigés et copies IA pour les épreuves X / X-ENS, générés à partir des
        programmes officiels et des attentes du jury. Catalogue gratuit ; tuteur
        conversationnel sur abonnement.
      </p>
      <div className="mt-10 flex flex-wrap justify-center gap-4">
        <Link
          href="/epreuves"
          className="rounded-lg bg-stone-900 px-6 py-3 text-sm font-medium text-white hover:bg-stone-700"
        >
          Parcourir le catalogue
        </Link>
        <Link
          href="/tarifs"
          className="rounded-lg border border-stone-300 px-6 py-3 text-sm font-medium text-stone-800 hover:bg-stone-50"
        >
          Voir les tarifs
        </Link>
      </div>
      <dl className="mt-16 grid grid-cols-1 gap-6 text-left sm:grid-cols-3">
        <div className="rounded-lg border border-stone-200 bg-white p-5">
          <dt className="font-medium text-stone-900">Corrigé vs copie IA</dt>
          <dd className="mt-2 text-sm text-stone-600">
            Avec le rapport du jury injecté, c&apos;est un corrigé ; sinon une
            copie IA. La distinction est portée par chaque publication.
          </dd>
        </div>
        <div className="rounded-lg border border-stone-200 bg-white p-5">
          <dt className="font-medium text-stone-900">Programme respecté</dt>
          <dd className="mt-2 text-sm text-stone-600">
            Seuls les outils du programme MP/MPSI du bon millésime sont employés.
          </dd>
        </div>
        <div className="rounded-lg border border-stone-200 bg-white p-5">
          <dt className="font-medium text-stone-900">Tuteur IA</dt>
          <dd className="mt-2 text-sm text-stone-600">
            Posez vos questions sur une épreuve ; réponses en streaming, facturées
            en jetons.
          </dd>
        </div>
      </dl>
    </div>
  );
}