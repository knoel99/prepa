/**
 * Lien de don : un lien de paiement Stripe, lu côté serveur dans
 * `BELLECOPIE_LIEN_DON`. Seuls `https://buy.stripe.com/…` et
 * `https://donate.stripe.com/…` sont acceptés ; toute autre valeur est ignorée.
 */
import { requeteHttp } from "../serveur/httpClient.ts";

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

/** Lecture de la variable au rendu (sans figer au build). */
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

const CACHE_DONS_MS = 300_000;
let cacheDons: { cle: string; valeur: number; expireA: number } | null = null;
let lectureDons: Promise<number | null> | null = null;

/**
 * Total des dons lu dans Stripe avec la clé restreinte `STRIPE_SECRET_KEY` (lecture des
 * Checkout Sessions seulement), relu au plus toutes les 5 minutes. `null` sans clé ou si Stripe
 * ne répond pas : la page affiche alors « N/A », jamais un total inventé.
 */
export async function donsStripe(cle = process.env.STRIPE_SECRET_KEY): Promise<number | null> {
  const jeton = cle?.trim();
  if (!jeton) return null;
  const maintenant = Date.now();
  if (cacheDons && cacheDons.cle === jeton && maintenant < cacheDons.expireA) {
    return cacheDons.valeur;
  }
  if (lectureDons) return lectureDons;

  lectureDons = (async () => {
    const depuis = Math.floor(Date.parse(`${DEBUT_DONS}T00:00:00Z`) / 1000);
    const sessions: SessionStripe[] = [];
    let apres = "";
    try {
      // shortcut: 20 pages de 100 sessions au plus ; paginer par date si les dons dépassent 2 000.
      for (let page = 0; page < 20; page += 1) {
        const url = `https://api.stripe.com/v1/checkout/sessions?limit=100&status=complete&created[gte]=${depuis}${apres}`;
        const reponse = await requeteHttp(url, {
          headers: { Authorization: `Bearer ${jeton}` },
          delaiMs: 5000,
        });
        if (reponse.status < 200 || reponse.status >= 300) return null;
        const corps = JSON.parse(reponse.corps.toString("utf8")) as {
          data: (SessionStripe & { id: string })[];
          has_more: boolean;
        };
        sessions.push(...corps.data);
        if (!corps.has_more || corps.data.length === 0) break;
        apres = `&starting_after=${corps.data.at(-1)!.id}`;
      }
    } catch {
      return null;
    }
    const total = sommeDons(sessions);
    cacheDons = { cle: jeton, valeur: total, expireA: Date.now() + CACHE_DONS_MS };
    return total;
  })().finally(() => {
    lectureDons = null;
  });

  return lectureDons;
}
