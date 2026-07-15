import Link from "next/link";

/** État vide du catalogue (aucune épreuve en base, sans filtre) — jamais un cul-de-sac. */
export function CatalogueVide() {
  return (
    <div className="verre p-10 text-center">
      <p className="eyebrow text-ambre">Catalogue en cours de constitution</p>
      <p className="mt-3 font-display text-2xl text-craie">Les premières épreuves arrivent</p>
      <p className="mx-auto mt-3 max-w-md text-sm leading-relaxed text-brume">
        La base s&apos;alimente par une pipeline indépendante (génération hors ligne puis
        ingestion). En développement :{" "}
        <code className="mono text-craie">make dev</code>{" "}
        sème automatiquement le contenu de démonstration, et{" "}
        <code className="mono text-craie">make pipeline</code>{" "}
        charge le vrai corpus.
      </p>
      <div className="mt-6">
        <Link href="/methode" className="btn btn--fantome">
          Découvrir la méthode en attendant
        </Link>
      </div>
    </div>
  );
}
