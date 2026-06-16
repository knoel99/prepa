import { listerOffres } from "@/lib/api";
import { TarifsClient } from "./TarifsClient";

export const metadata = {
  title: "Tarifs",
  description: "Abonnements et jetons pour le tuteur conversationnel.",
};

export default async function PageTarifs() {
  let offres: Awaited<ReturnType<typeof listerOffres>> = [];
  try {
    offres = await listerOffres();
  } catch {
    /* API hors ligne */
  }

  return (
    <div className="mx-auto max-w-4xl px-4 py-16">
      <h1 className="text-center font-serif text-3xl font-semibold text-stone-900">
        Tarifs
      </h1>
      <p className="mt-3 text-center text-stone-600">
        Le catalogue de copies est gratuit. Les jetons servent au tuteur IA
        (1 jeton par message).
      </p>
      <TarifsClient offres={offres} />
    </div>
  );
}