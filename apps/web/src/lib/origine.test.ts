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

describe("proxy serveur", () => {
  it("réécrit vers le hostport privé, pas vers l'hôte public de la requête", () => {
    avecOrigine(HOSTPORT, () => {
      const requete = new NextRequest(
        "https://bellecopie-web.onrender.com/api/catalog/documents/annales/x/sujet.pdf?v=2",
      );
      const rewrite = proxy(requete).headers.get("x-middleware-rewrite");
      assert.equal(rewrite, `${ORIGINE_PRIVEE}/api/catalog/documents/annales/x/sujet.pdf?v=2`);
    });
  });

  it("pose le secret front sur la requête réécrite, jamais sur la réponse", () => {
    const nom = "BELLECOPIE_" + "FRONT_SECRET";
    const avant = process.env[nom];
    process.env[nom] = "secret-de-test";
    try {
      const reponse = proxy(
        new NextRequest("https://front.exemple/api/catalog/documents/a.pdf", {
          headers: { "x-bellecopie-front": "forge-par-le-navigateur" },
        }),
      );
      assert.equal(reponse.headers.get("x-middleware-request-x-bellecopie-front"), "secret-de-test");
      assert.equal(reponse.headers.get("x-bellecopie-front"), null);
    } finally {
      if (avant === undefined) delete process.env[nom];
      else process.env[nom] = avant;
    }
  });

  it("retire les en-têtes transmis pour le réseau privé", () => {
    avecOrigine(HOSTPORT, () => {
      const requete = new NextRequest(
        "https://front.exemple/api/catalog/documents/x/sujet.md",
        {
          headers: {
            "x-forwarded-for": "203.0.113.8",
            "x-forwarded-proto": "https",
            forwarded: "for=203.0.113.8",
          },
        },
      );
      const noms = (proxy(requete).headers.get("x-middleware-override-headers") ?? "")
        .split(",")
        .map((nom) => nom.trim().toLowerCase());
      assert.equal(noms.includes("x-forwarded-for"), false);
      assert.equal(noms.includes("x-forwarded-proto"), false);
      assert.equal(noms.includes("forwarded"), false);
    });
  });

  it("réécrit vers le repli local quand API_ORIGIN est absente", () => {
    avecOrigine(undefined, () => {
      const requete = new NextRequest("https://front.exemple/api/catalog/documents/a.pdf");
      const rewrite = proxy(requete).headers.get("x-middleware-rewrite");
      assert.equal(rewrite, `${REPLI_LOCAL}/api/catalog/documents/a.pdf`);
    });
  });

  it("ne relaie les documents qu'en lecture", () => {
    const vue = "https://front.exemple/api/catalog/documents/a.pdf";
    for (const method of ["POST", "PUT", "PATCH", "DELETE", "OPTIONS"]) {
      const reponse = proxy(new NextRequest(vue, { method }));
      assert.equal(reponse.status, 405, method);
      assert.equal(reponse.headers.get("allow"), "GET, HEAD", method);
      assert.equal(reponse.headers.get("x-middleware-rewrite"), null, method);
    }
    for (const method of ["GET", "HEAD"]) {
      const reponse = proxy(new NextRequest("https://front.exemple/api/catalog/documents/a.pdf", { method }));
      assert.notEqual(reponse.headers.get("x-middleware-rewrite"), null, method);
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
