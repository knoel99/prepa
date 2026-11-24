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
import { toutSupprimer, type EtatFiltres } from "../filtres.ts";
import { MARQUE, SITE_URL } from "../marque.ts";
import { SLUG_MAX, slugValide } from "../slug.ts";
import { ongletDisponible, type AdresseTexte } from "../onglets.ts";
import { filtrer, paginer, trier, type FicheInstantane } from "../recherche.ts";
import { titreEpreuve } from "../seo.ts";
import type { EpreuveDetail } from "../types.ts";
import { borner, extraireQuestion, MAX_CARACTERES, sommaire } from "./texte.ts";

export type SourceCatalogue = {
  /** Instantané du catalogue (`lib/instantane.ts`) ; `null` si l'API ne répond pas. */
  fiches(): Promise<FicheInstantane[] | null>;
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
  return slugValide(candidat) ? candidat : null;
}

type Resumable = Pick<FicheInstantane, "slug" | "concours" | "filiere_libelle" | "matiere_libelle" | "annee"> & {
  corrige_brut: boolean;
  corrige_guide: boolean;
};

function resume(ep: Resumable) {
  return {
    id: ep.slug,
    titre: titreEpreuve(ep),
    banque: libelleBanque(ep.concours),
    filiere: ep.filiere_libelle,
    matiere: ep.matiere_libelle,
    annee: ep.annee,
    corrige_brut: ep.corrige_brut,
    corrige_guide: ep.corrige_guide,
    url: urlFiche(ep.slug),
  };
}

function modesDisponibles(ep: EpreuveDetail): Record<ModeCorrige, boolean> {
  const publies = corrigesPublies(ep.copies);
  return { brut: Boolean(publies.brut), guide: Boolean(publies.guide) };
}

function fiche(ep: EpreuveDetail) {
  const dispo = ongletDisponible(ep);
  const modes = modesDisponibles(ep);
  const exports = (mode: ModeCorrige) => {
    const liens = exportsCorrige(ep.slug, mode, ep);
    return {
      pdf: liens.pdf ? `${SITE_URL}${liens.pdf.href}` : null,
      latex: liens.latex ? `${SITE_URL}${liens.latex.href}` : null,
    };
  };
  return {
    ...resume({ ...ep, corrige_brut: ep.has_corrige_brut, corrige_guide: ep.has_corrige_guide }),
    documents: {
      sujet: {
        disponible: dispo.sujet,
        ...liensDocument(ep, "sujet"),
        markdown_sur_le_site: ep.has_sujet_markdown,
      },
      rapport_jury: {
        disponible: dispo.rapport,
        ...liensDocument(ep, "rapport"),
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
  // Le sommaire s'ajoute au texte borné : il a sa propre borne.
  const liste = () =>
    borner(
      sommaire(markdown)
        .map((e) => {
          const qualifiee = e.question.includes(" > ") ? ` (question : « ${e.question} »)` : "";
          return `${"  ".repeat(Math.max(0, e.niveau - 2))}- ${e.titre}${qualifiee}`;
        })
        .join("\n"),
      4_000,
    ).texte;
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

function liensDocument(ep: EpreuveDetail, role: "sujet" | "rapport") {
  if (role === "sujet" && ep.sujet_provenance) {
    return { lien_officiel: null, lien_source: ep.sujet_url, provenance: ep.sujet_provenance };
  }
  return { lien_officiel: role === "sujet" ? ep.sujet_url : ep.rapport_url };
}

async function lireDocument(
  source: SourceCatalogue,
  slug: string,
  role: "sujet" | "rapport",
): Promise<Resultat> {
  const ep = await source.detail(slug);
  const liens = liensDocument(ep, role);
  const aMarkdown = role === "sujet" ? ep.has_sujet_markdown : ep.has_rapport_markdown;
  const nom = role === "sujet" ? "Sujet" : "Rapport du jury";
  const md = aMarkdown ? await source.texte(slug, { sorte: "fichier", role }) : null;
  if (!md) {
    return json({
      id: slug,
      document: nom,
      ...liens,
      fiche: urlFiche(slug),
      message: liens.provenance ?? (liens.lien_officiel
        ? "Le site ne sert pas le texte de ce document : ouvrez le lien officiel de la banque."
        : "Ce document n'est pas disponible pour cette épreuve."),
    });
  }
  const b = borner(md);
  const suite = b.tronque ? `\n\n[Tronqué à ${b.texte.length} caractères sur ${b.totalCaracteres}.]` : "";
  const reference = liens.provenance
    ? `${liens.provenance} : ${liens.lien_source}`
    : `Lien officiel : ${liens.lien_officiel ?? "indisponible"}`;
  return texte(`# ${nom} — ${titreEpreuve(ep)}\n\n${reference}\n\n${b.texte}${suite}`);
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

/**
 * Schéma d'arguments strict : une clé inconnue (« q » au lieu de « texte »)
 * est refusée avec son nom, au lieu d'être ignorée en silence. Le JSON Schema
 * publié porte `additionalProperties: false`.
 */
function strict<T extends z.ZodRawShape>(forme: T) {
  return z.object(forme).strict();
}

const slugSchema = z
  .string()
  .min(1)
  .max(SLUG_MAX)
  .refine(slugValide, "Slug invalide.")
  .describe("Slug de l'épreuve (champ « id » des résultats de recherche).");

type Recherche = {
  texte?: string;
  banque?: string;
  filiere?: string;
  annee?: number;
  avec_corrige?: boolean;
};

function etatRecherche(a: Recherche): EtatFiltres {
  return {
    ...toutSupprimer(),
    q: a.texte?.trim() ?? "",
    concours: a.banque?.trim() ? [a.banque.trim()] : [],
    filiere: a.filiere?.trim() ? [a.filiere.trim()] : [],
    annees: a.annee ? [String(a.annee)] : [],
    corrige: Boolean(a.avec_corrige),
  };
}

/** Résultats triés (plus récentes d'abord). Catalogue muet : lève, `proteger` répond sobrement. */
async function chercher(source: SourceCatalogue, a: Recherche): Promise<FicheInstantane[]> {
  const fiches = await source.fiches();
  if (!fiches) throw new Error("catalogue indisponible");
  return trier(filtrer(fiches, etatRecherche(a)));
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
      inputSchema: strict({
        texte: z.string().max(200).optional().describe("Mots-clés : matière, banque, année…"),
        banque: z.string().max(60).optional().describe("Banque d'épreuves, ex. X-ENS, Mines-Ponts, CCINP."),
        filiere: z.string().max(40).optional().describe("Filière, ex. MP, PC, PSI."),
        annee: z.number().int().min(1990).max(2100).optional().describe("Année de la session."),
        avec_corrige: z.boolean().optional().describe("Ne garder que les épreuves qui ont un corrigé publié."),
        limite: z.number().int().min(1).max(LIMITE_MAX).optional().describe(`Résultats par appel (défaut ${LIMITE_DEFAUT}).`),
        page: z.number().int().min(1).max(1000).optional().describe("Page de résultats, à partir de 1."),
      }),
      annotations: { title: "Rechercher des épreuves", ...LECTURE_SEULE },
    },
    (a) =>
      proteger(async () => {
        // La page se découpe à la taille demandée : aucune fiche n'est hors d'atteinte.
        const resultats = await chercher(source, a);
        const page = paginer(resultats, a.page ?? 1, a.limite ?? LIMITE_DEFAUT);
        return json({
          total: page.total,
          page: page.page,
          pages: page.pages,
          page_suivante: page.page < page.pages,
          epreuves: page.elements.map(resume),
        });
      }),
  );

  serveur.registerTool(
    "lire_epreuve",
    {
      title: "Lire la fiche d'une épreuve",
      description:
        "Fiche d'une épreuve et liste des documents disponibles (sujet, rapport du jury, corrigés brut et guidé, exports PDF).",
      inputSchema: strict({ slug: slugSchema }),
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
      inputSchema: strict({
        slug: slugSchema,
        mode: z.enum(["brut", "guide"]).optional().describe("Défaut : brut."),
        question: z.string().min(1).max(80).optional().describe("Numéro de question (ex. « 2a »), qualifié par l'exercice si la numérotation repart à 1 (« Exercice 2 Q3 », « Exercice 2 > Question 3 »), ou section d'un corrigé de dissertation (« Problématique », « Partie I »)."),
      }),
      annotations: { title: "Lire un corrigé", ...LECTURE_SEULE },
    },
    ({ slug, mode, question }) =>
      proteger(async () => {
        const c = await corrigeDe(source, slug, mode);
        if (estResultat(c)) return c;
        const titre = titreEpreuve(c.ep);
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
      inputSchema: strict({ slug: slugSchema }),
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
      inputSchema: strict({ slug: slugSchema }),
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
      inputSchema: strict({ query: z.string().min(1).max(200).describe("Texte de recherche.") }),
      annotations: { title: "Rechercher", ...LECTURE_SEULE },
    },
    ({ query }) =>
      proteger(async () => {
        const resultats = await chercher(source, { texte: query });
        const results = resultats.slice(0, LIMITE_DEFAUT).map((ep) => {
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
      inputSchema: strict({ id: z.string().min(1).max(300).describe("Identifiant renvoyé par search.") }),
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
