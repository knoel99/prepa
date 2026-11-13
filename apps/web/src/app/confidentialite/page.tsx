import type { Metadata } from "next";
import Link from "next/link";

import { PLACEHOLDER_KIM } from "@/lib/pagesLegales";
import { ADRESSE_EXPEDITEUR, MARQUE } from "@/lib/marque";
import { metaPage } from "@/lib/seo";

export const metadata: Metadata = metaPage({
  titre: "Politique de confidentialité",
  description:
    "Données enregistrées par le compte et les discussions, et prestataire des dons.",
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
          <p className="mt-3">La lecture du catalogue n&apos;enregistre rien.</p>
          <p className="mt-3">Un compte est créé parce que vous l&apos;avez demandé.</p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Compte</h2>
          <p className="mt-3">
            L&apos;adresse e-mail est enregistrée. Elle sert aussi d&apos;identifiant, en
            minuscules.
          </p>
          <p className="mt-3">
            Le mot de passe est haché s&apos;il a été choisi. Il est inutilisable si le compte
            vient d&apos;un fournisseur.
          </p>
          <p className="mt-3">
            La date de création et la date de dernière connexion sont enregistrées. Le compte est
            marqué actif ou non. Il est marqué compte d&apos;administration ou non.
          </p>
          <p className="mt-3">Le nom n&apos;est pas demandé.</p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Connexion par un fournisseur</h2>
          <p className="mt-3">
            Ces données n&apos;existent que si vous utilisez cette connexion. Les fournisseurs
            possibles sont Google, Apple, GitHub et ChatGPT.
          </p>
          <p className="mt-3">
            Le site garde le fournisseur, l&apos;émetteur du jeton, l&apos;identifiant de
            l&apos;application, l&apos;identifiant stable chez le fournisseur, et la date.
          </p>
          <p className="mt-3">
            Pour Google, seuls cet identifiant stable et l&apos;e-mail sont lus. Ni le nom ni la
            photo ne sont enregistrés.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Messages électroniques</h2>
          <p className="mt-3">
            Deux messages partent en texte brut. L&apos;un confirme l&apos;adresse. L&apos;autre
            réinitialise le mot de passe.
          </p>
          <p className="mt-3">
            L&apos;expéditeur est {MARQUE} &lt;{ADRESSE_EXPEDITEUR}&gt;. Cette
            adresse ne reçoit pas de courrier. Aucun prestataire de messagerie n&apos;est nommé.
          </p>
          <p className="mt-3">
            Par défaut, chaque lien vit 24 heures. Les deux messages partagent cette durée.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Discussions</h2>
          <p className="mt-3">Le titre et le texte sont enregistrés.</p>
          <p className="mt-3">
            La signature publique est « Membre n° » suivi du numéro de compte.
          </p>
          <p className="mt-3">
            Après la suppression du compte, les messages restent. La signature devient « Compte
            supprimé ».
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Autres écrits</h2>
          <p className="mt-3">
            Certains écrits restent après la suppression du compte. Ils ne figurent pas tous dans
            l&apos;export JSON.
          </p>
          <p className="mt-3">
            Ce sont les modifications proposées sur un corrigé et l&apos;enregistrement qu&apos;un
            corrigé a été validé ou annulé.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Cookies</h2>
          <p className="mt-3">
            Le cookie <code>bellecopie_session</code> est HttpOnly et dure 24 heures. Il contient
            l&apos;identifiant de compte, le rôle, les jetons d&apos;accès et de rafraîchissement,
            et un indicateur de mot de passe. Il ne contient pas l&apos;e-mail.
          </p>
          <p className="mt-3">
            Le cookie <code>bellecopie_oauth</code> est HttpOnly et dure 10 minutes. Il n&apos;existe
            que pendant une connexion par fournisseur.
          </p>
          <p className="mt-3">
            Le cookie <code>bc_visiteur</code> est HttpOnly et dure 390 jours (moins de 13 mois).
            Il contient un identifiant tiré au hasard, sans lien avec un compte, et ne sert
            qu&apos;à une chose : compter les vues d&apos;une fiche (un visiteur compte une fois par
            fiche tant qu&apos;il y revient dans les 30 minutes). Le serveur n&apos;en garde
            qu&apos;une empreinte chiffrée (HMAC), effacée après 30 minutes d&apos;inactivité ;
            aucune adresse IP n&apos;est conservée, rien n&apos;est recoupé ni transmis à un tiers.
            Cette mesure d&apos;audience à finalité unique est exemptée de consentement : il n&apos;y
            a donc pas de bandeau.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Ce qui n&apos;est pas demandé</h2>
          <p className="mt-3">
            Le nom, la photo, la date de naissance, le téléphone et l&apos;adresse postale ne sont
            pas demandés. L&apos;adresse IP n&apos;est pas enregistrée en base.
          </p>
          <p className="mt-3">
            La case « 15 ans » n&apos;existe que sur l&apos;inscription par mot de passe. Elle
            n&apos;est pas enregistrée. L&apos;inscription par fournisseur ne la demande pas.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Prestataires</h2>
          <p className="mt-3">
            Le site n&apos;intègre aucune IA : ni le compte ni les discussions ne sont envoyés à un
            modèle.
          </p>
          <p className="mt-3">
            Les dons passent par une page de paiement Stripe, hors du site. Stripe y recueille les
            données du paiement sous sa propre politique de confidentialité ; le site n&apos;en
            reçoit pas le détail et ne relie pas un don à un compte.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Scripts</h2>
          <p className="mt-3">
            Les scripts Google et Apple ne se chargent que sur les pages de{" "}
            <Link href="/compte/connexion" prefetch={false} className="lien">
              connexion
            </Link>{" "}
            et d&apos;<Link href="/compte/inscription" prefetch={false} className="lien">
              inscription
            </Link>.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Durées</h2>
          <p className="mt-3">Les données sont conservées tant que le compte existe.</p>
          <p className="mt-3">
            La suppression depuis la{" "}
            <Link href="/compte" prefetch={false} className="lien">
              page du compte
            </Link>{" "}
            est immédiate. Aucune purge des comptes inactifs n&apos;est faite.
          </p>
          <p className="mt-3">
            Les fils publics restent, signés « Compte supprimé ». Les jetons des liens e-mail
            expirent avec le lien.
          </p>
        </section>

        <section className="surface p-5">
          <h2 className="titre-section">Droits</h2>
          <p className="mt-3">
            L&apos;accès et la portabilité passent par l&apos;export du compte, depuis la{" "}
            <Link href="/compte" prefetch={false} className="lien">
              page du compte
            </Link>
            . Cet export ne contient pas tous les écrits de la section « Autres écrits ».
          </p>
          <p className="mt-3">
            L&apos;effacement se fait en supprimant le compte, avec les exceptions déjà dites.
          </p>
          <p className="mt-3">
            Pour une autre demande, le contact est {PLACEHOLDER_KIM}. Vous pouvez déposer une
            réclamation auprès de la{" "}
            <a className="lien" href="https://www.cnil.fr/fr/plaintes">
              CNIL
            </a>
            .
          </p>
        </section>
      </div>
      <p className="mt-6">
        Pas d&apos;autre mesure d&apos;audience que ce compteur de vues anonyme, pas de suivi
        d&apos;erreurs, pas de paiement sur le site, pas
        de lettre d&apos;information.
      </p>
    </div>
  );
}
