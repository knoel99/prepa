import type { Metadata } from "next";
import Link from "next/link";

import { PLACEHOLDER_KIM } from "@/lib/pagesLegales";
import { metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Politique de confidentialité",
  description:
    "Le site se lit sans compte et n'enregistre rien de la lecture. Seul le choix du thème est gardé, dans votre navigateur.",
  canonical: "/confidentialite",
});

export default function Confidentialite() {
  return (
    <div className="cadre mx-auto max-w-3xl">
      <h1 className="titre-page">Politique de confidentialité</h1>
      <div className="mt-6 flex flex-col gap-4">
        <section className="surface p-5">
          <h2 className="titre-section">Responsable du traitement</h2>
          <p className="mt-3">{PLACEHOLDER_KIM}</p>
          <p className="mt-3">
            L&apos;éditeur est précisé dans les{" "}
            <Link href="/mentions-legales" prefetch={false} className="lien">
              mentions légales
            </Link>
            .
          </p>
          <p className="mt-3">
            Le site n&apos;a pas de compte : il ne demande ni nom, ni adresse e-mail, ni mot de
            passe. La lecture du catalogue n&apos;enregistre rien.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Cookies et stockage</h2>
          <p className="mt-3">
            Le site ne pose aucun cookie. Si vous choisissez un thème clair ou sombre, ce choix est
            gardé dans votre navigateur (stockage local, clé <code>theme</code>) : il n&apos;est
            jamais envoyé au serveur ni à un tiers, et vous l&apos;effacez avec les données du site.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Adresse IP</h2>
          <p className="mt-3">
            Pour limiter le nombre de requêtes par visiteur, le serveur garde votre adresse IP en
            mémoire, le temps d&apos;une fenêtre d&apos;une minute. Elle n&apos;est pas enregistrée
            en base, ni recoupée, ni transmise à un tiers.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Contributions sur GitHub</h2>
          <p className="mt-3">
            Signaler une erreur ou proposer une correction se fait sur GitHub, hors du site. Ce que
            vous y publiez (issue, pull request, identifiant GitHub) relève de GitHub et de sa
            propre politique de confidentialité ; le site n&apos;en reçoit rien.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Prestataires</h2>
          <p className="mt-3">
            Le site n&apos;intègre aucune IA : rien de ce que vous lisez n&apos;est envoyé à un
            modèle.
          </p>
          <p className="mt-3">
            Les dons passent par une page de paiement Stripe, hors du site. Stripe y recueille les
            données du paiement sous sa propre politique de confidentialité ; le site n&apos;en
            reçoit pas le détail.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Droits</h2>
          <p className="mt-3">
            Pour toute demande, le contact est {PLACEHOLDER_KIM}. Vous pouvez déposer une
            réclamation auprès de la{" "}
            <a className="lien" href="https://www.cnil.fr/fr/plaintes">
              CNIL
            </a>
            .
          </p>
        </section>
      </div>
      <p className="mt-6">
        Pas de mesure d&apos;audience, pas de suivi d&apos;erreurs, pas de paiement sur le site,
        pas de lettre d&apos;information.
      </p>
    </div>
  );
}
