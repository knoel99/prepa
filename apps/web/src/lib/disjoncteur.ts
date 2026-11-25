/**
 * Disjoncteur des appels du front vers l'API.
 *
 * Pendant un redéploiement de l'API, ses appels restent bloqués jusqu'au délai
 * (3 s, deux tentatives) : une fiche jamais vue mettait 12 s à échouer (métadonnées
 * puis page), et sous la charge des robots ces requêtes s'empilaient jusqu'à
 * bloquer le front (banc 0,5 CPU, 25 novembre 2026). Après `seuil` échecs réseau
 * de suite, le disjoncteur s'ouvre : pendant `pauseMs`, les appels ne touchent plus
 * l'API et échouent tout de suite (sauf donnée en cache, ci-dessous). Ensuite, un
 * seul appel d'essai passe ; un succès referme le disjoncteur, un échec le rouvre.
 *
 * Seuls les échecs réseau (délai dépassé, connexion refusée ou coupée) et les
 * réponses 502/503/504 comptent. Une réponse de l'API, même 404 ou 500, prouve
 * qu'elle répond.
 *
 * Disjoncteur ouvert, l'appel passe quand même par le `fetch` de Next, mais avec un
 * signal déjà annulé : Next lit son cache de données avant le réseau, donc une
 * donnée déjà vue (même périmée) est servie ; une donnée jamais vue échoue aussitôt.
 */

export class ApiInjoignable extends Error {
  constructor() {
    super("API momentanément injoignable");
    this.name = "ApiInjoignable";
  }
}

export type Disjoncteur = {
  /**
   * Appel protégé. `faire(coupe)` : sans `coupe`, l'appel normal ; avec `coupe` (signal
   * déjà annulé, disjoncteur ouvert), la lecture du cache seule. `ApiInjoignable` si
   * elle échoue.
   */
  appeler(faire: (coupe?: AbortSignal) => Promise<Response>): Promise<Response>;
  /** État lisible pour les tests et les journaux. */
  etat(): "ferme" | "ouvert" | "essai";
};

const STATUTS_INJOIGNABLE = new Set([502, 503, 504]);

export function creerDisjoncteur(options?: {
  seuil?: number;
  pauseMs?: number;
  maintenant?: () => number;
  /** Journal des ouvertures et fermetures (lisible dans les journaux Render). */
  noter?: (message: string) => void;
}): Disjoncteur {
  const noter = options?.noter ?? (() => {});
  const seuil = options?.seuil ?? 2;
  const pauseMs = options?.pauseMs ?? 5_000;
  const maintenant = options?.maintenant ?? Date.now;
  let echecs = 0;
  let ouvertJusqua = 0;
  let essaiEnCours = false;

  const etat = (): "ferme" | "ouvert" | "essai" => {
    if (echecs < seuil) return "ferme";
    return maintenant() < ouvertJusqua || essaiEnCours ? "ouvert" : "essai";
  };

  const echec = (cause: string) => {
    echecs += 1;
    if (echecs >= seuil) {
      ouvertJusqua = maintenant() + pauseMs;
      noter(`API injoignable (${cause}, ${echecs} échecs de suite) : appels coupés ${pauseMs / 1000} s`);
    }
  };

  return {
    etat,
    async appeler(faire) {
      const courant = etat();
      if (courant === "ouvert") {
        try {
          return await faire(AbortSignal.abort());
        } catch {
          throw new ApiInjoignable();
        }
      }
      const essai = courant === "essai";
      if (essai) essaiEnCours = true;
      try {
        const reponse = await faire();
        if (STATUTS_INJOIGNABLE.has(reponse.status)) echec(`HTTP ${reponse.status}`);
        else {
          if (echecs >= seuil) noter("API de nouveau joignable : appels rétablis");
          echecs = 0;
        }
        return reponse;
      } catch (erreur) {
        echec(erreur instanceof Error ? erreur.name : "erreur");
        throw erreur;
      } finally {
        if (essai) essaiEnCours = false;
      }
    },
  };
}
