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

function estHeaders(entetes: Headers | Record<string, string>): entetes is Headers {
  return (
    typeof (entetes as Headers).set === "function" &&
    typeof (entetes as Headers).delete === "function" &&
    typeof (entetes as Headers).get === "function"
  );
}

export function poserSecretFront(entetes: Headers | Record<string, string>): void {
  if (estHeaders(entetes)) {
    if (dansLeNavigateur()) {
      entetes.delete(NOM_ENTETE_FRONT);
      return;
    }
    const secret = secretFront();
    if (secret) entetes.set(NOM_ENTETE_FRONT, secret);
    else entetes.delete(NOM_ENTETE_FRONT);
    return;
  }
  const cible = NOM_ENTETE_FRONT.toLowerCase();
  for (const cle of Object.keys(entetes)) {
    if (cle.toLowerCase() === cible) delete entetes[cle];
  }
  if (dansLeNavigateur()) return;
  const secret = secretFront();
  if (secret) entetes[NOM_ENTETE_FRONT] = secret;
}
