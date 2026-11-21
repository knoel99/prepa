/**
 * Replis du corrigé guidé, côté navigateur. Module sans dépendance : le client
 * l'importe sans tirer unified ni KaTeX, qui ne partent qu'avec l'import différé
 * de `htmlCopie` (CopieViewer).
 */

/** Classe posée sur tout ce qui se replie : le bouton « Tout déplier » la vise. */
export const CLASSE_REPLIABLE = "repliable";

/** Ouvre les `<details>` qui contiennent `cible` (solution repliée visée par une ancre). */
export function deplierVers(cible: Element): void {
  for (let p = cible.closest("details"); p; p = p.parentElement?.closest("details") ?? null) p.open = true;
}
