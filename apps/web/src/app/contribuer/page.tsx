import type { Metadata } from "next";
import Link from "next/link";

import { HREF_CATALOGUE } from "@/lib/accueil";
import { DEPOT_CORRIGES_URL, MARQUE, MCP_URL } from "@/lib/marque";
import { metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Contribuer",
  titrePartage: `Contribuer · ${MARQUE}`,
  description:
    "Signaler une erreur, corriger un corrigé ou en réserver un à rédiger : les contributions passent par le dépôt GitHub public des corrigés.",
  canonical: "/contribuer",
});

const FACONS = [
  {
    titre: "Signaler une erreur",
    detail:
      "Sur la fiche d'une épreuve, ouvrez le corrigé, puis « Signaler une erreur » dans l'encadré d'actions. Le formulaire GitHub arrive prérempli avec l'épreuve, le lien de la fiche et le corrigé affiché (brut ou guidé) : indiquez la question et ce qui ne va pas, idéalement avec la référence au sujet ou au rapport du jury.",
  },
  {
    titre: "Corriger vous-même",
    detail:
      "« Proposer une correction », dans le même encadré, ouvre le fichier du corrigé dans l'éditeur de GitHub : GitHub crée la copie du dépôt et propose d'ouvrir la pull request. Pour une modification plus large, forkez le dépôt et modifiez brut.md et guide.md de l'épreuve, en gardant les deux cohérents.",
  },
  {
    titre: "Rédiger un corrigé manquant",
    detail:
      "Une épreuve sans corrigé propose « Proposer un corrigé » : l'issue annonce que vous le rédigez. La réservation est acquise quand un mainteneur vous l'assigne, ce qui évite que deux personnes travaillent sur la même épreuve ; le corrigé se dépose ensuite par pull request.",
  },
] as const;

export default function Contribuer() {
  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Contribuer</h1>
      <p className="mt-4 max-w-xl text-[15px] leading-relaxed">
        Les corrigés sont rédigés par IA et peuvent contenir des erreurs. Les lecteurs les
        améliorent sur GitHub, où ils sont publiés : aucun compte sur ce site, un compte GitHub
        suffit. Chaque fiche liste ses contributions par son lien « Contributions sur GitHub ».
      </p>
      <p className="mt-3 text-sm"><Link className="lien" href="/couverture-x-ens">Suivi des corrigés de Polytechnique et des ENS</Link></p>
      <div className="mt-6 flex flex-col gap-4">
        {FACONS.map((f) => (
          <section key={f.titre} className="surface p-5">
            <h2 className="titre-section">{f.titre}</h2>
            <p className="mt-3 max-w-xl text-sm leading-relaxed text-gris">{f.detail}</p>
          </section>
        ))}
        <section className="surface p-5">
          <h2 className="titre-section">Dépôt public des corrigés</h2>
          <p className="mt-3 max-w-xl text-sm leading-relaxed text-gris">
            Les corrigés et les scripts qui les produisent sont publiés sur GitHub. Les corrigés
            sont sous licence CC BY 4.0, les scripts sous licence MIT. Le mode d&apos;emploi détaillé
            (règles de forme, vérification, figures) est dans CONTRIBUTING.md. Une correction
            fusionnée est publiée sur le site, PDF recompilé compris.
          </p>
          <p className="mt-3 flex flex-wrap gap-x-5 gap-y-2 text-sm">
            <a href={DEPOT_CORRIGES_URL} className="lien">
              Voir le dépôt des corrigés
            </a>
            <a href={`${DEPOT_CORRIGES_URL}/blob/master/CONTRIBUTING.md`} className="lien">
              Lire CONTRIBUTING.md
            </a>
            <a href={`${DEPOT_CORRIGES_URL}/issues`} className="lien">
              Voir les contributions en cours
            </a>
          </p>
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
