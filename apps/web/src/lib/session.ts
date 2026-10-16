import { createHash } from "node:crypto";

import { EncryptJWT, jwtDecrypt } from "jose";
import { cookies } from "next/headers";

import { NOM_COOKIE } from "./cookie";
import { entetesInternes, origineApi } from "./origine";
import { issueDuRafraichissement } from "./rafraichissement";
import { fetchAvecReprise } from "./reprise";

const DUREE_SECONDES = 60 * 60 * 24;

export type SessionPublique = {
  id: number;
  role: string;
  motDePasse: boolean;
};

type SessionScellee = SessionPublique & {
  access: string;
  refresh: string;
  accessExp: number;
};

export function secretChiffrement(): string {
  const pose = process.env.AUTH_SESSION_SECRET?.trim();
  if (pose) return pose;
  if (process.env.NODE_ENV !== "production") {
    return "dev-session-insecure-ne-pas-utiliser-en-prod";
  }
  throw new Error("AUTH_SESSION_SECRET est obligatoire en production.");
}

function cle(): Uint8Array {
  return createHash("sha256").update(secretChiffrement()).digest();
}

export function optionsCookieSession() {
  return {
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "lax" as const,
    path: "/",
    maxAge: DUREE_SECONDES,
  };
}

async function sceller(session: SessionScellee): Promise<string> {
  return new EncryptJWT({ ...session })
    .setProtectedHeader({ alg: "dir", enc: "A256GCM" })
    .setIssuedAt()
    .setExpirationTime("1d")
    .encrypt(cle());
}

async function ouvrir(jeton: string): Promise<SessionScellee | null> {
  try {
    const { payload } = await jwtDecrypt(jeton, cle());
    const id = payload.id;
    const role = payload.role;
    const access = payload.access;
    const refresh = payload.refresh;
    const accessExp = payload.accessExp;
    const motDePasse = payload.motDePasse;
    if (
      typeof id !== "number" ||
      typeof role !== "string" ||
      typeof access !== "string" ||
      typeof refresh !== "string" ||
      typeof accessExp !== "number"
    ) {
      return null;
    }
    return {
      id,
      role,
      access,
      refresh,
      accessExp,
      motDePasse: typeof motDePasse === "boolean" ? motDePasse : true,
    };
  } catch {
    return null;
  }
}

function claimsAcces(jwt: string): { user_id: number; exp: number; role?: string } {
  const partie = jwt.split(".")[1];
  if (!partie) throw new Error("Jeton illisible.");
  const json = JSON.parse(Buffer.from(partie, "base64url").toString("utf8")) as {
    user_id?: unknown;
    exp?: unknown;
    role?: unknown;
  };
  // SimpleJWT sérialise user_id en chaîne.
  const brut = json.user_id;
  const userId = typeof brut === "number" ? brut : typeof brut === "string" ? Number(brut) : NaN;
  if (!Number.isInteger(userId) || typeof json.exp !== "number") {
    throw new Error("Jeton incomplet.");
  }
  return {
    user_id: userId,
    exp: json.exp,
    role: typeof json.role === "string" ? json.role : undefined,
  };
}

export async function valeurSession(jetons: {
  access: string;
  refresh: string;
  motDePasse?: boolean;
}): Promise<string> {
  const claims = claimsAcces(jetons.access);
  return sceller({
    id: claims.user_id,
    role: claims.role ?? "etudiant",
    access: jetons.access,
    refresh: jetons.refresh,
    accessExp: claims.exp,
    motDePasse: jetons.motDePasse ?? true,
  });
}

export async function poserSession(jetons: {
  access: string;
  refresh: string;
  motDePasse?: boolean;
}): Promise<void> {
  const scelle = await valeurSession(jetons);
  (await cookies()).set(NOM_COOKIE, scelle, optionsCookieSession());
}

export async function effacerCookie(): Promise<void> {
  const options = optionsCookieSession();
  // delete() pose Expires à l'époque. maxAge: 0 est ignoré par le normaliseur
  // de cookies (0 est falsy) et certains navigateurs ne retirent pas le cookie.
  (await cookies()).delete({
    name: NOM_COOKIE,
    path: options.path,
    httpOnly: options.httpOnly,
    secure: options.secure,
    sameSite: options.sameSite,
  });
}

async function lireSessionScellee(): Promise<SessionScellee | null> {
  const brut = (await cookies()).get(NOM_COOKIE)?.value;
  if (!brut) return null;
  return ouvrir(brut);
}

/** Ce que l'interface peut afficher : identifiant et rôle, jamais l'e-mail ni les jetons. */
export async function lireSessionPublique(): Promise<SessionPublique | null> {
  const session = await lireSessionScellee();
  if (!session) return null;
  return { id: session.id, role: session.role, motDePasse: session.motDePasse };
}

type ResultatRafraichissement =
  | { ok: true; access: string }
  | { ok: false; effacer: boolean };

async function rafraichir(session: SessionScellee): Promise<ResultatRafraichissement> {
  let reponse: Response;
  try {
    reponse = await fetchAvecReprise(`${origineApi()}/api/auth/jeton/rafraichir/`, {
      method: "POST",
      headers: entetesInternes({ "Content-Type": "application/json" }),
      body: JSON.stringify({ refresh: session.refresh }),
      cache: "no-store",
    }, { delaiMs: 20_000 });
  } catch {
    return { ok: false, effacer: false };
  }
  const issu = await issueDuRafraichissement(reponse);
  if (!issu.ok) {
    if (issu.effacer) await effacerCookie();
    return { ok: false, effacer: issu.effacer };
  }
  await poserSession({
    access: issu.access,
    refresh: issu.refresh ?? session.refresh,
    motDePasse: session.motDePasse,
  });
  return { ok: true, access: issu.access };
}

export type MotifJeton = "absent" | "expire" | "indisponible";

/**
 * Jeton d'accès encore accepté, ou le motif du refus.
 * `expire` : la session était là, le renouvellement est refusé.
 */
export async function jetonAccesOuMotif(): Promise<
  { ok: true; access: string } | { ok: false; motif: MotifJeton }
> {
  const session = await lireSessionScellee();
  if (!session) return { ok: false, motif: "absent" };
  const margeMs = 15_000;
  if (session.accessExp * 1000 > Date.now() + margeMs) return { ok: true, access: session.access };
  const issu = await rafraichir(session);
  if (issu.ok) return { ok: true, access: issu.access };
  return { ok: false, motif: issu.effacer ? "expire" : "indisponible" };
}

/** Jeton d'accès encore accepté par Django, en rafraîchissant le cookie si besoin. */
export async function jetonAcces(): Promise<string | null> {
  const issu = await jetonAccesOuMotif();
  return issu.ok ? issu.access : null;
}

/** Renouvelle même si l'accès en cookie paraît encore valable (refus 401 de l'API). */
export async function rafraichirJeton(): Promise<string | null> {
  const session = await lireSessionScellee();
  if (!session) return null;
  const issu = await rafraichir(session);
  return issu.ok ? issu.access : null;
}

/**
 * Jeton d'accès encore valide, sans rafraîchir. Pour un rendu de page :
 * un composant serveur ne peut pas réécrire le cookie. Null si absent ou expiré.
 */
export async function jetonAccesSansRafraichir(): Promise<string | null> {
  const session = await lireSessionScellee();
  if (!session) return null;
  return session.accessExp * 1000 > Date.now() + 15_000 ? session.access : null;
}

export async function revoquerRefresh(): Promise<void> {
  const session = await lireSessionScellee();
  if (!session) return;
  await fetch(`${origineApi()}/api/auth/jeton/revoquer/`, {
    method: "POST",
    headers: entetesInternes({ "Content-Type": "application/json" }),
    body: JSON.stringify({ refresh: session.refresh }),
    cache: "no-store",
  }).catch(() => undefined);
}
