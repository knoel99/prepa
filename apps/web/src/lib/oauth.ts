import { NextResponse, type NextRequest } from "next/server";

import { codeDepuisApi } from "./messagesCompte";
import { NOM_COOKIE } from "./cookie";
import { entetesInternes, origineApi } from "./origine";
import { optionsCookieSession, secretChiffrement, valeurSession } from "./session";
import {
  NOM_COOKIE_OAUTH,
  creerValeurs,
  dureeTransaction,
  optionsCookieOauth,
  ouvrirTransaction,
  scellerTransaction,
  transactionUtilisable,
  type TransactionOauth,
} from "./transaction";

function origineDe(request: NextRequest): string {
  const hote = (request.headers.get("x-forwarded-host") ?? request.headers.get("host") ?? "")
    .split(",")[0]
    .trim();
  const proto = (request.headers.get("x-forwarded-proto") ?? "http").split(",")[0].trim();
  if (!hote || (proto !== "http" && proto !== "https")) return request.nextUrl.origin;
  return `${proto}://${hote}`;
}

function pageDe(depuis: string | null | undefined): "connexion" | "inscription" {
  return depuis === "inscription" ? "inscription" : "connexion";
}

function rediriger(origine: string, chemin: string, cookieOauthVide = false): NextResponse {
  const reponse = NextResponse.redirect(new URL(chemin, origine));
  if (cookieOauthVide) {
    reponse.cookies.set(NOM_COOKIE_OAUTH, "", { ...optionsCookieOauth(), maxAge: 0 });
  }
  return reponse;
}

export async function demarrer(request: NextRequest, fournisseur: string): Promise<NextResponse> {
  if (fournisseur !== "github" && fournisseur !== "openai") {
    return NextResponse.json({ detail: "Fournisseur inconnu." }, { status: 404 });
  }
  const origine = origineDe(request);
  const depuis = pageDe(request.nextUrl.searchParams.get("depuis"));
  const redirectUri = `${origine}/compte/oauth/${fournisseur}/retour`;
  const valeurs = creerValeurs();
  const transaction: TransactionOauth = {
    fournisseur,
    state: valeurs.state,
    nonce: valeurs.nonce,
    verifier: valeurs.verifier,
    redirectUri,
    echeance: Date.now() + dureeTransaction(),
    depuis,
  };
  const corps: Record<string, string> = {
    state: valeurs.state,
    code_challenge: valeurs.challenge,
    redirect_uri: redirectUri,
  };
  if (fournisseur === "openai") corps.nonce = valeurs.nonce;
  let amont: Response;
  try {
    amont = await fetch(`${origineApi()}/api/auth/${fournisseur}/autoriser/`, {
      method: "POST",
      headers: entetesInternes({ "Content-Type": "application/json" }),
      body: JSON.stringify(corps),
      cache: "no-store",
    });
  } catch {
    return rediriger(origine, `/compte/${depuis}?erreur=fournisseur`);
  }
  if (!amont.ok) {
    let code = "verification";
    try {
      code = codeDepuisApi(await amont.json());
    } catch {
      code = "verification";
    }
    return rediriger(origine, `/compte/${depuis}?erreur=${code}`);
  }
  const json = (await amont.json()) as { url?: string };
  if (!json.url || !json.url.startsWith("https://")) {
    return rediriger(origine, `/compte/${depuis}?erreur=verification`);
  }
  const reponse = NextResponse.redirect(json.url);
  reponse.cookies.set(
    NOM_COOKIE_OAUTH,
    await scellerTransaction(transaction, secretChiffrement()),
    optionsCookieOauth(),
  );
  return reponse;
}

export async function terminerRedirection(
  request: NextRequest,
  fournisseur: string,
): Promise<NextResponse> {
  const origine = origineDe(request);
  const brut = request.cookies.get(NOM_COOKIE_OAUTH)?.value;
  const tx = brut ? await ouvrirTransaction(brut, secretChiffrement()) : null;
  const depuis = tx?.depuis ?? "connexion";
  const echec = (code: string) => rediriger(origine, `/compte/${depuis}?erreur=${code}`, true);
  if (fournisseur !== "github" && fournisseur !== "openai") {
    return echec("verification");
  }
  if (request.nextUrl.searchParams.get("error")) return echec("annulation");
  const state = request.nextUrl.searchParams.get("state");
  const code = request.nextUrl.searchParams.get("code");
  if (!transactionUtilisable(tx, fournisseur, state) || !code) return echec("etat");
  let amont: Response;
  try {
    amont = await fetch(`${origineApi()}/api/auth/${fournisseur}/`, {
      method: "POST",
      headers: entetesInternes({ "Content-Type": "application/json" }),
      body: JSON.stringify({
        code,
        redirect_uri: tx.redirectUri,
        code_verifier: tx.verifier,
        nonce: tx.nonce,
      }),
      cache: "no-store",
    });
  } catch {
    return echec("verification");
  }
  if (!amont.ok) {
    let motif = "verification";
    try {
      motif = codeDepuisApi(await amont.json());
    } catch {
      motif = "verification";
    }
    return echec(motif);
  }
  const jetons = (await amont.json()) as {
    access?: string;
    refresh?: string;
    mot_de_passe?: boolean;
  };
  if (!jetons.access || !jetons.refresh) return echec("verification");
  const reponse = NextResponse.redirect(new URL("/compte", origine));
  reponse.cookies.set(
    NOM_COOKIE,
    await valeurSession({
      access: jetons.access,
      refresh: jetons.refresh,
      motDePasse: jetons.mot_de_passe === true,
    }),
    optionsCookieSession(),
  );
  reponse.cookies.set(NOM_COOKIE_OAUTH, "", { ...optionsCookieOauth(), maxAge: 0 });
  return reponse;
}
