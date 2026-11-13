/**
 * Serveur MCP public du catalogue : lecture seule, sans état, sans IA.
 *
 * Les outils ne lisent que ce que le site publie déjà, par la `SourceCatalogue`
 * injectée (en production : les appels serveur de `lib/api.ts`, qui posent le
 * secret front ; il n'apparaît jamais dans une réponse). Ce que l'API ne sert
 * pas (Markdown des sujets et des rapports) est remplacé par le lien officiel.
 */
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod";

import { libelleBanque } from "../banques.ts";
import { aDesCorrigesPublies, corrigesPublies, exportsCorrige, modeCorrige } from "../corriges.ts";
import type { ModeCorrige } from "../corriges.ts";
import { libelleFiliere } from "../filieres.ts";
import { libelleMatiere } from "../libelleMatiere.ts";
import { MARQUE, SITE_URL } from "../marque.ts";
import { ongletDisponible, type AdresseTexte } from "../onglets.ts";
import { titreEpreuve } from "../seo.ts";
import type { EpreuveDetail, EpreuveList, Paginated } from "../types.ts";
import { borner, extraireQuestion, MAX_CARACTERES, sommaire } from "./texte.ts";

export type SourceCatalogue = {
  lister(params: URLSearchParams): Promise<Paginated<EpreuveList>>;
  detail(slug: string): Promise<EpreuveDetail>;
  texte(slug: string, adresse: AdresseTexte): Promise<string | null>;
};

export const NOM_SERVEUR = "sujets-corriges";
export const VERSION_SERVEUR = "1.0.0";

const LIMITE_DEFAUT = 20;
const LIMITE_MAX = 50;

type Resultat = { content: { type: "text"; text: string }[]; isError?: boolean };

function texte(valeur: string): Resultat {
  return { content: [{ type: "text", text: valeur }] };
}

function json(valeur: unknown): Resultat {
  return texte(JSON.stringify(valeur, null, 2));
}

function erreur(message: string): Resultat {
  return { content: [{ type: "text", text: message }], isError: true };
}

export function urlFiche(slug: string): string {
  return `${SITE_URL}/epreuves/${encodeURIComponent(slug)}`;
}

/** Slug d'un `id` : le slug lui-même, ou l'adresse d'une fiche du site. */
export function slugDepuisId(id: string): string | null {
  const brut = id.trim();
  if (!brut) return null;
  let candidat = brut;
  if (/^https?:\/\//i.test(brut)) {
    let url: URL;
    try {
      url = new URL(brut);
    } catch {
      return null;
    }
    if (url.origin !== SITE_URL) return null;
    const m = /^\/epreuves\/([^/]+)\/?$/.exec(url.pathname);
    if (!m) return null;
    try {
      candidat = decodeURIComponent(m[1]!);
    } catch {
      return null;
    }
  }
  return MOTIF_SLUG.test(candidat) ? candidat : null;
}

function resume(ep: EpreuveList) {
  return {
    id: ep.slug,
    titre: titreEpreuve({ ...ep, matiere: libelleMatiere(ep.matiere) }),
    banque: libelleBanque(ep.concours),
    filiere: libelleFiliere(ep.filiere),
    matiere: libelleMatiere(ep.matiere),
    annee: ep.annee,
    corrige_brut: Boolean(ep.has_corrige_brut),
    corrige_guide: Boolean(ep.has_corrige_guide),
    url: urlFiche(ep.slug),
  };
}

function modesDisponibles(ep: EpreuveDetail): Record<ModeCorrige, boolean> {
  const publies = corrigesPublies(ep.copies);
  return { brut: Boolean(publies.brut), guide: Boolean(publies.guide) };
}

function fiche(ep: EpreuveDetail) {
  const dispo = ongletDisponible(ep.sujet_url, ep.rapport_url, ep.copies, {
    sujetMarkdown: ep.has_sujet_markdown,
    rapportMarkdown: ep.has_rapport_markdown,
    sujetPdf: ep.has_sujet_pdf,
    rapportPdf: ep.has_rapport_pdf,
    copieMarkdown: ep.has_copie_markdown,
    copiePdf: ep.has_copie_pdf,
  }, ep.copies_commentees);
  const modes = modesDisponibles(ep);
  const exports = (mode: ModeCorrige) => {
    const liens = exportsCorrige(ep.slug, mode, {
      corrigeBrutPdf: ep.has_corrige_brut_pdf,
      corrigeBrutTex: ep.has_corrige_brut_tex,
      corrigeGuidePdf: ep.has_corrige_guide_pdf,
      corrigeGuideTex: ep.has_corrige_guide_tex,
    });
    return {
      pdf: liens.pdf ? `${SITE_URL}${liens.pdf.href}` : null,
      latex: liens.latex ? `${SITE_URL}${liens.latex.href}` : null,
    };
  };
  return {
    ...resume(ep),
    documents: {
      sujet: {
        disponible: dispo.sujet,
        lien_officiel: ep.sujet_url,
        markdown_sur_le_site: ep.has_sujet_markdown,
      },
      rapport_jury: {
        disponible: dispo.rapport,
        lien_officiel: ep.rapport_url,
        markdown_sur_le_site: ep.has_rapport_markdown,
      },
      corrige: {
        disponible: dispo.corrige,
        modes: (["brut", "guide"] as const).filter((m) => modes[m]),
        exports_brut: exports("brut"),
        exports_guide: exports("guide"),
      },
    },
    outils_suivants: {
      corrige: "lire_corrige (slug, mode, question facultative)",
      sujet: "lire_sujet",
      rapport: "lire_rapport_jury",
    },
  };
}

async function corrigeDe(
  source: SourceCatalogue,
  slug: string,
  demande: ModeCorrige | undefined,
): Promise<{ ep: EpreuveDetail; mode: ModeCorrige | null; markdown: string } | Resultat> {
  const ep = await source.detail(slug);
  if (!aDesCorrigesPublies(ep.copies)) {
    return erreur(`Aucun corrigé publié pour ${slug}. Voir ${urlFiche(slug)}.`);
  }
  const publies = corrigesPublies(ep.copies);
  const mode = modeCorrige(demande, publies);
  if (!mode) return erreur(`Aucun corrigé lisible pour ${slug}.`);
  if (demande && demande !== mode) {
    const dispo = (["brut", "guide"] as const).filter((m) => publies[m]).join(", ");
    return erreur(`Le corrigé « ${demande} » n'est pas publié pour ${slug}. Modes disponibles : ${dispo}.`);
  }
  const markdown = await source.texte(slug, { sorte: "mode", mode });
  if (!markdown) return erreur(`Le corrigé ${mode} de ${slug} est vide ou indisponible.`);
  return { ep, mode, markdown };
}

const LIBELLE_MODE: Record<ModeCorrige, string> = { brut: "brut", guide: "guidé" };

function estResultat(v: unknown): v is Resultat {
  return typeof v === "object" && v !== null && "content" in v;
}

/** Corps renvoyé pour un document : extrait ou entier, toujours borné. */
function documentBorne(
  entete: string,
  markdown: string,
  question: string | undefined,
): Resultat {
  const liste = () =>
    sommaire(markdown)
      .map((e) => {
        const qualifiee = e.question.includes(" > ") ? ` (question : « ${e.question} »)` : "";
        return `${"  ".repeat(Math.max(0, e.niveau - 2))}- ${e.titre}${qualifiee}`;
      })
      .join("\n");
  let corps = markdown;
  let note = "";
  if (question) {
    const extrait = extraireQuestion(markdown, question);
    if (!extrait.ok) {
      return erreur(
        `Question « ${question} » introuvable. Sections disponibles :\n${liste() || "(aucun titre)"}`,
      );
    }
    corps = extrait.texte;
    note = `Extrait : ${extrait.titres.join(" ; ")}.`;
  }
  const b = borner(corps, MAX_CARACTERES);
  if (b.tronque) {
    note +=
      ` Texte tronqué à ${b.texte.length} caractères sur ${b.totalCaracteres}. ` +
      `Redemandez avec le paramètre « question » pour une partie précise. Sections :\n${liste()}`;
  }
  return texte(`${entete}\n\n${note.trim() ? `> ${note.trim().replace(/\n/g, "\n> ")}\n\n` : ""}${b.texte}`);
}

async function lireDocument(
  source: SourceCatalogue,
  slug: string,
  role: "sujet" | "rapport",
): Promise<Resultat> {
  const ep = await source.detail(slug);
  const officiel = role === "sujet" ? ep.sujet_url : ep.rapport_url;
  const aMarkdown = role === "sujet" ? ep.has_sujet_markdown : ep.has_rapport_markdown;
  const nom = role === "sujet" ? "Sujet" : "Rapport du jury";
  const md = aMarkdown ? await source.texte(slug, { sorte: "fichier", role }) : null;
  if (!md) {
    return json({
      id: slug,
      document: nom,
      lien_officiel: officiel,
      fiche: urlFiche(slug),
      message: officiel
        ? "Le site ne sert pas le texte de ce document : ouvrez le lien officiel de la banque."
        : "Ce document n'est pas disponible pour cette épreuve.",
    });
  }
  const b = borner(md);
  const suite = b.tronque ? `\n\n[Tronqué à ${b.texte.length} caractères sur ${b.totalCaracteres}.]` : "";
  return texte(`# ${nom} — ${titreEpreuve({ ...ep, matiere: libelleMatiere(ep.matiere) })}\n\nLien officiel : ${officiel ?? "indisponible"}\n\n${b.texte}${suite}`);
}

/** Enveloppe commune : toute erreur amont devient un message sobre, sans détail interne. */
async function proteger(travail: () => Promise<Resultat>): Promise<Resultat> {
  try {
    return await travail();
  } catch (e) {
    const statut = typeof e === "object" && e !== null && "status" in e ? Number((e as { status: unknown }).status) : 0;
    if (statut === 404) return erreur("Épreuve introuvable. Cherchez-la avec rechercher_epreuves.");
    return erreur("Le catalogue est momentanément indisponible. Réessayez dans un instant.");
  }
}

const LECTURE_SEULE = {
  readOnlyHint: true,
  destructiveHint: false,
  idempotentHint: true,
  openWorldHint: false,
} as const;

/** Forme d'un slug de catalogue : jamais de « / » ni d'espace (il entre tel quel dans l'URL de l'API). */
export const MOTIF_SLUG = /^[A-Za-z0-9][A-Za-z0-9_.-]{0,200}$/;

const slugSchema = z
  .string()
  .min(1)
  .max(200)
  .regex(MOTIF_SLUG, "Slug invalide.")
  .describe("Slug de l'épreuve (champ « id » des résultats de recherche).");

function parametresRecherche(a: {
  texte?: string;
  banque?: string;
  filiere?: string;
  annee?: number;
  avec_corrige?: boolean;
  page?: number;
}): URLSearchParams {
  const p = new URLSearchParams();
  if (a.texte?.trim()) p.set("q", a.texte.trim());
  if (a.banque?.trim()) p.set("concours", a.banque.trim());
  if (a.filiere?.trim()) p.set("filiere", a.filiere.trim());
  if (a.annee) p.set("annee", String(a.annee));
  if (a.avec_corrige) p.set("corrige", "1");
  if (a.page && a.page > 1) p.set("page", String(a.page));
  return p;
}

export function creerServeur(source: SourceCatalogue): McpServer {
  const serveur = new McpServer(
    { name: NOM_SERVEUR, version: VERSION_SERVEUR, title: MARQUE },
    {
      instructions:
        `Catalogue public de ${MARQUE} : sujets de concours, rapports de jury et corrigés rédigés par IA (à relire). ` +
        "Commencez par rechercher_epreuves, puis lire_epreuve, puis lire_corrige (avec « question » pour un extrait). " +
        "Lecture seule.",
    },
  );

  serveur.registerTool(
    "rechercher_epreuves",
    {
      title: "Rechercher des épreuves",
      description:
        "Cherche des épreuves de concours par texte libre, banque (ex. X-ENS, Mines-Ponts), filière (ex. MP) et année. " +
        `Renvoie au plus ${LIMITE_MAX} épreuves par appel, avec leur identifiant (slug).`,
      inputSchema: {
        texte: z.string().max(200).optional().describe("Mots-clés : matière, banque, année…"),
        banque: z.string().max(60).optional().describe("Banque d'épreuves, ex. X-ENS, Mines-Ponts, CCINP."),
        filiere: z.string().max(40).optional().describe("Filière, ex. MP, PC, PSI."),
        annee: z.number().int().min(1990).max(2100).optional().describe("Année de la session."),
        avec_corrige: z.boolean().optional().describe("Ne garder que les épreuves qui ont un corrigé publié."),
        limite: z.number().int().min(1).max(LIMITE_MAX).optional().describe(`Résultats par appel (défaut ${LIMITE_DEFAUT}).`),
        page: z.number().int().min(1).max(1000).optional().describe("Page de résultats, à partir de 1."),
      },
      annotations: { title: "Rechercher des épreuves", ...LECTURE_SEULE },
    },
    (a) =>
      proteger(async () => {
        const reponse = await source.lister(parametresRecherche(a));
        const limite = a.limite ?? LIMITE_DEFAUT;
        return json({
          total: reponse.count,
          page: a.page ?? 1,
          page_suivante: Boolean(reponse.next),
          epreuves: reponse.results.slice(0, limite).map(resume),
        });
      }),
  );

  serveur.registerTool(
    "lire_epreuve",
    {
      title: "Lire la fiche d'une épreuve",
      description:
        "Fiche d'une épreuve et liste des documents disponibles (sujet, rapport du jury, corrigés brut et guidé, exports PDF).",
      inputSchema: { slug: slugSchema },
      annotations: { title: "Lire la fiche d'une épreuve", ...LECTURE_SEULE },
    },
    ({ slug }) => proteger(async () => json(fiche(await source.detail(slug)))),
  );

  serveur.registerTool(
    "lire_corrige",
    {
      title: "Lire un corrigé",
      description:
        "Corrigé publié d'une épreuve, en Markdown. Mode « brut » (réponses complètes) ou « guide » (indications graduées, solution, méthode). " +
        "Donnez « question » (ex. « 2a », « 3 », ou « Exercice 2 Q3 » quand la numérotation repart à 1 à chaque exercice) " +
        "pour ne recevoir que cette question : sans elle, le texte est tronqué à " +
        `${MAX_CARACTERES} caractères. Corrigé rédigé par IA : à vérifier.`,
      inputSchema: {
        slug: slugSchema,
        mode: z.enum(["brut", "guide"]).optional().describe("Défaut : brut."),
        question: z.string().min(1).max(80).optional().describe("Numéro de question (ex. « 2a »), qualifié par l'exercice si la numérotation repart à 1 (« Exercice 2 Q3 », « Exercice 2 > Question 3 »), ou section d'un corrigé de dissertation (« Problématique », « Partie I »)."),
      },
      annotations: { title: "Lire un corrigé", ...LECTURE_SEULE },
    },
    ({ slug, mode, question }) =>
      proteger(async () => {
        const c = await corrigeDe(source, slug, mode);
        if (estResultat(c)) return c;
        const titre = titreEpreuve({ ...c.ep, matiere: libelleMatiere(c.ep.matiere) });
        return documentBorne(
          `# Corrigé ${LIBELLE_MODE[c.mode!]} — ${titre}\n\nSource : ${urlFiche(slug)} (corrigé rédigé par IA, à relire)`,
          c.markdown,
          question,
        );
      }),
  );

  serveur.registerTool(
    "lire_sujet",
    {
      title: "Lire le sujet",
      description:
        "Lien officiel du sujet (banque d'origine) et, quand le site le sert, son texte en Markdown.",
      inputSchema: { slug: slugSchema },
      annotations: { title: "Lire le sujet", ...LECTURE_SEULE },
    },
    ({ slug }) => proteger(() => lireDocument(source, slug, "sujet")),
  );

  serveur.registerTool(
    "lire_rapport_jury",
    {
      title: "Lire le rapport du jury",
      description:
        "Lien officiel du rapport du jury et, quand le site le sert, son texte en Markdown.",
      inputSchema: { slug: slugSchema },
      annotations: { title: "Lire le rapport du jury", ...LECTURE_SEULE },
    },
    ({ slug }) => proteger(() => lireDocument(source, slug, "rapport")),
  );

  // Format attendu par les connecteurs ChatGPT : search(query) -> results, fetch(id) -> document.
  serveur.registerTool(
    "search",
    {
      title: "Rechercher",
      description:
        "Recherche des épreuves du catalogue par texte libre. Renvoie une liste de résultats {id, title, url}.",
      inputSchema: { query: z.string().min(1).max(200).describe("Texte de recherche.") },
      annotations: { title: "Rechercher", ...LECTURE_SEULE },
    },
    ({ query }) =>
      proteger(async () => {
        const reponse = await source.lister(parametresRecherche({ texte: query }));
        const results = reponse.results.slice(0, LIMITE_DEFAUT).map((ep) => {
          const r = resume(ep);
          return { id: r.id, title: r.titre, url: r.url };
        });
        return texte(JSON.stringify({ results }));
      }),
  );

  serveur.registerTool(
    "fetch",
    {
      title: "Récupérer une épreuve",
      description:
        "Récupère une épreuve par son id (slug ou adresse de fiche) : fiche et corrigé publié (tronqué si long ; lire_corrige permet de choisir une question).",
      inputSchema: { id: z.string().min(1).max(300).describe("Identifiant renvoyé par search.") },
      annotations: { title: "Récupérer une épreuve", ...LECTURE_SEULE },
    },
    ({ id }) =>
      proteger(async () => {
        const slug = slugDepuisId(id);
        if (!slug) return erreur("Identifiant invalide : donnez le slug d'une épreuve ou l'adresse de sa fiche.");
        const ep = await source.detail(slug);
        const base = fiche(ep);
        let contenu = JSON.stringify(base, null, 2);
        const publies = corrigesPublies(ep.copies);
        const mode = modeCorrige("brut", publies);
        if (mode) {
          const md = await source.texte(slug, { sorte: "mode", mode });
          if (md) {
            const b = borner(md, MAX_CARACTERES);
            contenu += `\n\n## Corrigé ${LIBELLE_MODE[mode]}\n\n${b.texte}${
              b.tronque ? `\n\n[Tronqué à ${b.texte.length} caractères sur ${b.totalCaracteres} : utilisez lire_corrige avec « question ».]` : ""
            }`;
          }
        }
        return texte(
          JSON.stringify({
            id: slug,
            title: base.titre,
            text: contenu,
            url: base.url,
            metadata: { banque: base.banque, filiere: base.filiere, annee: base.annee },
          }),
        );
      }),
  );

  return serveur;
}
