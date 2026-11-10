import type { Metadata } from "next";
import Link from "next/link";
import { connection } from "next/server";

import { HREF_CONTRIBUER } from "@/lib/accueil";
import { DONS_BIENTOT, lienDon } from "@/lib/don";
import { MARQUE } from "@/lib/marque";
import { metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Soutenir",
  titrePartage: `Soutenir · ${MARQUE}`,
  description:
    "Le site est gratuit et se lit sans compte. Les dons financent l'hébergement et la génération des corrigés.",
  canonical: "/soutenir",
});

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
