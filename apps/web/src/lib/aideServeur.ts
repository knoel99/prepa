import { DELAI_DRAPEAU_MS, entetesInternes, origineApi } from "./origine";

/** La clé reste sur l'API. Ici, seulement le drapeau public. */
export async function aideActive(): Promise<boolean> {
  const entetes = entetesInternes();
  let reponse: Response;
  try {
    reponse = await fetch(`${origineApi()}/api/catalog/ia/disponibilite/`, {
      headers: entetes,
      cache: "no-store",
      signal: AbortSignal.timeout(DELAI_DRAPEAU_MS),
    });
  } catch {
    return false;
  }
  if (!reponse.ok) return false;
  const brut = (await reponse.json().catch(() => null)) as { active?: unknown } | null;
  return brut?.active === true;
}
