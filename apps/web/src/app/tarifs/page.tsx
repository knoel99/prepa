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
      <div className="text-center">
        <p className="eyebrow">Tarifs</p>
        <h1 className="mt-3 font-serif text-4xl font-medium tracking-tight text-ink">
          Le catalogue est gratuit.
          <br />
          Les jetons servent au tuteur.
        </h1>
        <p className="mx-auto mt-4 max-w-md text-ink-2">
          Toutes les copies et corrigés sont en lecture libre. Un jeton est
          consommé par message au tuteur — et remboursé s&apos;il ne répond pas.
        </p>
      </div>
      <TarifsClient offres={offres} />
    </div>
  );
}
