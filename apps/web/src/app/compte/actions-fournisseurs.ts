"use server";

import { cookies } from "next/headers";

import { lireFournisseurs } from "@/lib/configCompte";
import { codeDepuisApi, TEXTES_ERREUR } from "@/lib/messagesCompte";
import { entetesInternes, origineApi, origineNavigateur } from "@/lib/origine";
import { poserSession, secretChiffrement } from "@/lib/session";
import {
  NOM_COOKIE_OAUTH,
  creerValeurs,
  dureeTransaction,
  optionsCookieOauth,
  ouvrirTransaction,
  scellerTransaction,
  transactionUtilisable,
} from "@/lib/transaction";

export type ResultatFournisseur = { erreur: string } | { ok: true };

async function effacerTransaction(): Promise<void> {
  (await cookies()).set(NOM_COOKIE_OAUTH, "", { ...optionsCookieOauth(), maxAge: 0 });
}

async function sessionDepuis(reponse: Response): Promise<ResultatFournisseur> {
  if (!reponse.ok) {
    let code = "verification";
    try {
      code = codeDepuisApi(await reponse.json());
    } catch {
      code = "verification";
    }
    return { erreur: TEXTES_ERREUR[code] ?? TEXTES_ERREUR.verification };
  }
  const corps = (await reponse.json()) as {
    access?: string;
    refresh?: string;
    mot_de_passe?: boolean;
  };
  if (!corps.access || !corps.refresh) return { erreur: TEXTES_ERREUR.verification };
  await poserSession({
    access: corps.access,
    refresh: corps.refresh,
    motDePasse: corps.mot_de_passe === true,
  });
  return { ok: true };
}

export async function terminerGoogle(credential: string): Promise<ResultatFournisseur> {
  if (!credential) return { erreur: TEXTES_ERREUR.verification };
  let reponse: Response;
  try {
    reponse = await fetch(`${origineApi()}/api/auth/google/`, {
      method: "POST",
      headers: entetesInternes({ "Content-Type": "application/json" }),
      body: JSON.stringify({ credential }),
      cache: "no-store",
    });
  } catch {
    return { erreur: TEXTES_ERREUR.verification };
  }
  return sessionDepuis(reponse);
}

export async function preparerApple(
  depuis: string,
): Promise<{ state: string; nonce: string; redirectUri: string } | { erreur: string }> {
  const config = await lireFournisseurs();
  if (!config.apple) return { erreur: TEXTES_ERREUR.fournisseur };
  let redirectUri: string;
  try {
    redirectUri = `${await origineNavigateur()}/compte/oauth/apple/retour`;
  } catch {
    return { erreur: TEXTES_ERREUR.verification };
  }
  const valeurs = creerValeurs();
  const sceau = await scellerTransaction(
    {
      fournisseur: "apple",
      state: valeurs.state,
      nonce: valeurs.nonce,
      verifier: valeurs.verifier,
      redirectUri,
      echeance: Date.now() + dureeTransaction(),
      depuis: depuis === "inscription" ? "inscription" : "connexion",
    },
    secretChiffrement(),
  );
  (await cookies()).set(NOM_COOKIE_OAUTH, sceau, optionsCookieOauth());
  return { state: valeurs.state, nonce: valeurs.nonce, redirectUri };
}

export async function terminerApple(charge: {
  code: string;
  state: string;
}): Promise<ResultatFournisseur> {
  const brut = (await cookies()).get(NOM_COOKIE_OAUTH)?.value;
  const tx = brut ? await ouvrirTransaction(brut, secretChiffrement()) : null;
  await effacerTransaction();
  if (!transactionUtilisable(tx, "apple", charge.state) || !charge.code) {
    return { erreur: TEXTES_ERREUR.etat };
  }
  let reponse: Response;
  try {
    reponse = await fetch(`${origineApi()}/api/auth/apple/`, {
      method: "POST",
      headers: entetesInternes({ "Content-Type": "application/json" }),
      body: JSON.stringify({
        code: charge.code,
        redirect_uri: tx.redirectUri,
        nonce: tx.nonce,
      }),
      cache: "no-store",
    });
  } catch {
    return { erreur: TEXTES_ERREUR.verification };
  }
  return sessionDepuis(reponse);
}
