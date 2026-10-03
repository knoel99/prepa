import { createHash } from "node:crypto";

import { EncryptJWT, jwtDecrypt } from "jose";
import { cookies } from "next/headers";

import { NOM_COOKIE } from "./cookie";
import { entetesInternes, origineApi } from "./origine";

const DUREE_SECONDES = 60 * 60 * 24;

export type SessionPublique = {
  id: number;
  role: string;
};

type SessionScellee = SessionPublique & {
  access: string;
  refresh: string;
  accessExp: number;
};

function secretSession(): string {
  const pose = process.env.AUTH_SESSION_SECRET?.trim();
  if (pose) return pose;
  if (process.env.NODE_ENV !== "production") {
    return "dev-session-insecure-ne-pas-utiliser-en-prod";
  }
  throw new Error("AUTH_SESSION_SECRET est obligatoire en production.");
}

function cle(): Uint8Array {
  return createHash("sha256").update(secretSession()).digest();
}

function optionsCookie() {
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
    if (
      typeof id !== "number" ||
      typeof role !== "string" ||
      typeof access !== "string" ||
      typeof refresh !== "string" ||
      typeof accessExp !== "number"
    ) {
      return null;
    }
    return { id, role, access, refresh, accessExp };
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

export async function poserSession(jetons: { access: string; refresh: string }): Promise<void> {
  const claims = claimsAcces(jetons.access);
  const scelle = await sceller({
    id: claims.user_id,
    role: claims.role ?? "etudiant",
    access: jetons.access,
    refresh: jetons.refresh,
    accessExp: claims.exp,
  });
  (await cookies()).set(NOM_COOKIE, scelle, optionsCookie());
}

export async function effacerCookie(): Promise<void> {
  (await cookies()).set(NOM_COOKIE, "", { ...optionsCookie(), maxAge: 0 });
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
  return { id: session.id, role: session.role };
}

async function rafraichir(session: SessionScellee): Promise<string | null> {
  const reponse = await fetch(`${origineApi()}/api/auth/jeton/rafraichir/`, {
    method: "POST",
    headers: entetesInternes({ "Content-Type": "application/json" }),
    body: JSON.stringify({ refresh: session.refresh }),
    cache: "no-store",
  });
  if (!reponse.ok) {
    await effacerCookie();
    return null;
  }
  const corps = (await reponse.json()) as { access?: string; refresh?: string };
  if (!corps.access) {
    await effacerCookie();
    return null;
  }
  await poserSession({ access: corps.access, refresh: corps.refresh ?? session.refresh });
  return corps.access;
}

/** Jeton d'accès encore accepté par Django, en rafraîchissant le cookie si besoin. */
export async function jetonAcces(): Promise<string | null> {
  const session = await lireSessionScellee();
  if (!session) return null;
  const margeMs = 15_000;
  if (session.accessExp * 1000 > Date.now() + margeMs) return session.access;
  return rafraichir(session);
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
