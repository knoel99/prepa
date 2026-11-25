/**
 * Une seule copie d'une lecture coûteuse pour tout le processus : servie telle
 * quelle pendant `dureeMs`, puis relue. Les requêtes qui arrivent pendant une
 * lecture attendent la même promesse au lieu d'en lancer chacune une. Si la
 * relecture échoue (ou rend `null`), la dernière valeur reste servie.
 *
 * Sert à l'instantané du catalogue (`instantane.ts`) : décodé à chaque requête,
 * il en faisait coexister des dizaines de copies sous l'afflux des robots et
 * pendant les redémarrages de l'API, et le tas Node de l'instance starter
 * débordait (« heap out of memory », 24 novembre 2026).
 *
 * Une valeur échue est servie tout de suite pendant sa relecture en arrière-plan :
 * seule la toute première lecture fait attendre. Sinon, pendant une bascule de l'API,
 * chaque page attendait la relecture de l'instantané (jusqu'à deux fois 10 s) alors
 * qu'une copie d'une minute suffisait (banc 0,5 CPU, 25 novembre 2026).
 */
export function memoPartage<T>(
  lire: () => Promise<T | null>,
  dureeMs: number,
  maintenant: () => number = Date.now,
): () => Promise<T | null> {
  let valeur: T | null = null;
  let lueA = -Infinity;
  let enCours: Promise<T | null> | null = null;
  return () => {
    if (valeur !== null && maintenant() - lueA < dureeMs) return Promise.resolve(valeur);
    if (!enCours) {
      enCours = lire()
        .then((lu) => {
          if (lu !== null) {
            valeur = lu;
            lueA = maintenant();
          }
          return valeur;
        })
        .catch(() => valeur)
        .finally(() => {
          enCours = null;
        });
    }
    return valeur !== null ? Promise.resolve(valeur) : enCours;
  };
}
