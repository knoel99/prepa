import assert from "node:assert/strict";
import { randomBytes } from "node:crypto";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import { NOM_ENTETE_FRONT, poserSecretFront, secretFront } from "./secretFront.ts";

const NOM_VARIABLE = "BELLECOPIE_" + "FRONT_SECRET";

function valeurDeTest(): string {
  return randomBytes(16).toString("hex");
}

describe("secret du front", () => {
  it("lit la variable d'environnement, sans valeur écrite dans le module", () => {
    const source = readFileSync(new URL("./secretFront.ts", import.meta.url), "utf8");
    assert.equal(source.includes("NEXT_PUBLIC_"), false);
    const precedent = process.env[NOM_VARIABLE];
    const valeur = valeurDeTest();
    process.env[NOM_VARIABLE] = `  ${valeur}  `;
    try {
      assert.equal(secretFront(), valeur);
      const entetes = new Headers();
      entetes.set(NOM_ENTETE_FRONT, valeurDeTest());
      poserSecretFront(entetes);
      assert.equal(entetes.get(NOM_ENTETE_FRONT), valeur);
    } finally {
      if (precedent === undefined) delete process.env[NOM_VARIABLE];
      else process.env[NOM_VARIABLE] = precedent;
    }
  });

  it("retire l'en-tête quand la variable est absente", () => {
    const precedent = process.env[NOM_VARIABLE];
    delete process.env[NOM_VARIABLE];
    try {
      assert.equal(secretFront(), "");
      const entetes = new Headers();
      entetes.set(NOM_ENTETE_FRONT, valeurDeTest());
      poserSecretFront(entetes);
      assert.equal(entetes.get(NOM_ENTETE_FRONT), null);
    } finally {
      if (precedent === undefined) delete process.env[NOM_VARIABLE];
      else process.env[NOM_VARIABLE] = precedent;
    }
  });

  it("ne pose pas l'en-tête dans le navigateur", () => {
    const precedentEnv = process.env[NOM_VARIABLE];
    const precedentFenetre = globalThis.window;
    process.env[NOM_VARIABLE] = valeurDeTest();
    globalThis.window = {} as Window & typeof globalThis;
    try {
      const entetes = new Headers();
      poserSecretFront(entetes);
      assert.equal(entetes.get(NOM_ENTETE_FRONT), null);
    } finally {
      // Les types DOM déclarent `window` obligatoire : `delete` n'accepte qu'une propriété optionnelle.
      const hote = globalThis as { window?: Window & typeof globalThis };
      if (precedentFenetre === undefined) delete hote.window;
      else hote.window = precedentFenetre;
      if (precedentEnv === undefined) delete process.env[NOM_VARIABLE];
      else process.env[NOM_VARIABLE] = precedentEnv;
    }
  });
});

describe("rewrite et lectures SSR", () => {
  it("posent l'en-tête côté serveur, pas dans la réponse au navigateur", () => {
    const proxy = readFileSync(new URL("../proxy.ts", import.meta.url), "utf8");
    assert.match(proxy, /poserSecretFront\(entetes\)/);
    assert.match(proxy, /NextResponse\.rewrite\(destination, \{ request: \{ headers: entetes \} \}\)/);
    assert.doesNotMatch(proxy, /headers\.set\(\s*NOM_ENTETE_FRONT/);

    const lectures = readFileSync(new URL("./api.ts", import.meta.url), "utf8");
    assert.match(lectures, /poserSecretFront\(entetes\)/);
    assert.match(lectures, /headers: entetesCatalogue\(\)/);

    const route = readFileSync(new URL("../app/api/[...path]/route.ts", import.meta.url), "utf8");
    assert.match(route, /path\[0\] === "catalog"\) poserSecretFront\(entetesRequete\)/);
    assert.match(route, /cible\.delete\("x-bellecopie-front"\)/);
  });
});

describe("le secret du BFF compte", () => {
  it("origine.ts pose le secret ; les autres modules compte ne le lisent pas", () => {
    const origine = readFileSync(new URL("./origine.ts", import.meta.url), "utf8");
    assert.match(origine, /poserSecretFront\(entetes\)/);
    assert.match(origine, /x-forwarded-for/);

    const fichiers = [
      "../lib/session.ts",
      "../app/compte/actions.ts",
      "../app/compte/actions-fournisseurs.ts",
      "../app/compte/export/route.ts",
      "../lib/oauth.ts",
      "../lib/configCompte.ts",
    ];
    for (const relatif of fichiers) {
      const source = readFileSync(new URL(relatif, import.meta.url), "utf8");
      assert.equal(source.includes("BELLECOPIE_FRONT_SECRET"), false, relatif);
      assert.equal(source.includes("poserSecretFront"), false, relatif);
      assert.equal(source.includes(NOM_ENTETE_FRONT), false, relatif);
    }
  });
});
