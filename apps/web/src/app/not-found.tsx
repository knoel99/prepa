import Link from "next/link";

export default function NotFound() {
  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Page introuvable</h1>
      <p className="mt-3 text-gris">Cette adresse ne correspond à aucune épreuve.</p>
      <p className="mt-6">
        <Link href="/epreuves" className="lien">
          Retour au catalogue
        </Link>
      </p>
    </div>
  );
}
