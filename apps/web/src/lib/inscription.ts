/**
 * Inscription allégée (#226). La longueur minimale du mot de passe
 * reste celle de Django (`MinimumLengthValidator`) : cette saisie
 * ne la redemande pas, et n'exige pas de confirmation.
 */

/** Retour accepté après connexion : une fiche d'épreuve, au besoin sur un onglet. */
const ENSUITE = /^\/epreuves\/[a-z0-9][a-z0-9_-]{0,158}(?:\?doc=(?:sujet|copie|corrige))?$/i;

/** Retour après connexion : une fiche, sinon le compte. Jamais une URL externe. */
export function destinationApresCompte(brut: string): string {
  const valeur = brut.trim();
  return ENSUITE.test(valeur) ? valeur : "/compte";
}

export const AVANTAGES_COMPTE = [
  "Poser une question sur un corrigé",
  "Signaler une erreur",
  "Proposer une modification d'un passage",
] as const;

/** Route prévue par #217. La page peut arriver dans une autre PR. */
export const HREF_CONFIDENTIALITE = "/confidentialite";

/**
 * Une seule ligne dans la carte (400 px). La finalité et la base légale
 * sont nommées ; le détail est sur la politique de confidentialité.
 */
export const MENTION_RGPD = "Finalité : vous identifier. Base légale : art. 6(1)(b).";

/** Visible dans la ligne. Le nom accessible reste complet. */
export const LIBELLE_LIEN_CONFIDENTIALITE = "Politique";
export const NOM_LIEN_CONFIDENTIALITE = "Politique de confidentialité";

export const LIBELLE_QUINZE = "J'ai au moins 15 ans et j'ai lu la mention ci-dessus.";

export function validerSaisieInscription(saisie: {
  email: string;
  password: string;
  quinze: unknown;
}): string | null {
  if (saisie.quinze !== "oui") {
    return "Le service ne s'adresse pas aux moins de 15 ans.";
  }
  if (!saisie.email.trim() || saisie.password === "") {
    return "Indiquez l'e-mail et le mot de passe.";
  }
  return null;
}

/** `?ensuite=` accepté, ou absent quand la destination retombe sur le compte. */
export function ensuiteFormulaire(brut: string): string | undefined {
  const destination = destinationApresCompte(brut);
  return destination === "/compte" ? undefined : destination;
}
