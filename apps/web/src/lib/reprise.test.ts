import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import { fetchAvecReprise, statutAReprendre } from "./reprise.ts";

const attendre = async () => {};

describe("reprise des appels API", () => {
  it("reprend les erreurs de basculement, pas les refus", () => {
    assert.equal(statutAReprendre(502), true);
    assert.equal(statutAReprendre(500), true);
    assert.equal(statutAReprendre(401), false);
    assert.equal(statutAReprendre(404), false);
  });

  it("reprend un 502 puis rend la réponse saine", async () => {
    const vus: string[] = [];
    const fetchImpl = async (_url: string, init?: { headers?: HeadersInit; cache?: RequestCache }) => {
      const entetes = new Headers(init?.headers);
      vus.push(`${init?.cache ?? ""}|${entetes.get("x-bellecopie-tentative") ?? ""}`);
      if (vus.length === 1) return new Response("bad", { status: 502 });
      return new Response("ok", { status: 200 });
    };
    const reponse = await fetchAvecReprise(
      "http://api.test/catalog/",
      { method: "POST", cache: "no-store", headers: { Accept: "application/json" } },
      { attendre, fetchImpl },
    );
    assert.equal(reponse.status, 200);
    assert.deepEqual(vus, ["no-store|", "no-store|2"]);
  });

  it("garde l'option de cache de l'appel en reprise (page prérendue reste statique)", async () => {
    const vus: unknown[] = [];
    const fetchImpl = async (_url: string, init?: { cache?: RequestCache; next?: { revalidate?: number | false } }) => {
      vus.push([init?.cache ?? null, init?.next?.revalidate ?? null]);
      if (vus.length === 1) throw new TypeError("fetch failed");
      return new Response("ok", { status: 200 });
    };
    await fetchAvecReprise("http://api.test/catalog/", { next: { revalidate: 60 } }, { attendre, fetchImpl });
    assert.deepEqual(vus, [
      [null, 60],
      [null, 60],
    ]);
  });

  it("ne reprend pas un 401", async () => {
    let appels = 0;
    const fetchImpl = async () => {
      appels += 1;
      return new Response("non", { status: 401 });
    };
    const reponse = await fetchAvecReprise("http://api.test/catalog/", {}, { attendre, fetchImpl });
    assert.equal(reponse.status, 401);
    assert.equal(appels, 1);
  });

  it("reprend une coupure réseau puis abandonne", async () => {
    let appels = 0;
    const fetchImpl = async () => {
      appels += 1;
      throw new Error("ECONNRESET");
    };
    await assert.rejects(
      () => fetchAvecReprise("http://api.test/x", {}, { tentatives: 2, attendre, fetchImpl }),
      /ECONNRESET/,
    );
    assert.equal(appels, 2);
  });
});

describe("sondes Render", () => {
  it("le front n'utilise plus l'accueil comme sonde", () => {
    const yaml = readFileSync(new URL("../../../../render.yaml", import.meta.url), "utf8");
    const front = yaml.split("name: bellecopie-front")[1] ?? "";
    const startSh = readFileSync(new URL("../../start.sh", import.meta.url), "utf8");
    assert.match(front, /healthCheckPath:\s*\/healthz/);
    assert.match(startSh, /KEEP_ALIVE_TIMEOUT=65000/);
    assert.doesNotMatch(front, /healthCheckPath:\s*\/\s*(?:\n|$)/);
  });

  it("le front borne V8 et glibc au démarrage sans brider le build", () => {
    const yaml = readFileSync(new URL("../../../../render.yaml", import.meta.url), "utf8");
    const front = yaml.split("name: bellecopie-front")[1]?.split("\ndatabases:")[0] ?? "";
    const ligneBuild = front.match(/^\s*buildCommand:\s*"([^"]+)"/m)?.[1] ?? "";
    const ligneStart = front.match(/^\s*startCommand:\s*"([^"]+)"/m)?.[1] ?? "";
    assert.doesNotMatch(ligneBuild, /NODE_OPTIONS/);
    assert.equal(ligneStart, "exec sh apps/web/start.sh");
    assert.doesNotMatch(ligneStart, /\bnpm\b/);

    const startSh = readFileSync(new URL("../../start.sh", import.meta.url), "utf8");
    assert.match(startSh, /\bexec env\b/);
    assert.match(startSh, /MALLOC_ARENA_MAX=2/);
    assert.match(startSh, /UV_THREADPOOL_SIZE=2/);
    assert.match(startSh, /KEEP_ALIVE_TIMEOUT=65000/);
    const mOldSh = startSh.match(/--max-old-space-size=(\d+)/);
    assert.ok(mOldSh && Number(mOldSh[1]) >= 64, "plafond Old Space trop bas (< 64 Mio) : risque OOM sur gros corrigés");
    assert.match(startSh, /--max-semi-space-size=\d+/);
    assert.match(startSh, /--optimize-for-size/);
    assert.match(startSh, /dist\/server\.mjs\b/);
    assert.doesNotMatch(startSh, /\bnpm\b/);

    const envVars = front.split(/^\s*envVars:\s*$/m)[1] ?? "";
    assert.match(envVars, /key:\s*MALLOC_ARENA_MAX[^\n]*\n\s*value:\s*"2"/);
    assert.doesNotMatch(envVars, /key:\s*NODE_OPTIONS/);

    const pkg = JSON.parse(readFileSync(new URL("../../package.json", import.meta.url), "utf8")) as {
      scripts?: { start?: string };
    };
    const start = pkg.scripts?.start ?? "";
    assert.match(start, /\bexec env\b/);
    assert.match(start, /MALLOC_ARENA_MAX=2/);
    assert.match(start, /UV_THREADPOOL_SIZE=2/);
    const mOldPkg = start.match(/--max-old-space-size=(\d+)/);
    assert.ok(mOldPkg && Number(mOldPkg[1]) >= 64);
    assert.match(start, /--max-semi-space-size=\d+/);
    assert.match(start, /--optimize-for-size/);
    assert.match(start, /dist\/server\.mjs\b/);
  });

  it("/healthz répond ok sans interroger l'API", async () => {
    const { reponseHealthz } = await import("../serveur/vuesTechniques.ts");
    const fetchAvant = globalThis.fetch;
    globalThis.fetch = () => Promise.reject(new Error("la sonde ne doit pas appeler l'API"));
    try {
      const reponse = reponseHealthz();
      assert.equal(reponse.status, 200);
      assert.equal(reponse.headers["Cache-Control"], "no-store");
      assert.deepEqual(JSON.parse(reponse.body), { status: "ok" });
    } finally {
      globalThis.fetch = fetchAvant;
    }
  });

  it("gunicorn survit au basculement sans heartbeat sur disque", () => {
    const yaml = readFileSync(new URL("../../../../render.yaml", import.meta.url), "utf8");
    const api = yaml.split("name: bellecopie-front")[0] ?? "";
    assert.match(api, /--graceful-timeout 25/);
    assert.match(api, /--keep-alive 5/);
    assert.match(api, /--worker-tmp-dir \/dev\/shm/);
    assert.match(api, /maxShutdownDelaySeconds:\s*45/);
  });
});
