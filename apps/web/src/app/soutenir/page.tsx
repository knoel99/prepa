import type { Metadata } from "next";
import Link from "next/link";
import { connection } from "next/server";

import { HREF_CONTRIBUER } from "@/lib/accueil";
import { DONS_BIENTOT, donsStripe, lienDon } from "@/lib/don";
import { couvertureFrais, FRAIS, FRAIS_A_JOUR, TAUX_USD } from "@/lib/frais";
import { MARQUE } from "@/lib/marque";
import { metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Soutenir",
  titrePartage: `Soutenir · ${MARQUE}`,
  description:
    "Le site est gratuit et se lit sans compte. Les dons financent l'hébergement et la génération des corrigés.",
  canonical: "/soutenir",
});

const euros = new Intl.NumberFormat("fr-FR", { style: "currency", currency: "EUR" });
const dollars = new Intl.NumberFormat("fr-FR", { style: "currency", currency: "USD" });
const pourcent = new Intl.NumberFormat("fr-FR", { style: "percent", maximumFractionDigits: 0 });
const date = new Intl.DateTimeFormat("fr-FR", { dateStyle: "long", timeZone: "UTC" });
const enDate = (jour: string) => new Date(`${jour}T00:00:00Z`);

/** Frais d'hébergement depuis la mise en ligne et part couverte par les dons. */
async function Frais() {
  // Sans lecture de Stripe, « N/A » : jamais de total inventé.
  const dons = await donsStripe();
  const c = couvertureFrais(FRAIS, dons ?? 0);
  return (
    <section className="mt-10 max-w-xl" aria-labelledby="frais">
      <h2 id="frais" className="titre-section">Frais du site</h2>
      <p className="mt-2 text-sm">
        {dons === null
          ? `Dons : N/A (total momentanément indisponible) sur ${euros.format(c.total)} de frais.`
          : `${euros.format(c.dons)} de dons sur ${euros.format(c.total)} de frais : ${pourcent.format(c.part)} couverts.`}
      </p>
      {dons === null ? null : (
        <div className="mt-2 h-3 overflow-hidden rounded-full bg-[var(--color-surface-douce)] ring-1 ring-[var(--color-filet)]"
          role="progressbar" aria-label="Frais couverts par les dons" aria-valuemin={0} aria-valuemax={100}
          aria-valuenow={Math.round(c.part * 100)}>
          <div className="h-full rounded-full bg-[var(--color-accent)]" style={{ width: `${c.part * 100}%` }} />
        </div>
      )}
      <p className="mt-2 text-xs text-gris">
        Total mis à jour toutes les 5 minutes : votre don sera visible dans la barre d&apos;ici 5 minutes environ.
      </p>
      <table className="mt-5 w-full border-collapse text-sm tabular-nums">
        <thead><tr className="border-b text-gris">
          <th scope="col" className="py-2 text-left">Fournisseur</th>
          <th scope="col" className="py-2 text-right">Montant</th>
        </tr></thead>
        <tbody>
          {c.lignes.map((l) => (
            <tr key={l.fournisseur} className="border-b">
              <th scope="row" className="py-2 text-left font-normal">
                {l.fournisseur}
                <span className="ml-2 text-xs text-gris">
                  {{ Gandi: "noms de domaine", Render: "serveurs et base de données", GitHub: "automatisations", Cloudflare: "stockage des PDF" }[l.fournisseur]}
                </span>
              </th>
              <td className="py-2 text-right">
                {euros.format(l.euros)}
                {l.dollars ? <span className="ml-2 text-xs text-gris">({dollars.format(l.dollars)})</span> : null}
              </td>
            </tr>
          ))}
          <tr><th scope="row" className="py-2 text-left">Total</th><td className="py-2 text-right font-semibold">{euros.format(c.total)}</td></tr>
        </tbody>
      </table>
      <p className="mt-3 text-xs leading-relaxed text-gris">
        Factures payées depuis la mise en ligne, relevées le {date.format(enDate(FRAIS_A_JOUR))}. La génération des
        corrigés par les modèles d&apos;IA est payée à part et n&apos;est pas comptée. Dollars convertis au cours de la
        BCE du {date.format(enDate(TAUX_USD.date))} (1 € = {TAUX_USD.dollarsPourUnEuro.toLocaleString("fr-FR", { maximumFractionDigits: 4 })} $).
      </p>
    </section>
  );
}

export default async function Soutenir() {
  // La variable est lue à chaque requête, pas figée au build.
  await connection();
  const lien = lienDon();
  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Soutenir le site</h1>
      <div className="mt-4 flex max-w-xl flex-col gap-3 text-[15px] leading-relaxed">
        <p>
          {MARQUE} est gratuit. Sujets, rapports du jury et corrigés se lisent sans compte, et le
          site ne vend rien.
        </p>
        <p>
          Les dons financent l&apos;hébergement et la génération des corrigés. Ils sont libres et
          ne donnent accès à rien de plus : la lecture reste la même pour tous.
        </p>
      </div>
      <div className="mt-6">
        {lien ? (
          <a href={lien} className="capsule capsule--don" rel="noopener noreferrer">
            Faire un don
          </a>
        ) : (
          <p className="texte-info">{DONS_BIENTOT}</p>
        )}
      </div>
      <Frais />
      <p className="mt-8 max-w-xl text-sm text-gris">
        Vous pouvez aussi aider sans donner :{" "}
        <Link href={HREF_CONTRIBUER} className="lien">
          signaler une erreur ou proposer une modification
        </Link>
        .
      </p>
    </div>
  );
}
