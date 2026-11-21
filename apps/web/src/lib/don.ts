/**
 * Lien de don : un lien de paiement Stripe, lu côté serveur dans
 * `BELLECOPIE_LIEN_DON`. Seuls `https://buy.stripe.com/…` et
 * `https://donate.stripe.com/…` sont acceptés ; toute autre valeur est ignorée.
 */

const HOTES_DON = new Set(["buy.stripe.com", "donate.stripe.com"]);

export function lienDonValide(brut: string | undefined | null): string | null {
  const valeur = (brut ?? "").trim();
  if (!valeur) return null;
  let url: URL;
  try {
    url = new URL(valeur);
  } catch {
    return null;
  }
  if (url.protocol !== "https:" || !HOTES_DON.has(url.hostname)) return null;
  if (url.username || url.password || url.port) return null;
  if (url.pathname.length < 2) return null;
  return url.href;
}

/**
 * Lecture de la variable au rendu : à chaque requête sur `/soutenir` (qui appelle
 * `connection()`), au build ou à la régénération pour le lien du pied de page.
 */
export function lienDon(): string | null {
  return lienDonValide(process.env.BELLECOPIE_LIEN_DON);
}

export const DONS_BIENTOT = "Les dons ouvriront bientôt.";
