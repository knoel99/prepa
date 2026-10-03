/** En-tête partagé entre le serveur Next et Django. Le navigateur ne le voit pas. */
export const NOM_ENTETE_FRONT = "X-Bellecopie-Front";

/**
 * Lit la variable au moment de l'appel.
 * La clé est concaténée : Next n'inline pas la valeur au build, et elle
 * ne porte pas le préfixe public du navigateur.
 */
export function secretFront(): string {
  const nom = "BELLECOPIE_" + "FRONT_SECRET";
  const valeur = process.env[nom];
  return typeof valeur === "string" ? valeur.trim() : "";
}

/**
 * Pose l'en-tête sur un appel serveur vers Django, ou retire une valeur
 * fournie par le client. Dans le navigateur, ne pose rien.
 */
function dansLeNavigateur(): boolean {
  return typeof globalThis.window !== "undefined";
}

export function poserSecretFront(entetes: Headers): void {
  if (dansLeNavigateur()) {
    entetes.delete(NOM_ENTETE_FRONT);
    return;
  }
  const secret = secretFront();
  if (secret) entetes.set(NOM_ENTETE_FRONT, secret);
  else entetes.delete(NOM_ENTETE_FRONT);
}
