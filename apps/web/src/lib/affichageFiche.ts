/** Options d'affichage d'un onglet Sujet, Rapport ou Corrigés.

Le corps est déjà lu côté serveur depuis le chemin stocké. Ici on ne fabrique
aucun chemin de fichier : pas de `.md` deviné, pas d'URL pré-signée.
*/

export const ANCRE_MARKDOWN = "corps-markdown";

export type LienPdf = { href: string; label: string };

export type LienAffichage = {
  kind: "markdown" | "pdf" | "latex";
  href: string;
  label: string;
  /** Le PDF quitte la page. Le Markdown reste une ancre vers le corps. */
  externe: boolean;
};

/** Corps exploitable, ou null si le serveur n'a rien lu. */
export function corpsAffichable(texte: string | null | undefined): string | null {
  if (typeof texte !== "string") return null;
  const propre = texte.trim();
  return propre ? texte : null;
}

/**
 * Markdown, PDF puis source LaTeX, dans cet ordre, seulement ceux qui existent.
 * Sans corps, l'option Markdown est absente. Le PDF déjà connu reste.
 */
export function liensAffichage(
  corps: string | null,
  pdf: LienPdf | null,
  latex: LienPdf | null = null,
): LienAffichage[] {
  const liens: LienAffichage[] = [];
  if (corpsAffichable(corps)) {
    liens.push({
      kind: "markdown",
      href: `#${ANCRE_MARKDOWN}`,
      label: "Markdown",
      externe: false,
    });
  }
  if (pdf) {
    liens.push({
      kind: "pdf",
      href: pdf.href,
      label: pdf.label,
      externe: true,
    });
  }
  if (latex) {
    liens.push({ kind: "latex", href: latex.href, label: latex.label, externe: true });
  }
  return liens;
}

/**
 * Hôte d'un lien externe (énoncé, rapport du jury), sans `www.` :
 * « vmaths.fr », « ens.psl.eu ». La plupart des énoncés anciens viennent
 * d'une archive publique, pas de la banque : on nomme le site réel.
 * URL illisible : « site externe ».
 */
export function hoteDocument(url: string): string {
  try {
    const hote = new URL(url).hostname.replace(/^www\./, "");
    return hote || "site externe";
  } catch {
    return "site externe";
  }
}
