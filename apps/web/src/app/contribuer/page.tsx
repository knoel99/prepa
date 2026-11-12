import type { Metadata } from "next";
import Link from "next/link";

import { HREF_CATALOGUE, HREF_INSCRIPTION } from "@/lib/accueil";
import { DEPOT_CORRIGES_OUVERT, DEPOT_CORRIGES_URL, MARQUE, MCP_URL } from "@/lib/marque";
import { metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Contribuer",
  titrePartage: `Contribuer · ${MARQUE}`,
  description:
    "Signaler une erreur, proposer une modification d'un passage, poser une question : comment améliorer les corrigés.",
  canonical: "/contribuer",
});

const FACONS = [
  {
    titre: "Signaler une erreur",
    detail:
      "Chaque corrigé porte un lien « Signaler une erreur ». Il ouvre les discussions publiques de l'épreuve : décrivez le calcul faux ou l'étape manquante, au besoin sur une question précise.",
  },
  {
    titre: "Proposer une modification",
    detail:
      "Sélectionnez un ou plusieurs passages du corrigé, puis le bouton « Modifier » : vous rédigez le texte proposé, la copie publiée reste en place le temps de la relecture.",
  },
  {
    titre: "Poser une question",
    detail:
      "Une étape vous échappe ? Le bouton « Poser une question » ouvre un fil sur les passages choisis. Les fils se lisent sans compte et d'autres lecteurs peuvent répondre.",
  },
] as const;

export default function Contribuer() {
  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Contribuer</h1>
      <p className="mt-4 max-w-xl text-[15px] leading-relaxed">
        Les corrigés sont rédigés par IA et peuvent contenir des erreurs. Les lecteurs les
        améliorent. La lecture est libre ; écrire demande un{" "}
        <Link href={HREF_INSCRIPTION} prefetch={false} className="lien">
          compte
        </Link>
        .
      </p>
      <div className="mt-6 flex flex-col gap-4">
        {FACONS.map((f) => (
          <section key={f.titre} className="surface p-5">
            <h2 className="titre-section">{f.titre}</h2>
            <p className="mt-3 max-w-xl text-sm leading-relaxed text-gris">{f.detail}</p>
          </section>
        ))}
        <section className="surface p-5">
          <h2 className="titre-section">Dépôt public des corrigés</h2>
          {DEPOT_CORRIGES_OUVERT ? (
            <>
              <p className="mt-3 max-w-xl text-sm leading-relaxed text-gris">
                Les corrigés et les scripts qui les produisent sont publiés sur GitHub. Les
                corrigés sont sous licence CC BY 4.0, les scripts sous licence MIT.
              </p>
              <p className="mt-3 text-sm">
                <a href={DEPOT_CORRIGES_URL} className="lien" rel="noopener noreferrer">
                  Voir le dépôt des corrigés
                </a>
              </p>
            </>
          ) : (
            <p className="mt-3 max-w-xl text-sm leading-relaxed text-gris">
              Bientôt : les corrigés seront publiés dans un dépôt GitHub public, où chacun pourra
              proposer des corrections.
            </p>
          )}
        </section>
        <section className="surface p-5" id="mcp">
          <h2 className="titre-section">Brancher votre IA (MCP)</h2>
          <p className="mt-3 max-w-xl text-sm leading-relaxed text-gris">
            {MARQUE} n&apos;intègre aucune IA : vous branchez la vôtre. Le serveur MCP public
            donne à Claude ou à ChatGPT un accès en lecture seule au catalogue (recherche
            d&apos;épreuves, fiches, corrigés question par question, liens officiels des sujets et
            des rapports), sans compte.
          </p>
          <p className="mt-3 text-sm">
            Adresse du serveur : <code className="font-mono">{MCP_URL}</code>
          </p>
          <ul className="mt-3 max-w-xl list-disc pl-5 text-sm leading-relaxed text-gris">
            <li>
              Claude : Paramètres, Connecteurs, ajouter un connecteur personnalisé, puis coller
              l&apos;adresse. Avec Claude Code : <code className="font-mono">claude mcp add --transport http sujets-corriges {MCP_URL}</code>.
            </li>
            <li>
              ChatGPT : Paramètres, Connecteurs, mode développeur, créer un connecteur avec cette
              adresse (les outils <code className="font-mono">search</code> et{" "}
              <code className="font-mono">fetch</code> sont fournis).
            </li>
          </ul>
        </section>
      </div>
      <p className="mt-8 text-sm">
        <Link href={HREF_CATALOGUE} className="lien">
          Parcourir les annales corrigées
        </Link>
      </p>
    </div>
  );
}
