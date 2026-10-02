import Link from "next/link";

export default function NotFound() {
  return (
    <div className="mx-auto max-w-3xl px-6 py-16">
      <h1 className="font-serif text-3xl">Page introuvable</h1>
      <p className="mt-3 text-neutral-600">Cette adresse ne correspond à aucune épreuve.</p>
      <p className="mt-6">
        <Link href="/" className="underline">
          Retour au catalogue
        </Link>
      </p>
    </div>
  );
}
