import { DEPOT_CORRIGES_URL } from "@/lib/marque";

export const campagne = `${DEPOT_CORRIGES_URL}/tree/master/campagnes/x-ens`;
const source = "https://raw.githubusercontent.com/knoel99/corriges-concours/master/campagnes/x-ens/bilans/dernier.json";
export const colonnes = [
  ["recenses", "Recensés"], ["paires", "Deux éditions sur GitHub"],
  ["complets", "Complets signés"], ["production", "Complets vérifiés sur le site"],
  ["partiels", "Partiels signés"], ["partiels_production", "Partiels vérifiés sur le site"],
  ["a_confirmer", "Couverture à confirmer"],
  ["a_confirmer_production", "À confirmer, lecteurs vérifiés"],
  ["schemas", "Schémas des complets"],
] as const;
type Colonne = typeof colonnes[number][0];
export type Ligne = { nom: string; partiels_production?: number; a_confirmer?: number; a_confirmer_production?: number } & Record<Exclude<Colonne, "partiels_production" | "a_confirmer" | "a_confirmer_production">, number>;
type Bilan = { sha256_classeur?: string; blob_tableau?: string; date: string; fichier: string; perimetres: Ligne[]; matieres: Ligne[]; banques: Ligne[]; toutes_modalites?: { matieres: Ligne[]; banques: Ligne[] } };

function lignesValides(lignes: unknown): lignes is Ligne[] {
  return Array.isArray(lignes) && lignes.length > 0 && lignes.every((l) =>
    l && typeof l.nom === "string" && colonnes.every(([cle]) =>
      (["partiels_production", "a_confirmer", "a_confirmer_production"].includes(cle) && l[cle] === undefined) || (Number.isSafeInteger(l[cle]) && l[cle] >= 0),
    ),
  );
}

export async function lireBilan(): Promise<Bilan | null> {
  try {
    const reponse = await fetch(source, { next: { revalidate: 300 }, signal: AbortSignal.timeout(5000) });
    if (!reponse.ok) return null;
    const d = await reponse.json();
    if (!d || typeof d.date !== "string" || !Number.isFinite(Date.parse(d.date)) ||
        typeof d.fichier !== "string" || !/^\d{4}-\d{2}-\d{2}\.tsv$/.test(d.fichier) ||
        ![d.perimetres, d.matieres, d.banques].every(lignesValides)) return null;
    if (d.toutes_modalites && ![d.toutes_modalites.matieres, d.toutes_modalites.banques].every(lignesValides)) return null;
    return d;
  } catch {
    return null;
  }
}
