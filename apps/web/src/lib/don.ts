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

/** Début des dons : les paiements plus anciens du compte Stripe (2021) ne sont pas des dons au site. */
export const DEBUT_DONS = "2026-12-21";

type SessionStripe = { amount_total: number | null; currency: string | null; payment_status: string; payment_link: string | null };

/** Somme en euros des sessions payées par un lien de paiement (le lien de don), montants bruts. */
export function sommeDons(sessions: SessionStripe[]): number {
  const centimes = sessions
    .filter((s) => s.payment_link && s.payment_status === "paid" && s.currency === "eur")
    .reduce((t, s) => t + (s.amount_total ?? 0), 0);
  return centimes / 100;
}

/**
 * Total des dons lu dans Stripe avec la clé restreinte `STRIPE_CLE_LECTURE` (lecture des
 * Checkout Sessions seulement), relu au plus une fois par heure. `null` sans clé ou si Stripe
 * ne répond pas : la page reprend alors le total recopié à la main (`DONS_RECUS`).
 */
export async function donsStripe(cle = process.env.STRIPE_CLE_LECTURE): Promise<number | null> {
  if (!cle?.trim()) return null;
  const depuis = Math.floor(Date.parse(`${DEBUT_DONS}T00:00:00Z`) / 1000);
  const sessions: SessionStripe[] = [];
  let apres = "";
  try {
    // shortcut: 20 pages de 100 sessions au plus ; paginer par date si les dons dépassent 2 000.
    for (let page = 0; page < 20; page += 1) {
      const url = `https://api.stripe.com/v1/checkout/sessions?limit=100&status=complete&created[gte]=${depuis}${apres}`;
      const reponse = await fetch(url, {
        headers: { Authorization: `Bearer ${cle.trim()}` },
        next: { revalidate: 3600 },
        signal: AbortSignal.timeout(5000),
      });
      if (!reponse.ok) return null;
      const corps = (await reponse.json()) as { data: (SessionStripe & { id: string })[]; has_more: boolean };
      sessions.push(...corps.data);
      if (!corps.has_more || corps.data.length === 0) break;
      apres = `&starting_after=${corps.data.at(-1)!.id}`;
    }
  } catch {
    return null;
  }
  return sommeDons(sessions);
}
