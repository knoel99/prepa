/**
 * `/llms.txt` (format llmstxt.org) : présentation du site pour les agents IA,
 * produite à partir de l'instantané du catalogue — banques, filières et effectifs
 * à jour, adresses Markdown des fiches et serveur MCP.
 */
import { libelleBanque } from "./banques.ts";
import { cheminsCatalogue, etatReferencable, hrefFiltres, toutSupprimer } from "./filtres.ts";
import { MARQUE, SITE_URL } from "./marque.ts";
import type { FicheInstantane } from "./recherche.ts";

const absolue = (chemin: string) => new URL(chemin, SITE_URL).href;

export function texteLlms(fiches: readonly FicheInstantane[] | null): string {
  const lignes = [
    `# ${MARQUE}`,
    "",
    "> Catalogue public et gratuit de sujets de concours français, de rapports de jury et de corrigés rédigés par IA, réunis par épreuve. Lecture libre, sans compte ni publicité.",
    "",
    "Chaque épreuve a une fiche `/epreuves/{slug}` (corrigé par défaut ; `?doc=sujet`, `?doc=rapport`, `?doc=corrige&mode=guide`). " +
      "Sa version Markdown complète (identité, liens officiels, sujet, corrigé, rapport du jury) est à `/epreuves/{slug}.md` ; " +
      "`?mode=guide` donne le corrigé guidé. Les corrigés sont rédigés par IA à partir du sujet, du rapport du jury et du programme officiel : à relire. " +
      "Les sujets et rapports restent ceux des banques d'origine, dont la fiche donne le lien.",
    "",
    `Serveur MCP public, lecture seule, sans compte : ${absolue("/mcp")} (HTTP « streamable »). ` +
      "Outils : rechercher_epreuves, lire_epreuve, lire_corrige (option « question »), lire_sujet, lire_rapport_jury, search, fetch.",
    "",
    "## Catalogue",
    "",
    `- [Accueil](${absolue("/")}): présentation et épreuves récentes`,
    `- [Annales corrigées](${absolue("/epreuves")}): toutes les épreuves, filtrables par concours, filière, matière et session`,
    `- [Méthode](${absolue("/methode")}): comment les corrigés sont rédigés, corrigé brut et corrigé guidé`,
    `- [Contribuer](${absolue("/contribuer")}): signaler une erreur, proposer une correction ou un corrigé sur GitHub ; mode d'emploi du serveur MCP`,
  ];

  if (fiches?.length) {
    const parBanque = new Map<string, Map<string, number>>();
    for (const f of fiches) {
      const banque = libelleBanque(f.concours);
      const filieres = parBanque.get(banque) ?? new Map<string, number>();
      filieres.set(f.filiere_libelle, (filieres.get(f.filiere_libelle) ?? 0) + 1);
      parBanque.set(banque, filieres);
    }
    lignes.push("", "## Concours", "");
    const tri = new Intl.Collator("fr", { sensitivity: "base", numeric: true }).compare;
    for (const banque of [...parBanque.keys()].sort(tri)) {
      const filieres = parBanque.get(banque)!;
      const total = [...filieres.values()].reduce((a, b) => a + b, 0);
      const base = etatReferencable({ ...toutSupprimer(), concours: [banque] });
      const detail = [...filieres.keys()]
        .sort(tri)
        .map((filiere) => `[${filiere}](${absolue(hrefFiltres({ ...base, filiere: [filiere] }))})`)
        .join(", ");
      lignes.push(`- [${banque}](${absolue(hrefFiltres(base))}): ${total} ${total === 1 ? "épreuve" : "épreuves"} — ${detail}`);
    }
    lignes.push("", `${fiches.length} épreuves au total ; ${cheminsCatalogue(fiches).length} pages de catalogue dans ${absolue("/sitemap.xml")}.`);
  }

  lignes.push(
    "",
    "## Optional",
    "",
    `- [Plan du site](${absolue("/sitemap.xml")}): toutes les fiches et pages de catalogue`,
    `- [Soutenir](${absolue("/soutenir")}): le site est gratuit, financé par des dons`,
    `- [Mentions légales](${absolue("/mentions-legales")}): éditeur, hébergeurs, contact`,
    `- [Confidentialité](${absolue("/confidentialite")}): ni compte, ni cookie, ni mesure d'audience`,
  );
  return `${lignes.join("\n")}\n`;
}
