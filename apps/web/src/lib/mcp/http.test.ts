import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { MAX_CORPS, lignesJournal, methodeNonPermise, optionsMcp, traiterPost } from "./http.ts";
import { Limiteur } from "./limite.ts";
import { MAX_CARACTERES } from "./texte.ts";
import type { SourceCatalogue } from "./serveur.ts";
import type { FicheInstantane } from "../recherche.ts";
import type { EpreuveDetail, EpreuveList } from "../types.ts";

const BASE: EpreuveList = {
  slug: "x_mp_maths-a_2024",
  concours: "x",
  filiere: "mp",
  matiere: "maths-a",
  annee: 2024,
  has_sujet: true,
  has_rapport: true,
  has_sujet_markdown: false,
  has_rapport_markdown: false,
  has_sujet_pdf: false,
  has_rapport_pdf: false,
  has_copie_markdown: false,
  has_copie_pdf: false,
  copies_commentees: [],
  nb_copies: 2,
  has_corrige: true,
  has_corrige_brut_tex: false,
  has_corrige_guide_pdf: false,
  has_corrige_guide_tex: false,
  has_sujet_tex: false,
  has_corrige_brut: true,
  has_corrige_guide: true,
  has_corrige_brut_pdf: true,
  sujet_url: "https://banque.example/sujet.pdf",
  rapport_url: null,
};

const FICHE: FicheInstantane = {
  slug: BASE.slug,
  concours: "X",
  filiere: "MP",
  filiere_libelle: "MP",
  matiere: "maths-a",
  matiere_libelle: "Maths A",
  annee: 2024,
  sujet: true,
  rapport: false,
  corrige_brut: true,
  corrige_guide: true,
  copie_ia: true,
};

/** 60 fiches de physique : la page 2 de 50 doit donner les fiches 51 à 60. */
const AUTRES: FicheInstantane[] = Array.from({ length: 60 }, (_, i) => ({
  ...FICHE,
  slug: `ccinp_mp_physique-${i}_2020`,
  concours: "CCINP",
  matiere: `physique-${i}`,
  matiere_libelle: `Physique ${i}`,
  annee: 2020,
}));

const DETAIL: EpreuveDetail = {
  ...BASE,
  filiere_libelle: "MP",
  matiere_libelle: "Maths A",
  historique_corrige: null,
  cle_sujet_pdf: "annales/x/mp/maths-a/2024/sujet.pdf",
  cle_rapport_pdf: "annales/x/mp/maths-a/2024/rapport.pdf",
  copies: [
    { id: 1, type: "corrigé", nature: "corrige_brut", avec_rapport_jury: true, provider: "opus", model: "m", published: true, cout_usd: null, a_texte: true },
    { id: 2, type: "corrigé", nature: "corrige_guide", avec_rapport_jury: true, provider: "opus", model: "m", published: true, cout_usd: null, a_texte: true },
  ],
};

const GROS = "## Partie\n### Question 1\nreponse un\n" + "lorem ipsum\n".repeat(10_000) + "### Question 2\nreponse deux\n";

const source: SourceCatalogue = {
  async fiches() {
    return [FICHE, ...AUTRES];
  },
  async detail(slug) {
    if (slug === "bel_bl_sciences-sociales_2026") {
      return { ...DETAIL, slug, sujet_url: "https://enseignant.example/sujet.pdf", sujet_provenance: "Fac-similé publié par l’enseignant" };
    }
    if (slug !== BASE.slug) throw Object.assign(new Error("404"), { status: 404 });
    return DETAIL;
  },
  async texte(_slug, adresse) {
    return adresse.sorte === "mode" ? GROS : null;
  },
};

type Json = any; // eslint-disable-line @typescript-eslint/no-explicit-any

let n = 0;
function requete(corps: unknown, entetes: Record<string, string> = {}): Request {
  n += 1;
  return new Request("https://sujet-corriges.ai/mcp", {
    method: "POST",
    headers: { "content-type": "application/json", "x-forwarded-for": `9.9.9.${n}`, ...entetes },
    body: typeof corps === "string" ? corps : JSON.stringify(corps),
  });
}

async function rpc(method: string, params?: unknown) {
  const r = await traiterPost(requete({ jsonrpc: "2.0", id: 1, method, params }), source, new Limiteur());
  assert.equal(r.status, 200);
  assert.match(r.headers.get("content-type") ?? "", /application\/json/);
  assert.equal(r.headers.get("access-control-allow-origin"), "*");
  return (await r.json()) as { result?: Json; error?: Json };
}

async function outil(name: string, args: unknown) {
  const r = await rpc("tools/call", { name, arguments: args });
  return r.result as { content: { text: string }[]; isError?: boolean };
}

describe("serveur MCP sans état", () => {
  it("initialize puis tools/list exposent les sept outils en lecture seule", async () => {
    const init = await rpc("initialize", {
      protocolVersion: "2025-06-18",
      capabilities: {},
      clientInfo: { name: "test", version: "1" },
    });
    assert.equal(init.result.serverInfo.name, "sujets-corriges");
    assert.equal(init.result.sessionId, undefined);
    const liste = await rpc("tools/list");
    const noms = liste.result.tools.map((t: { name: string }) => t.name).sort();
    assert.deepEqual(noms, [
      "fetch", "lire_corrige", "lire_epreuve", "lire_rapport_jury", "lire_sujet", "rechercher_epreuves", "search",
    ]);
    assert.ok(liste.result.tools.every((t: { annotations: { readOnlyHint?: boolean } }) => t.annotations.readOnlyHint === true));
  });

  it("refuse un argument inconnu au lieu de l'ignorer, et le publie dans le schéma", async () => {
    const r = await rpc("tools/call", { name: "rechercher_epreuves", arguments: { q: "maths" } });
    const message = JSON.stringify(r.error ?? r.result);
    assert.match(message, /q/);
    assert.ok(r.error || r.result?.isError, "un argument inconnu doit échouer");
    const liste = await rpc("tools/list");
    for (const t of liste.result.tools as { inputSchema: { additionalProperties?: boolean } }[]) {
      assert.equal(t.inputSchema.additionalProperties, false);
    }
  });

  it("rechercher_epreuves filtre l'instantané (banque, filière, année, texte)", async () => {
    const r = await outil("rechercher_epreuves", { texte: "maths", banque: "X-ENS", filiere: "MP", annee: 2024 });
    const corps = JSON.parse(r.content[0]!.text);
    assert.equal(corps.total, 1);
    assert.equal(corps.epreuves[0].id, BASE.slug);
    assert.equal(corps.epreuves[0].banque, "X-ENS");
    assert.equal(corps.epreuves[0].matiere, "Maths A");
  });

  it("rechercher_epreuves : la page 2 atteint les fiches 51 à 60", async () => {
    const p1 = JSON.parse((await outil("rechercher_epreuves", { texte: "ccinp physique", limite: 50 })).content[0]!.text);
    const p2 = JSON.parse((await outil("rechercher_epreuves", { texte: "ccinp physique", limite: 50, page: 2 })).content[0]!.text);
    assert.equal(p1.total, 60);
    assert.equal(p1.epreuves.length, 50);
    assert.equal(p1.page_suivante, true);
    assert.equal(p2.epreuves.length, 10);
    assert.equal(p2.page_suivante, false);
    const vus = new Set([...p1.epreuves, ...p2.epreuves].map((e: { id: string }) => e.id));
    assert.equal(vus.size, 60);
  });

  it("catalogue muet : message sobre", async () => {
    const muet: SourceCatalogue = { ...source, fiches: async () => null };
    const r = await traiterPost(
      requete({ jsonrpc: "2.0", id: 4, method: "tools/call", params: { name: "search", arguments: { query: "maths" } } }),
      muet,
      new Limiteur(),
    );
    const corps = (await r.json()) as { result: { isError?: boolean; content: { text: string }[] } };
    assert.equal(corps.result.isError, true);
    assert.match(corps.result.content[0]!.text, /indisponible/);
  });

  it("lire_epreuve liste les documents sans inventer de Markdown", async () => {
    const r = await outil("lire_epreuve", { slug: BASE.slug });
    const f = JSON.parse(r.content[0]!.text);
    assert.deepEqual(f.documents.corrige.modes, ["brut", "guide"]);
    assert.equal(f.documents.sujet.lien_officiel, BASE.sujet_url);
    assert.equal(f.documents.sujet.markdown_sur_le_site, false);
    assert.match(f.documents.corrige.exports_brut.pdf, /^https:\/\/sujet-corriges\.ai\/api\/catalog\/documents\/corriges\//);
  });

  it("lire_corrige borne la réponse et sait extraire une question", async () => {
    const entier = await outil("lire_corrige", { slug: BASE.slug, mode: "brut" });
    assert.ok(entier.content[0]!.text.length < MAX_CARACTERES + 2000);
    assert.match(entier.content[0]!.text, /Texte tronqué/);
    const q = await outil("lire_corrige", { slug: BASE.slug, mode: "guide", question: "2" });
    assert.match(q.content[0]!.text, /reponse deux/);
    assert.doesNotMatch(q.content[0]!.text, /reponse un/);
    assert.doesNotMatch(q.content[0]!.text, /lorem/);
    const absent = await outil("lire_corrige", { slug: BASE.slug, question: "77" });
    assert.equal(absent.isError, true);
    assert.match(absent.content[0]!.text, /Question 1/);
  });

  it("lire_sujet et lire_rapport_jury renvoient le lien officiel quand le texte manque", async () => {
    const s = JSON.parse((await outil("lire_sujet", { slug: BASE.slug })).content[0]!.text);
    assert.equal(s.lien_officiel, BASE.sujet_url);
    assert.match(s.message, /lien officiel/);
    const r = JSON.parse((await outil("lire_rapport_jury", { slug: BASE.slug })).content[0]!.text);
    assert.equal(r.lien_officiel, null);
  });

  it("attribue le fac-similé sans le présenter comme un lien officiel", async () => {
    const slug = "bel_bl_sciences-sociales_2026";
    const fiche = JSON.parse((await outil("lire_epreuve", { slug })).content[0]!.text);
    const sujet = JSON.parse((await outil("lire_sujet", { slug })).content[0]!.text);
    for (const doc of [fiche.documents.sujet, sujet]) {
      assert.equal(doc.lien_officiel, null);
      assert.equal(doc.lien_source, "https://enseignant.example/sujet.pdf");
      assert.equal(doc.provenance, "Fac-similé publié par l’enseignant");
    }
  });

  it("search et fetch suivent le format des connecteurs ChatGPT", async () => {
    const s = JSON.parse((await outil("search", { query: "x-ens maths" })).content[0]!.text);
    assert.deepEqual(Object.keys(s.results[0]).sort(), ["id", "title", "url"]);
    const f = JSON.parse((await outil("fetch", { id: s.results[0].id })).content[0]!.text);
    assert.equal(f.id, BASE.slug);
    assert.ok(f.title && f.url && f.text.length <= MAX_CARACTERES + 6000);
    const parUrl = JSON.parse((await outil("fetch", { id: s.results[0].url })).content[0]!.text);
    assert.equal(parUrl.id, BASE.slug);
    const mauvais = await outil("fetch", { id: "https://autre.example/epreuves/x" });
    assert.equal(mauvais.isError, true);
  });

  it("épreuve inconnue : message sobre", async () => {
    const r = await outil("lire_epreuve", { slug: "nope" });
    assert.equal(r.isError, true);
    assert.match(r.content[0]!.text, /introuvable/);
  });

  it("slug avec « / » refusé avant tout appel à l'API", async () => {
    let appels = 0;
    const espion: SourceCatalogue = {
      ...source,
      detail: async (slug) => {
        appels += 1;
        return source.detail(slug);
      },
    };
    const r = await traiterPost(
      requete({
        jsonrpc: "2.0",
        id: 3,
        method: "tools/call",
        params: { name: "lire_epreuve", arguments: { slug: "../discussions/x" } },
      }),
      espion,
      new Limiteur(),
    );
    const corps = (await r.json()) as { result?: { isError?: boolean }; error?: unknown };
    assert.ok(corps.error || corps.result?.isError, "le slug invalide doit être refusé");
    assert.equal(appels, 0);
  });

  it("pas de secret ni de détail interne dans une erreur amont", async () => {
    const casse: SourceCatalogue = { ...source, detail: async () => { throw new Error("secret-xyz http://interne:8000"); } };
    const r = await traiterPost(
      requete({ jsonrpc: "2.0", id: 2, method: "tools/call", params: { name: "lire_epreuve", arguments: { slug: "a" } } }),
      casse,
      new Limiteur(),
    );
    const texte = await r.text();
    assert.doesNotMatch(texte, /secret-xyz|interne/);
  });

  it("GET et DELETE : 405 ; OPTIONS : 204 avec CORS", () => {
    const g = methodeNonPermise();
    assert.equal(g.status, 405);
    assert.equal(g.headers.get("allow"), "POST, OPTIONS");
    const o = optionsMcp();
    assert.equal(o.status, 204);
    assert.equal(o.headers.get("access-control-allow-origin"), "*");
  });

  it("deux préfixes falsifiés partagent le même plafond", async () => {
    const l = new Limiteur(1, 60_000);
    const corps = { jsonrpc: "2.0", id: 1, method: "tools/list" };
    const ok = await traiterPost(
      requete(corps, { "x-forwarded-for": "1.1.1.1, 203.0.113.50, 104.16.0.1" }),
      source,
      l,
    );
    const trop = await traiterPost(
      requete(corps, { "x-forwarded-for": "8.8.8.8, 203.0.113.50, 104.16.0.1" }),
      source,
      l,
    );
    assert.equal(ok.status, 200);
    assert.equal(trop.status, 429);
  });

  it("refuse JSON illisible, corps trop gros, et limite le débit", async () => {
    assert.equal((await traiterPost(requete("{pas json"), source, new Limiteur())).status, 400);
    assert.equal((await traiterPost(requete("x".repeat(MAX_CORPS + 1)), source, new Limiteur())).status, 413);
    // Envoi en morceaux, sans Content-Length : refusé dès la limite, sans tout lire.
    let envoyes = 0;
    const flux = new ReadableStream<Uint8Array>({
      pull(controleur) {
        envoyes += 1;
        if (envoyes > 1000) controleur.close();
        else controleur.enqueue(new Uint8Array(16 * 1024));
      },
    });
    const enMorceaux = new Request("https://sujet-corriges.ai/mcp", {
      method: "POST",
      headers: { "content-type": "application/json", "x-forwarded-for": "9.9.8.1" },
      body: flux,
      duplex: "half",
    } as RequestInit);
    assert.equal(enMorceaux.headers.get("content-length"), null);
    assert.equal((await traiterPost(enMorceaux, source, new Limiteur())).status, 413);
    assert.ok(envoyes < 10, `${envoyes} morceaux lus`);
    const l = new Limiteur(1, 60_000);
    const mm = { "x-forwarded-for": "7.7.7.7" };
    const ok = await traiterPost(requete({ jsonrpc: "2.0", id: 1, method: "tools/list" }, mm), source, l);
    assert.equal(ok.status, 200);
    const trop = await traiterPost(requete({ jsonrpc: "2.0", id: 1, method: "tools/list" }, mm), source, l);
    assert.equal(trop.status, 429);
    assert.ok(trop.headers.get("retry-after"));
  });

  it("répond en JSON même sans en-tête Accept", async () => {
    const r = await traiterPost(
      new Request("https://sujet-corriges.ai/mcp", {
        method: "POST",
        headers: { "content-type": "application/json", "x-forwarded-for": "5.5.5.5" },
        body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/list" }),
      }),
      source,
      new Limiteur(),
    );
    assert.equal(r.status, 200);
  });
});

describe("lignesJournal", () => {
  it("résume outils, clients et méthodes sans les notifications", () => {
    assert.deepEqual(
      lignesJournal([
        { jsonrpc: "2.0", id: 1, method: "initialize", params: { clientInfo: { name: "claude-ai" } } },
        { jsonrpc: "2.0", method: "notifications/initialized" },
        { jsonrpc: "2.0", id: 2, method: "tools/list" },
        { jsonrpc: "2.0", id: 3, method: "tools/call", params: { name: "lire_corrige" } },
      ]),
      ["[mcp] initialize client=claude-ai", "[mcp] tools/list", "[mcp] tools/call outil=lire_corrige"],
    );
  });

  it("neutralise un nom hostile et ignore ce qui n'est pas une requête", () => {
    assert.deepEqual(lignesJournal({ method: "tools/call", params: { name: "x\n[mcp] faux" } }), [
      "[mcp] tools/call outil=x__mcp__faux",
    ]);
    assert.deepEqual(lignesJournal("texte"), []);
    assert.deepEqual(lignesJournal({ method: "initialize" }), ["[mcp] initialize client=?"]);
  });
});
