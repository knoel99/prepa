/**
 * Serveur MCP public du catalogue : lecture seule, sans état, sans IA, sans SDK lourd.
 *
 * Implémente directement le protocole JSON-RPC 2.0 MCP (initialize, ping, tools/list,
 * tools/call) et la validation stricte des schémas (additionalProperties: false) sans
 * charger `@modelcontextprotocol/sdk` ni `zod` en mémoire.
 */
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

const INSTRUCTIONS =
  `Catalogue public de ${MARQUE} : sujets de concours, rapports de jury et corrigés rédigés par IA (à relire). ` +
  "Commencez par rechercher_epreuves, puis lire_epreuve, puis lire_corrige (avec « question » pour un extrait). " +
  "Lecture seule.";

export type ResultatOutil = { content: { type: "text"; text: string }[]; isError?: boolean };

function texte(valeur: string): ResultatOutil {
  return { content: [{ type: "text", text: valeur }] };
}

function json(valeur: unknown): ResultatOutil {
  return texte(JSON.stringify(valeur, null, 2));
}

function erreur(message: string): ResultatOutil {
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

function liensDocument(ep: EpreuveDetail, role: "sujet" | "rapport") {
  if (role === "sujet" && ep.sujet_provenance) {
    return { lien_officiel: null, lien_source: ep.sujet_url, provenance: ep.sujet_provenance };
  }
  return { lien_officiel: role === "sujet" ? ep.sujet_url : ep.rapport_url };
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
): Promise<{ ep: EpreuveDetail; mode: ModeCorrige | null; markdown: string } | ResultatOutil> {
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

function estResultat(v: unknown): v is ResultatOutil {
  return typeof v === "object" && v !== null && "content" in v;
}

function documentBorne(entete: string, markdown: string, question: string | undefined): ResultatOutil {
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
      return erreur(`Question « ${question} » introuvable. Sections disponibles :\n${liste() || "(aucun titre)"}`);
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
): Promise<ResultatOutil> {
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

async function proteger(travail: () => Promise<ResultatOutil>): Promise<ResultatOutil> {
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

type PropSchema = {
  type: "string" | "integer" | "boolean";
  description: string;
  minLength?: number;
  maxLength?: number;
  minimum?: number;
  maximum?: number;
  enum?: readonly string[];
  requis?: boolean;
  valider?: (v: unknown) => string | null;
};

type DefinitionOutil = {
  name: string;
  title: string;
  description: string;
  champs: Record<string, PropSchema>;
  executer: (source: SourceCatalogue, args: Record<string, unknown>) => Promise<ResultatOutil>;
};

const CHAMP_SLUG: PropSchema = {
  type: "string",
  minLength: 1,
  maxLength: SLUG_MAX,
  requis: true,
  description: "Slug de l'épreuve (champ « id » des résultats de recherche).",
  valider: (v) => (typeof v === "string" && slugValide(v) ? null : "Slug invalide."),
};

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

async function chercher(source: SourceCatalogue, a: Recherche): Promise<FicheInstantane[]> {
  const fiches = await source.fiches();
  if (!fiches) throw new Error("catalogue indisponible");
  return trier(filtrer(fiches, etatRecherche(a)));
}

const DEFINITIONS: readonly DefinitionOutil[] = [
  {
    name: "rechercher_epreuves",
    title: "Rechercher des épreuves",
    description:
      "Cherche des épreuves de concours par texte libre, banque (ex. X-ENS, Mines-Ponts), filière (ex. MP) et année. " +
      `Renvoie au plus ${LIMITE_MAX} épreuves par appel, avec leur identifiant (slug).`,
    champs: {
      texte: { type: "string", maxLength: 200, description: "Mots-clés : matière, banque, année…" },
      banque: { type: "string", maxLength: 60, description: "Banque d'épreuves, ex. X-ENS, Mines-Ponts, CCINP." },
      filiere: { type: "string", maxLength: 40, description: "Filière, ex. MP, PC, PSI." },
      annee: { type: "integer", minimum: 1990, maximum: 2100, description: "Année de la session." },
      avec_corrige: { type: "boolean", description: "Ne garder que les épreuves qui ont un corrigé publié." },
      limite: { type: "integer", minimum: 1, maximum: LIMITE_MAX, description: `Résultats par appel (défaut ${LIMITE_DEFAUT}).` },
      page: { type: "integer", minimum: 1, maximum: 1000, description: "Page de résultats, à partir de 1." },
    },
    executer: (source, a) =>
      proteger(async () => {
        const resultats = await chercher(source, a as Recherche);
        const page = paginer(resultats, (a.page as number | undefined) ?? 1, (a.limite as number | undefined) ?? LIMITE_DEFAUT);
        return json({
          total: page.total,
          page: page.page,
          pages: page.pages,
          page_suivante: page.page < page.pages,
          epreuves: page.elements.map(resume),
        });
      }),
  },
  {
    name: "lire_epreuve",
    title: "Lire la fiche d'une épreuve",
    description:
      "Fiche d'une épreuve et liste des documents disponibles (sujet, rapport du jury, corrigés brut et guidé, exports PDF).",
    champs: { slug: CHAMP_SLUG },
    executer: (source, a) => proteger(async () => json(fiche(await source.detail(a.slug as string)))),
  },
  {
    name: "lire_corrige",
    title: "Lire un corrigé",
    description:
      "Corrigé publié d'une épreuve, en Markdown. Mode « brut » (réponses complètes) ou « guide » (indications graduées, solution, méthode). " +
      "Donnez « question » (ex. « 2a », « 3 », ou « Exercice 2 Q3 » quand la numérotation repart à 1 à chaque exercice) " +
      "pour ne recevoir que cette question : sans elle, le texte est tronqué à " +
      `${MAX_CARACTERES} caractères. Corrigé rédigé par IA : à vérifier.`,
    champs: {
      slug: CHAMP_SLUG,
      mode: { type: "string", enum: ["brut", "guide"], description: "Défaut : brut." },
      question: {
        type: "string",
        minLength: 1,
        maxLength: 80,
        description:
          "Numéro de question (ex. « 2a »), qualifié par l'exercice si la numérotation repart à 1 (« Exercice 2 Q3 », « Exercice 2 > Question 3 »), ou section d'un corrigé de dissertation (« Problématique », « Partie I »).",
      },
    },
    executer: (source, a) =>
      proteger(async () => {
        const slug = a.slug as string;
        const c = await corrigeDe(source, slug, a.mode as ModeCorrige | undefined);
        if (estResultat(c)) return c;
        const titre = titreEpreuve(c.ep);
        return documentBorne(
          `# Corrigé ${LIBELLE_MODE[c.mode!]} — ${titre}\n\nSource : ${urlFiche(slug)} (corrigé rédigé par IA, à relire)`,
          c.markdown,
          a.question as string | undefined,
        );
      }),
  },
  {
    name: "lire_sujet",
    title: "Lire le sujet",
    description: "Lien officiel du sujet (banque d'origine) et, quand le site le sert, son texte en Markdown.",
    champs: { slug: CHAMP_SLUG },
    executer: (source, a) => proteger(() => lireDocument(source, a.slug as string, "sujet")),
  },
  {
    name: "lire_rapport_jury",
    title: "Lire le rapport du jury",
    description: "Lien officiel du rapport du jury et, quand le site le sert, son texte en Markdown.",
    champs: { slug: CHAMP_SLUG },
    executer: (source, a) => proteger(() => lireDocument(source, a.slug as string, "rapport")),
  },
  {
    name: "search",
    title: "Rechercher",
    description: "Recherche des épreuves du catalogue par texte libre. Renvoie une liste de résultats {id, title, url}.",
    champs: {
      query: { type: "string", minLength: 1, maxLength: 200, requis: true, description: "Texte de recherche." },
    },
    executer: (source, a) =>
      proteger(async () => {
        const resultats = await chercher(source, { texte: a.query as string });
        const results = resultats.slice(0, LIMITE_DEFAUT).map((ep) => {
          const r = resume(ep);
          return { id: r.id, title: r.titre, url: r.url };
        });
        return texte(JSON.stringify({ results }));
      }),
  },
  {
    name: "fetch",
    title: "Récupérer une épreuve",
    description:
      "Récupère une épreuve par son id (slug ou adresse de fiche) : fiche et corrigé publié (tronqué si long ; lire_corrige permet de choisir une question).",
    champs: {
      id: { type: "string", minLength: 1, maxLength: 300, requis: true, description: "Identifiant renvoyé par search." },
    },
    executer: (source, a) =>
      proteger(async () => {
        const slug = slugDepuisId(a.id as string);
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
  },
];

const OUTILS_PAR_NOM = new Map(DEFINITIONS.map((d) => [d.name, d]));

function jsonSchemaDe(champs: Record<string, PropSchema>) {
  const properties: Record<string, Record<string, unknown>> = {};
  const required: string[] = [];
  for (const [nom, spec] of Object.entries(champs)) {
    const prop: Record<string, unknown> = { type: spec.type, description: spec.description };
    if (spec.minLength !== undefined) prop.minLength = spec.minLength;
    if (spec.maxLength !== undefined) prop.maxLength = spec.maxLength;
    if (spec.minimum !== undefined) prop.minimum = spec.minimum;
    if (spec.maximum !== undefined) prop.maximum = spec.maximum;
    if (spec.enum !== undefined) prop.enum = [...spec.enum];
    properties[nom] = prop;
    if (spec.requis) required.push(nom);
  }
  return {
    type: "object",
    properties,
    ...(required.length ? { required } : {}),
    additionalProperties: false,
  };
}

const LISTE_OUTILS = DEFINITIONS.map((d) => ({
  name: d.name,
  title: d.title,
  description: d.description,
  inputSchema: jsonSchemaDe(d.champs),
  annotations: { title: d.title, ...LECTURE_SEULE },
}));

function validerArguments(champs: Record<string, PropSchema>, brut: unknown): { ok: true; args: Record<string, unknown> } | { ok: false; message: string } {
  if (brut === undefined || brut === null) {
    brut = {};
  }
  if (typeof brut !== "object" || Array.isArray(brut)) {
    return { ok: false, message: "Les arguments doivent être un objet JSON." };
  }
  const entree = brut as Record<string, unknown>;
  for (const cle of Object.keys(entree)) {
    if (!(cle in champs)) {
      return { ok: false, message: `Paramètre inconnu : "${cle}".` };
    }
  }
  const propres: Record<string, unknown> = {};
  for (const [nom, spec] of Object.entries(champs)) {
    const val = entree[nom];
    if (val === undefined) {
      if (spec.requis) return { ok: false, message: `Paramètre requis manquant : "${nom}".` };
      continue;
    }
    if (spec.type === "string") {
      if (typeof val !== "string") return { ok: false, message: `Paramètre "${nom}" : chaîne attendue.` };
      if (spec.minLength !== undefined && val.length < spec.minLength) {
        return { ok: false, message: `Paramètre "${nom}" trop court (min ${spec.minLength}).` };
      }
      if (spec.maxLength !== undefined && val.length > spec.maxLength) {
        return { ok: false, message: `Paramètre "${nom}" trop long (max ${spec.maxLength}).` };
      }
      if (spec.enum && !spec.enum.includes(val)) {
        return { ok: false, message: `Paramètre "${nom}" invalide (attendu : ${spec.enum.join(", ")}).` };
      }
    } else if (spec.type === "integer") {
      if (typeof val !== "number" || !Number.isInteger(val)) {
        return { ok: false, message: `Paramètre "${nom}" : entier attendu.` };
      }
      if (spec.minimum !== undefined && val < spec.minimum) {
        return { ok: false, message: `Paramètre "${nom}" trop petit (min ${spec.minimum}).` };
      }
      if (spec.maximum !== undefined && val > spec.maximum) {
        return { ok: false, message: `Paramètre "${nom}" trop grand (max ${spec.maximum}).` };
      }
    } else if (spec.type === "boolean") {
      if (typeof val !== "boolean") return { ok: false, message: `Paramètre "${nom}" : booléen attendu.` };
    }
    if (spec.valider) {
      const msg = spec.valider(val);
      if (msg) return { ok: false, message: `Paramètre "${nom}" : ${msg}` };
    }
    propres[nom] = val;
  }
  return { ok: true, args: propres };
}

export type ReponseRpc =
  | { jsonrpc: "2.0"; id: string | number | null; result: unknown }
  | { jsonrpc: "2.0"; id: string | number | null; error: { code: number; message: string } };

/** Traite un message JSON-RPC 2.0 unique. Renvoie `null` pour une notification. */
export async function traiterMessageRpc(
  message: unknown,
  source: SourceCatalogue,
): Promise<ReponseRpc | null> {
  if (!message || typeof message !== "object" || Array.isArray(message)) {
    return { jsonrpc: "2.0", id: null, error: { code: -32600, message: "Requête JSON-RPC invalide." } };
  }
  const m = message as { jsonrpc?: unknown; id?: unknown; method?: unknown; params?: unknown };
  const id = typeof m.id === "string" || typeof m.id === "number" || m.id === null ? m.id : undefined;
  if (m.jsonrpc !== "2.0" || typeof m.method !== "string") {
    return { jsonrpc: "2.0", id: id ?? null, error: { code: -32600, message: "Requête JSON-RPC invalide." } };
  }
  // Notification (pas d'id) : aucune réponse JSON-RPC attendue.
  if (id === undefined) {
    return null;
  }

  switch (m.method) {
    case "initialize": {
      const params = (m.params && typeof m.params === "object" ? m.params : {}) as { protocolVersion?: unknown };
      const protocolVersion = typeof params.protocolVersion === "string" ? params.protocolVersion : "2025-06-18";
      return {
        jsonrpc: "2.0",
        id,
        result: {
          protocolVersion,
          capabilities: { tools: {} },
          serverInfo: { name: NOM_SERVEUR, version: VERSION_SERVEUR, title: MARQUE },
          instructions: INSTRUCTIONS,
        },
      };
    }
    case "ping":
      return { jsonrpc: "2.0", id, result: {} };
    case "tools/list":
      return { jsonrpc: "2.0", id, result: { tools: LISTE_OUTILS } };
    case "tools/call": {
      const params = (m.params && typeof m.params === "object" ? m.params : {}) as {
        name?: unknown;
        arguments?: unknown;
      };
      if (typeof params.name !== "string") {
        return { jsonrpc: "2.0", id, error: { code: -32602, message: "Nom d'outil manquant." } };
      }
      const def = OUTILS_PAR_NOM.get(params.name);
      if (!def) {
        return { jsonrpc: "2.0", id, error: { code: -32602, message: `Outil inconnu : "${params.name}".` } };
      }
      const validation = validerArguments(def.champs, params.arguments);
      if (!validation.ok) {
        return { jsonrpc: "2.0", id, error: { code: -32602, message: validation.message } };
      }
      const res = await def.executer(source, validation.args);
      return { jsonrpc: "2.0", id, result: res };
    }
    default:
      return { jsonrpc: "2.0", id, error: { code: -32601, message: `Méthode inconnue : ${m.method}` } };
  }
}

export function creerServeur(source: SourceCatalogue) {
  return {
    traiter: (message: unknown) => traiterMessageRpc(message, source),
  };
}
