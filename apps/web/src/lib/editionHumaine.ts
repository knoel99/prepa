/**
 * Mode humain : modifier le contenu des blocs choisis et le soumettre
 * (issue #86).
 *
 * Les ids sont ceux de #85, lus par `QuestionBlocs` (`detail.ids`).
 * Le texte de départ est le Markdown d'origine des lignes `data-ligne`,
 * pas le HTML rendu. La soumission enregistre ce texte ; elle ne réécrit
 * pas la copie source.
 *
 * Note pour #87
 * ------------
 * Le point d'accroche reste la barre `QuestionBlocs` : une action de
 * plus à côté de « Poser une question » et « Modifier », mêmes ids,
 * rien dans l'URL. Ne pas écrire `DiscussionThread.blocs` ni
 * `ancre_question`. Ne pas réécrire le Markdown source.
 */

import { normaliserBlocs } from "./questionBlocs.ts";

/** Miroir de `discussions.models.CONTENU_MAX`. */
export const CONTENU_MAX = 100_000;

export type LignesBloc = {
  id: string;
  /** Première ligne d'origine, 1-based (`data-ligne`). */
  ligne: number;
  /** Dernière ligne incluse. Absente : une seule ligne. */
  ligneFin?: number | null;
};

export type SaisieModification = {
  blocs: string;
  contenu: string;
  /** Texte proposé à l'ouverture. Vide : on ne compare pas. */
  origine?: string;
};

/**
 * Markdown des blocs `ids`, dans cet ordre. Un id absent est ignoré.
 * Les lignes vides internes d'un bloc (formule display) sont gardées.
 * Entre deux blocs, un saut de ligne : ce sont leurs contenus, pas le
 * trou qui les sépare dans la copie.
 */
export function contenuDesBlocs(
  markdown: string,
  reperes: readonly LignesBloc[],
  ids: readonly string[],
): string {
  const lignes = markdown.split("\n");
  const parId = new Map(reperes.map((repere) => [repere.id, repere]));
  const morceaux: string[] = [];
  for (const id of ids) {
    const repere = parId.get(id);
    if (!repere || !Number.isInteger(repere.ligne) || repere.ligne < 1) continue;
    const fin =
      repere.ligneFin != null && Number.isInteger(repere.ligneFin) && repere.ligneFin >= repere.ligne
        ? repere.ligneFin
        : repere.ligne;
    const tranche = lignes.slice(repere.ligne - 1, fin);
    if (tranche.length === 0) continue;
    morceaux.push(tranche.join("\n"));
  }
  return morceaux.join("\n");
}

/** Contrôle avant l'appel. L'API refait blocs et contenu ; pas l'origine. */
export function erreurModification(saisie: SaisieModification): string | null {
  const blocs = normaliserBlocs(saisie.blocs);
  if (!blocs.ok) return blocs.erreur;
  if (blocs.ids.length === 0) return "Sélectionnez au moins un bloc.";
  const contenu = saisie.contenu.trim();
  if (!contenu) return "Le contenu est vide.";
  if (contenu.length > CONTENU_MAX) {
    return `Contenu trop long (${CONTENU_MAX} caractères au plus).`;
  }
  const origine = (saisie.origine ?? "").trim();
  if (origine && contenu === origine) return "Le contenu n'a pas changé.";
  return null;
}
