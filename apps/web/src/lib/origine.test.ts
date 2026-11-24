import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { describe, it } from "node:test";
import { fileURLToPath, pathToFileURL } from "node:url";

import { origineApi } from "./origine.ts";

// Le runner Node ne résout pas `@/` ni `next/server` sans suffixe.
const WEB = fileURLToPath(new URL("../..", import.meta.url));
const SRC = path.join(WEB, "src");
const NEXT = path.join(WEB, "node_modules", "next");

type Contexte = { parentURL?: string };
type Resolution = { url: string };
type Suivant = (specifier: string, context: Contexte) => Resolution;

const { registerHooks } = createRequire(import.meta.url)("node:module") as {
  registerHooks: (hooks: {
    resolve: (specifier: string, context: Contexte, next: Suivant) => Resolution;
  }) => void;
};

function resoudre(specifier: string): string | undefined {
  if (specifier.startsWith("@/")) {
    const base = path.join(SRC, specifier.slice(2));
    for (const ext of [".ts", ".tsx", ".js"]) {
      const candidat = `${base}${ext}`;
      if (existsSync(candidat)) return pathToFileURL(candidat).href;
    }
  }
  if (specifier === "next/headers" || specifier === "next/server") {
    return pathToFileURL(path.join(NEXT, `${specifier.slice("next/".length)}.js`)).href;
  }
  return undefined;
}

registerHooks({
  resolve(specifier, context, next) {
    const url = resoudre(specifier);
    return next(url ?? specifier, context);
  },
});

const { NextRequest } = await import("next/server");
const { proxy } = await import("../proxy.ts");

const REPLI_LOCAL = "http://127.0.0.1:8000";
const HOSTPORT = "bellecopie-api:10000";
const ORIGINE_PRIVEE = `http://${HOSTPORT}`;

function avecOrigine(valeur: string | undefined, essai: () => void) {
  const avant = process.env.API_ORIGIN;
  if (valeur === undefined) delete process.env.API_ORIGIN;
  else process.env.API_ORIGIN = valeur;
  try {
    essai();
  } finally {
    if (avant === undefined) delete process.env.API_ORIGIN;
    else process.env.API_ORIGIN = avant;
  }
}

describe("origine API", () => {
  it("retombe sur le loopback local sans variable", () => {
    avecOrigine(undefined, () => {
      assert.equal(origineApi(), REPLI_LOCAL);
    });
  });

  it("retombe sur le loopback local si la variable est vide", () => {
    avecOrigine("  ", () => {
      assert.equal(origineApi(), REPLI_LOCAL);
    });
  });

  it("préfixe http:// au hostport privé Render", () => {
    avecOrigine(`  ${HOSTPORT}/  `, () => {
      const cible = new URL("/api/catalog/epreuves/?page=2", origineApi());
      assert.equal(origineApi(), ORIGINE_PRIVEE);
      assert.equal(cible.href, `${ORIGINE_PRIVEE}/api/catalog/epreuves/?page=2`);
      assert.equal(cible.protocol, "http:");
      assert.doesNotMatch(cible.href, /onrender\.com/);
    });
  });

  it("garde une URL explicite et retire le slash final", () => {
    avecOrigine("https://api.exemple:8443/", () => {
      assert.equal(origineApi(), "https://api.exemple:8443");
    });
  });
});

const { GET: relaisGet, HEAD: relaisHead } = await import("../app/api/catalog/documents/[...cle]/route.ts");

type Appel = { url: string; init: RequestInit };

/** Lance la route de relais avec un `fetch` simulé ; rend l'appel amont et la réponse. */
async function relayer(
  url: string,
  init: RequestInit = {},
  amont: Response = new Response("%PDF", { headers: { "content-type": "application/pdf" } }),
): Promise<{ appel: Appel; reponse: Response }> {
  const avant = globalThis.fetch;
  let appel: Appel | undefined;
  globalThis.fetch = (async (cible: string, options: RequestInit) => {
    appel = { url: String(cible), init: options };
    return amont;
  }) as typeof fetch;
  try {
    const requete = new Request(url, init);
    const reponse = await (init.method === "HEAD" ? relaisHead : relaisGet)(requete);
    assert.ok(appel, "la route doit appeler Django");
    return { appel, reponse };
  } finally {
    globalThis.fetch = avant;
  }
}

async function avecOrigineAsync<T>(valeur: string | undefined, essai: () => Promise<T>): Promise<T> {
  const avant = process.env.API_ORIGIN;
  if (valeur === undefined) delete process.env.API_ORIGIN;
  else process.env.API_ORIGIN = valeur;
  try {
    return await essai();
  } finally {
    if (avant === undefined) delete process.env.API_ORIGIN;
    else process.env.API_ORIGIN = avant;
  }
}

describe("relais des documents", () => {
  it("appelle le hostport privé, pas l'hôte public, sans le montrer au navigateur", async () => {
    await avecOrigineAsync(HOSTPORT, async () => {
      const { appel, reponse } = await relayer(
        "https://bellecopie-web.onrender.com/api/catalog/documents/annales/x/sujet.pdf?v=2",
      );
      assert.equal(appel.url, `${ORIGINE_PRIVEE}/api/catalog/documents/annales/x/sujet.pdf?v=2`);
      assert.equal(reponse.status, 200);
      assert.equal(reponse.headers.get("x-middleware-rewrite"), null);
      assert.equal(reponse.headers.get("content-type"), "application/pdf");
    });
  });

  it("pose le secret front sur la requête relayée, jamais sur la réponse", async () => {
    const nom = "BELLECOPIE_" + "FRONT_SECRET";
    const avant = process.env[nom];
    process.env[nom] = "secret-de-test";
    try {
      const { appel, reponse } = await relayer(
        "https://front.exemple/api/catalog/documents/a.pdf",
        { headers: { "x-bellecopie-front": "forge-par-le-navigateur" } },
        new Response("%PDF", { headers: { "x-bellecopie-front": "fuite" } }),
      );
      assert.equal(new Headers(appel.init.headers).get("x-bellecopie-front"), "secret-de-test");
      assert.equal(reponse.headers.get("x-bellecopie-front"), null);
    } finally {
      if (avant === undefined) delete process.env[nom];
      else process.env[nom] = avant;
    }
  });

  it("retire les en-têtes de relais du navigateur et pose la clé du visiteur", async () => {
    await avecOrigineAsync(HOSTPORT, async () => {
      const { appel } = await relayer("https://front.exemple/api/catalog/documents/x/sujet.md", {
        headers: {
          "x-forwarded-for": "203.0.113.8",
          "x-forwarded-proto": "https",
          forwarded: "for=203.0.113.8",
          "x-bellecopie-client": "6.6.6.6",
        },
      });
      const entetes = new Headers(appel.init.headers);
      assert.equal(entetes.get("x-forwarded-for"), null);
      assert.equal(entetes.get("x-forwarded-proto"), null);
      assert.equal(entetes.get("forwarded"), null);
      assert.equal(entetes.get("x-bellecopie-client"), "203.0.113.8");
    });
  });

  it("appelle le repli local quand API_ORIGIN est absente, et HEAD rend un corps vide", async () => {
    await avecOrigineAsync(undefined, async () => {
      const { appel, reponse } = await relayer("https://front.exemple/api/catalog/documents/a.pdf", { method: "HEAD" });
      assert.equal(appel.url, `${REPLI_LOCAL}/api/catalog/documents/a.pdf`);
      assert.equal(appel.init.method, "HEAD");
      assert.equal(await reponse.text(), "");
    });
  });
});

describe("proxy serveur", () => {
  it("ne laisse passer les documents qu'en lecture", () => {
    const vue = "https://front.exemple/api/catalog/documents/a.pdf";
    for (const method of ["POST", "PUT", "PATCH", "DELETE", "OPTIONS"]) {
      const reponse = proxy(new NextRequest(vue, { method }));
      assert.equal(reponse.status, 405, method);
      assert.equal(reponse.headers.get("allow"), "GET, HEAD", method);
    }
    for (const method of ["GET", "HEAD"]) {
      const reponse = proxy(new NextRequest(vue, { method }));
      assert.equal(reponse.headers.get("x-middleware-next"), "1", method);
      assert.equal(reponse.headers.get("x-middleware-rewrite"), null, method);
    }
  });

  it("ne relaie que les documents du store", () => {
    for (const chemin of [
      "/api/schema/",
      "/api/auth/jeton/",
      "/api/%61uth/",
      "/api/catalog%2Fx/",
      "/api/catalog/epreuves/",
      "/api/catalog/epreuves/facettes/",
      "/api/catalog/instantane/",
      "/api/catalog/documents",
    ]) {
      const reponse = proxy(new NextRequest(`https://front.exemple${chemin}`));
      assert.equal(reponse.status, 404, chemin);
      assert.equal(reponse.headers.get("x-middleware-rewrite"), null, chemin);
    }
  });
});
