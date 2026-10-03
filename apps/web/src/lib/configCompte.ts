import { entetesInternes, origineApi } from "./origine";

export type ConfigFournisseurs = {
  google: { clientId: string } | null;
  apple: { clientId: string } | null;
  github: boolean;
  openai: boolean;
};

const VIDE: ConfigFournisseurs = {
  google: null,
  apple: null,
  github: false,
  openai: false,
};

/** Boutons à montrer. Une API injoignable laisse le mot de passe seul. */
export async function lireFournisseurs(): Promise<ConfigFournisseurs> {
  try {
    const reponse = await fetch(`${origineApi()}/api/auth/fournisseurs/`, {
      headers: entetesInternes(),
      cache: "no-store",
    });
    if (!reponse.ok) return VIDE;
    const corps = (await reponse.json()) as {
      google?: { client_id?: unknown } | null;
      apple?: { client_id?: unknown } | null;
      github?: unknown;
      openai?: unknown;
    };
    const google =
      typeof corps.google?.client_id === "string" && corps.google.client_id
        ? { clientId: corps.google.client_id }
        : null;
    const apple =
      typeof corps.apple?.client_id === "string" && corps.apple.client_id
        ? { clientId: corps.apple.client_id }
        : null;
    return {
      google,
      apple,
      github: corps.github === true,
      openai: corps.openai === true,
    };
  } catch {
    return VIDE;
  }
}
