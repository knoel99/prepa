import Link from "next/link";

export default function NotFound() {
  return (
    <div className="mx-auto max-w-md px-4 py-28 text-center">
      <p className="mono text-6xl font-semibold text-marge">404</p>
      <h1 className="mt-4 font-serif text-2xl font-medium text-ink">
        Copie introuvable
      </h1>
      <p className="mt-3 text-ink-2">
        Cette page n&apos;existe pas, ou l&apos;épreuve n&apos;est pas encore au
        catalogue.
      </p>
      <div className="mt-8 flex justify-center gap-3">
        <Link href="/epreuves" className="btn btn--primary">
          Catalogue
        </Link>
        <Link href="/" className="btn btn--ghost">
          Accueil
        </Link>
      </div>
    </div>
  );
}
