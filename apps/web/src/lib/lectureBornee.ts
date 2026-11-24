/**
 * Lit un corps HTTP sans dépasser `max` octets : `null` dès que la limite est franchie.
 * `Content-Length` ne suffit pas : un envoi en morceaux (`chunked`) n'en a pas, et
 * `text()` ou `arrayBuffer()` liraient tout en mémoire avant le contrôle.
 */
export async function lireBorne(corps: ReadableStream<Uint8Array> | null, max: number): Promise<Uint8Array<ArrayBuffer> | null> {
  if (!corps) return new Uint8Array();
  const lecteur = corps.getReader();
  const morceaux: Uint8Array[] = [];
  let total = 0;
  for (;;) {
    const { done, value } = await lecteur.read();
    if (done) break;
    total += value.byteLength;
    if (total > max) {
      await lecteur.cancel().catch(() => undefined);
      return null;
    }
    morceaux.push(value);
  }
  const sortie = new Uint8Array(total);
  let position = 0;
  for (const morceau of morceaux) {
    sortie.set(morceau, position);
    position += morceau.byteLength;
  }
  return sortie;
}
