import { createHash, randomBytes, timingSafeEqual } from "node:crypto";

import { EncryptJWT, jwtDecrypt } from "jose";

export const NOM_COOKIE_OAUTH = "bellecopie_oauth";
const DUREE_MS = 10 * 60 * 1000;

export type TransactionOauth = {
  fournisseur: "github" | "openai" | "apple";
  state: string;
  nonce: string;
  verifier: string;
  redirectUri: string;
  echeance: number;
  depuis: "connexion" | "inscription";
};

export function creerValeurs(): {
  state: string;
  nonce: string;
  verifier: string;
  challenge: string;
} {
  const state = randomBytes(32).toString("base64url");
  const nonce = randomBytes(32).toString("base64url");
  const verifier = randomBytes(32).toString("base64url");
  const challenge = createHash("sha256").update(verifier).digest("base64url");
  return { state, nonce, verifier, challenge };
}

export function dureeTransaction(): number {
  return DUREE_MS;
}

export function memesSecrets(gauche: string, droite: string): boolean {
  const a = Buffer.from(gauche);
  const b = Buffer.from(droite);
  if (a.length !== b.length) return false;
  return timingSafeEqual(a, b);
}

export function transactionUtilisable(
  tx: TransactionOauth | null,
  fournisseur: string,
  state: string | null,
): tx is TransactionOauth {
  if (!tx || !state) return false;
  if (tx.echeance <= Date.now()) return false;
  if (tx.fournisseur !== fournisseur) return false;
  return memesSecrets(tx.state, state);
}

function cle(secret: string): Uint8Array {
  return createHash("sha256").update(secret).digest();
}

export function optionsCookieOauth() {
  return {
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "lax" as const,
    path: "/",
    maxAge: DUREE_MS / 1000,
  };
}

export async function scellerTransaction(tx: TransactionOauth, secret: string): Promise<string> {
  return new EncryptJWT({ ...tx })
    .setProtectedHeader({ alg: "dir", enc: "A256GCM" })
    .setIssuedAt()
    .setExpirationTime("10m")
    .encrypt(cle(secret));
}

export async function ouvrirTransaction(
  jeton: string,
  secret: string,
): Promise<TransactionOauth | null> {
  try {
    const { payload } = await jwtDecrypt(jeton, cle(secret));
    const fournisseur = payload.fournisseur;
    const state = payload.state;
    const nonce = payload.nonce;
    const verifier = payload.verifier;
    const redirectUri = payload.redirectUri;
    const echeance = payload.echeance;
    const depuis = payload.depuis;
    if (
      (fournisseur !== "github" && fournisseur !== "openai" && fournisseur !== "apple") ||
      typeof state !== "string" ||
      typeof nonce !== "string" ||
      typeof verifier !== "string" ||
      typeof redirectUri !== "string" ||
      typeof echeance !== "number" ||
      (depuis !== "connexion" && depuis !== "inscription")
    ) {
      return null;
    }
    if (echeance <= Date.now()) return null;
    return { fournisseur, state, nonce, verifier, redirectUri, echeance, depuis };
  } catch {
    return null;
  }
}
