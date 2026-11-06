// Lecture des fixtures de démonstration versionnées (apps/api/catalog/fixtures/demo).
// Serveur uniquement (node:fs) : l'aperçu de /entrainement et le spécimen de l'accueil.

import { readFileSync } from "node:fs";
import { join } from "node:path";

/** `npm test` et `next start` partent de apps/web ; un lancement depuis la racine reste couvert. */
const DOSSIERS = ["../api/catalog/fixtures/demo", "apps/api/catalog/fixtures/demo"] as const;

/** Un nom de fichier Markdown nu : ni dossier, ni remontée. */
const NOM_FIXTURE = /^[a-z0-9_.-]+\.md$/i;

/** Contenu d'une fixture de démonstration. Lève si le nom est refusé ou le fichier introuvable. */
export function lireFixtureDemo(nom: string): string {
  if (!NOM_FIXTURE.test(nom) || nom.includes("..")) throw new Error(`Fixture refusée : ${nom}`);
  let erreur: unknown = null;
  for (const dossier of DOSSIERS) {
    try {
      return readFileSync(join(process.cwd(), dossier, nom), "utf8");
    } catch (e) {
      erreur = e;
    }
  }
  throw erreur;
}
