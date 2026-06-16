import { headersCsrf } from "./auth";

export type SseEvent =
  | { type: "debut"; solde: number }
  | { type: "delta"; texte: string }
  | { type: "fin" }
  | { type: "erreur"; detail: string }
  | { type: "rembourse"; jetons: number; solde: number };

/** Parse un flux SSE (lignes `data: {...}`) issu du tuteur Django. */
export async function* lireFluxTuteur(
  conversationId: number,
  contenu: string,
): AsyncGenerator<SseEvent> {
  const r = await fetch(`/api/tutor/conversations/${conversationId}/messages/`, {
    method: "POST",
    credentials: "include",
    headers: { "Content-Type": "application/json", ...headersCsrf() },
    body: JSON.stringify({ contenu }),
  });

  if (!r.ok) {
    let detail = "Erreur du tuteur.";
    try {
      const j = await r.json();
      detail = j.detail ?? detail;
      yield { type: "erreur", detail };
      if (j.solde !== undefined) {
        yield { type: "debut", solde: j.solde };
      }
    } catch {
      yield { type: "erreur", detail };
    }
    return;
  }

  const reader = r.body?.getReader();
  if (!reader) {
    yield { type: "erreur", detail: "Flux indisponible." };
    return;
  }

  const dec = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    buffer += dec.decode(value, { stream: true });
    const lignes = buffer.split("\n");
    buffer = lignes.pop() ?? "";
    for (const ligne of lignes) {
      if (!ligne.startsWith("data: ")) continue;
      try {
        yield JSON.parse(ligne.slice(6)) as SseEvent;
      } catch {
        /* ignorer lignes mal formées */
      }
    }
  }
}