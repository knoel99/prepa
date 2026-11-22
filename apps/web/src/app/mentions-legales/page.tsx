import type { Metadata } from "next";

import { DEPOT_CORRIGES_URL, MARQUE } from "@/lib/marque";
import { EDITEUR, HEBERGEURS } from "@/lib/pagesLegales";
import { metaPage, SITE_URL } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Mentions légales",
  description: `Éditeur, contact et hébergeurs de ${MARQUE}.`,
  canonical: "/mentions-legales",
});

export default function MentionsLegales() {
  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Mentions légales</h1>
      <div className="mt-6 flex flex-col gap-4">
        <section className="surface p-5">
          <h2 className="titre-section">Site</h2>
          <p className="mt-3">
            {MARQUE} —{" "}
            <a className="lien" href={SITE_URL}>
              {SITE_URL}
            </a>
          </p>
          <p className="mt-2">
            Site gratuit, sans compte, sans publicité et sans vente. Les corrigés sont rédigés par
            IA ; ils ne sont pas officiels.
          </p>
        </section>
        <section className="surface p-5">
          <h2 className="titre-section">Éditeur</h2>
          <p className="mt-3">{EDITEUR}</p>
        </section>
        <section className="surface p-5">
          <h2 className="titre-section">Contact</h2>
          <p className="mt-3">
            Par les issues du dépôt public des corrigés :{" "}
            <a className="lien" href={`${DEPOT_CORRIGES_URL}/issues`}>
              {DEPOT_CORRIGES_URL.replace("https://", "")}
            </a>
            . Une issue est publique : n&apos;y écrivez pas de donnée personnelle.
          </p>
        </section>
        <section className="surface p-5">
          <h2 className="titre-section">Hébergement</h2>
          <ul className="mt-3 flex flex-col gap-2">
            {HEBERGEURS.map((h) => (
              <li key={h.nom}>
                <strong>{h.nom}</strong> —{" "}
                <a className="lien" href={h.url}>
                  {h.url}
                </a>
                <br />
                {h.role}
              </li>
            ))}
          </ul>
        </section>
        <section className="surface p-5">
          <h2 className="titre-section">Contenus</h2>
          <p className="mt-3">
            Les sujets et rapports du jury appartiennent à leurs auteurs et banques de concours :
            chaque fiche renvoie vers la source officielle. Les corrigés sont publiés sous licence
            CC BY 4.0 sur le{" "}
            <a className="lien" href={DEPOT_CORRIGES_URL}>
              dépôt public
            </a>
            . Les logos restent la propriété de leurs titulaires.
          </p>
        </section>
      </div>
    </div>
  );
}
