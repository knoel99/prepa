import { listerOffres } from "@/lib/api";
import { TarifsClient } from "./TarifsClient";

export const metadata = {
  title: "Tarifs",
  description:
    "Le catalogue de copies et corrigés X / X-ENS est gratuit. Les jetons ne servent qu'au tuteur conversationnel — 20 offerts à l'inscription.",
  alternates: { canonical: "/tarifs" },
};

const FAQ = [
  {
    q: "Dois-je payer pour lire les corrigés ?",
    r: "Non. Tout le catalogue est en lecture libre, sans compte. Les offres ci-dessous ne concernent que le tuteur conversationnel.",
  },
  {
    q: "À quoi sert un jeton ?",
    r: "Un jeton est consommé à chaque message envoyé au tuteur — et recrédité si le tuteur ne répond pas. Rien d'autre n'est facturé.",
  },
  {
    q: "Puis-je arrêter quand je veux ?",
    r: "Oui. L'abonnement se résilie à tout moment ; vous gardez vos jetons jusqu'à la fin de la période en cours.",
  },
];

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

      {/* Réassurance — lève les freins avant la décision. */}
      <div className="mt-8 flex flex-wrap items-center justify-center gap-x-6 gap-y-2 text-center">
        {[
          "20 jetons offerts à l'inscription",
          "Jeton remboursé si pas de réponse",
          "Résiliable à tout moment",
        ].map((r) => (
          <span key={r} className="mono text-xs text-ink-2">
            <span className="text-marge">✓</span> {r}
          </span>
        ))}
      </div>

      {/* FAQ / objections */}
      <div className="mx-auto mt-16 max-w-2xl">
        <p className="eyebrow text-center">Questions fréquentes</p>
        <div className="mt-6 divide-y divide-rule border-y border-rule">
          {FAQ.map((f) => (
            <details key={f.q} className="group py-4">
              <summary className="flex cursor-pointer items-center justify-between gap-4 font-serif text-lg text-ink">
                {f.q}
                <span className="mono text-marge transition group-open:rotate-45">
                  +
                </span>
              </summary>
              <p className="mt-3 text-ink-2">{f.r}</p>
            </details>
          ))}
        </div>
      </div>
    </div>
  );
}
