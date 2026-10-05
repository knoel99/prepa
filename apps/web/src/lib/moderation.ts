import { origineApi } from "./origine";
import { poserSecretFront } from "./secretFront";
import { jetonAccesSansRafraichir } from "./session";

/**
 * Le jeton du compte ne porte pas `is_staff` (rôle `etudiant` pour tous).
 * On demande donc à Django la liste réservée au staff : 200 = modérateur.
 * Appelé au rendu de l'onglet Discussions, pour un compte connecté seulement.
 */
export async function estModerateur(): Promise<boolean> {
  const access = await jetonAccesSansRafraichir();
  if (!access) return false;
  const entetes = new Headers({ Accept: "application/json", Authorization: `Bearer ${access}` });
  poserSecretFront(entetes);
  try {
    const r = await fetch(`${origineApi()}/api/catalog/discussions/messages/signales/`, {
      headers: entetes,
      cache: "no-store",
    });
    return r.ok;
  } catch {
    return false;
  }
}
