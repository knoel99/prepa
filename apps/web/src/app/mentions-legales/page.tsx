import type { Metadata } from "next";

import { PLACEHOLDER_KIM } from "@/lib/pagesLegales";
import { metaPage, SITE_URL } from "@/lib/seo";
import { MARQUE } from "@/lib/marque";

export const metadata: Metadata = metaPage({
  titre: "Mentions légales",
  description: `Éditeur, adresse, contact et hébergeur de ${MARQUE}.`,
  canonical: "/mentions-legales",
});

export default function MentionsLegales() {
  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Mentions légales</h1>
      <div className="mt-6 flex flex-col gap-4">
        <section className="surface p-5">
          <h2 className="titre-section">Éditeur</h2>
          <p className="mt-3">{PLACEHOLDER_KIM}</p>
        </section>
        <section className="surface p-5">
          <h2 className="titre-section">Adresse</h2>
          <p className="mt-3">{PLACEHOLDER_KIM}</p>
        </section>
        <section className="surface p-5">
          <h2 className="titre-section">Contact</h2>
          <p className="mt-3">{PLACEHOLDER_KIM}</p>
        </section>
        <section className="surface p-5">
          <h2 className="titre-section">Hébergeur</h2>
          <p className="mt-3">{PLACEHOLDER_KIM}</p>
        </section>
        <section className="surface p-5">
          <h2 className="titre-section">Site</h2>
          <p className="mt-3">{MARQUE}</p>
          <p className="mt-2">
            <a className="lien" href={SITE_URL}>
              {SITE_URL}
            </a>
          </p>
        </section>
      </div>
    </div>
  );
}
