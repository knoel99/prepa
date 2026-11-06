// Lecture des fixtures de démonstration versionnées (apps/api/catalog/fixtures/demo).
// Serveur uniquement (node:fs) : l'aperçu de /entrainement et le spécimen de l'accueil.

import { readFileSync } from "node:fs";
import { join } from "node:path";

/** Un nom de fichier Markdown nu : ni dossier, ni remontée. */
const NOM_FIXTURE = /^[a-z0-9_.-]+\.md$/i;

/**
 * Contenu d'une fixture de démonstration. Lève si le nom est refusé ou le fichier introuvable.
 * `npm test` et `next start` partent de apps/web ; un lancement depuis la racine reste couvert.
 */
export function lireFixtureDemo(nom: string): string {
  if (!NOM_FIXTURE.test(nom) || nom.includes("..")) throw new Error(`Fixture refusée : ${nom}`);
  // Chemins littéraux : une boucle ou une variable de dossier fait tracer
  // tout le projet par Turbopack (« Dynamic filesystem access »).
  try {
    return readFileSync(join(process.cwd(), "../api/catalog/fixtures/demo", nom), "utf8");
  } catch {
    return readFileSync(join(process.cwd(), "apps/api/catalog/fixtures/demo", nom), "utf8");
  }
}
