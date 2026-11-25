/**
 * Version Markdown d'une fiche (`/epreuves/<slug>.md`), pour les agents IA et
 * les outils qui lisent du texte brut : identité de l'épreuve, liens officiels,
 * puis le texte du sujet, du corrigé et du rapport du jury quand le site les sert.
 * Même contenu que la page HTML, sans mise en page ; rien n'est tronqué.
 */
import { libelleConcoursSession } from "./banques.ts";
import { aDesCorrigesPublies, corrigesPublies, hrefModeCorrige, modeCorrige, type ModeCorrige } from "./corriges.ts";
import { MARQUE, SITE_URL } from "./marque.ts";
import type { AdresseTexte } from "./onglets.ts";
import { titreEpreuve } from "./seo.ts";
import type { EpreuveDetail } from "./types.ts";

export type SourceMarkdown = {
  detail(slug: string): Promise<EpreuveDetail>;
  texte(slug: string, adresse: AdresseTexte): Promise<string | null>;
};

/** Adresse Markdown d'une fiche (le `.md` est relayé vers `/epreuves/<slug>/markdown` par le proxy). */
export function hrefMarkdown(slug: string): string {
  return `/epreuves/${slug}.md`;
}

const NOM_MODE: Record<ModeCorrige, string> = { brut: "Corrigé brut", guide: "Corrigé guidé" };

/** Le titre `#` d'un document descend d'un niveau : la fiche garde le seul `#`. */
function sousSection(markdown: string): string {
  return markdown.replace(/^(#{1,5}) /gm, "#$1 ");
}

export async function markdownFiche(
  source: SourceMarkdown,
  slug: string,
  modeDemande?: string,
): Promise<string> {
  const ep = await source.detail(slug);
  const titre = titreEpreuve(ep);
  const fiche = `${SITE_URL}/epreuves/${ep.slug}`;
  const publies = corrigesPublies(ep.copies);
  const mode = aDesCorrigesPublies(ep.copies) ? modeCorrige(modeDemande, publies) : null;
  const [sujet, corrige, rapport] = await Promise.all([
    ep.has_sujet_markdown ? source.texte(ep.slug, { sorte: "fichier", role: "sujet" }) : null,
    mode ? source.texte(ep.slug, { sorte: "mode", mode }) : null,
    ep.has_rapport_markdown ? source.texte(ep.slug, { sorte: "fichier", role: "rapport" }) : null,
  ]);

  const lignes = [
    `# ${titre}`,
    "",
    `> ${MARQUE} — fiche : ${fiche}`,
    ...(mode ? ["> Corrigé rédigé par IA à partir du sujet, du rapport du jury et du programme : à relire."] : []),
    "",
    `- Banque : ${libelleConcoursSession(ep.concours, ep.annee)}`,
    `- Filière : ${ep.filiere_libelle}`,
    `- Épreuve : ${ep.matiere_libelle}`,
    `- Session : ${ep.annee}`,
    ...(ep.sujet_url ? [`- ${ep.sujet_provenance ? "Sujet" : "Sujet officiel (PDF de la banque)"} : ${ep.sujet_url}`] : []),
    ...(ep.sujet_provenance ? [`- Source du sujet : ${ep.sujet_provenance}`] : []),
    ...(ep.rapport_url ? [`- Rapport du jury officiel : ${ep.rapport_url}`] : []),
    ...(ep.documents_complementaires ?? []).map((piece) => `- [${piece.libelle}](${piece.url})`),
    ...(["brut", "guide"] as const)
      .filter((m) => publies[m] && m !== mode)
      .map((m) => `- ${NOM_MODE[m]} : ${SITE_URL}${hrefMarkdown(ep.slug)}?mode=${m} (page : ${SITE_URL}${hrefModeCorrige(ep.slug, m)})`),
  ];
  const sections: [string, string | null][] = [
    ["Sujet", sujet],
    [mode ? NOM_MODE[mode] : "Corrigé", corrige],
    ["Rapport du jury", rapport],
  ];
  for (const [nom, texte] of sections) {
    if (texte?.trim()) lignes.push("", `## ${nom}`, "", sousSection(texte.trim()));
  }
  if (!sujet && !corrige && !rapport) {
    lignes.push("", "Le site ne sert pas encore le texte de cette épreuve : ouvrez les liens officiels ci-dessus.");
  }
  return `${lignes.join("\n")}\n`;
}
