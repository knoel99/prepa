import { messageErreurApi } from "@/lib/discussions";
import {
  lireDetail,
  lirePageSujets,
  type SujetDetail,
  type SujetResume,
} from "@/lib/entrainement";
import { entetesInternes, origineApi } from "@/lib/origine";
import { poserSecretFront } from "@/lib/secretFront";
import { jetonAccesSansRafraichir } from "@/lib/session";

const BASE = "/api/catalog/entrainement/sujets/";

async function lire(chemin: string): Promise<
  { ok: true; donnees: unknown } | { ok: false; statut: number; erreur: string }
> {
  const access = await jetonAccesSansRafraichir();
  if (!access) return { ok: false, statut: 401, erreur: "Session expirée : reconnectez-vous." };
  const entetes = entetesInternes({ Authorization: `Bearer ${access}` });
  poserSecretFront(entetes);
  let reponse: Response;
  try {
    reponse = await fetch(`${origineApi()}${BASE}${chemin}`, {
      headers: entetes,
      cache: "no-store",
    });
  } catch {
    return { ok: false, statut: 0, erreur: "Les sujets n'ont pas répondu. Réessayez." };
  }
  if (!reponse.ok) {
    const brut = await reponse.json().catch(() => null);
    return { ok: false, statut: reponse.status, erreur: messageErreurApi(brut, "Lecture impossible.") };
  }
  return { ok: true, donnees: await reponse.json().catch(() => null) };
}

export async function chargerListe(): Promise<{ sujets: SujetResume[]; erreur?: string }> {
  const recu = await lire("");
  if (!recu.ok) return { sujets: [], erreur: recu.erreur };
  const sujets = lirePageSujets(recu.donnees);
  if (!sujets) return { sujets: [], erreur: "Réponse illisible." };
  return { sujets };
}

export async function chargerSujet(
  slug: string,
): Promise<{ sujet: SujetDetail } | { erreur: string; statut: number }> {
  const recu = await lire(`${encodeURIComponent(slug)}/`);
  if (!recu.ok) return { erreur: recu.erreur, statut: recu.statut };
  const sujet = lireDetail(recu.donnees);
  if (!sujet) return { erreur: "Réponse illisible.", statut: 502 };
  return { sujet };
}
