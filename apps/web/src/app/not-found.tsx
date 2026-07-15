import Link from "next/link";

export default function NotFound() {
  return (
    <div className="mx-auto max-w-md px-4 py-24">
      <div className="verre p-10 text-center">
        <p className="mono text-6xl font-semibold text-corail">404</p>
        <h1 className="mt-4 font-display text-2xl font-medium text-craie">
          Page hors dossier
        </h1>
        <p className="mt-3 text-brume">
          Cette page n&apos;existe pas, ou l&apos;épreuve n&apos;est pas encore au
          catalogue.
        </p>
        <div className="mt-8 flex justify-center gap-3">
          <Link href="/" className="btn btn--primaire">
            Catalogue
          </Link>
          <Link href="/methode" className="btn btn--fantome">
            La méthode
          </Link>
        </div>
      </div>
    </div>
  );
}
