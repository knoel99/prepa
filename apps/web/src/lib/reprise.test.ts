import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import {
  MESSAGE_INDISPONIBLE,
  effacerSessionApresRafraichissement,
  fetchAvecReprise,
  messageConnexion,
  statutAReprendre,
} from "./reprise.ts";

const attendre = async () => {};

describe("reprise des appels API", () => {
  it("ne traite un 502 ni comme un mot de passe faux ni comme une session morte", () => {
    assert.equal(statutAReprendre(502), true);
    assert.equal(statutAReprendre(401), false);
    assert.equal(messageConnexion(401), "Identifiants invalides.");
    assert.equal(messageConnexion(502), MESSAGE_INDISPONIBLE);
    assert.equal(messageConnexion(503), MESSAGE_INDISPONIBLE);
    assert.equal(messageConnexion(500), MESSAGE_INDISPONIBLE);
    assert.equal(messageConnexion(429)?.includes("Trop de tentatives"), true);
    assert.equal(messageConnexion(400), null);
    assert.equal(messageConnexion(403), null);
    assert.equal(effacerSessionApresRafraichissement(401), true);
    assert.equal(effacerSessionApresRafraichissement(403), true);
    assert.equal(effacerSessionApresRafraichissement(502), false);
    assert.equal(effacerSessionApresRafraichissement(500), false);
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
      "http://api.test/jeton/",
      { method: "POST", cache: "no-store", headers: { Accept: "application/json" } },
      { attendre, fetchImpl },
    );
    assert.equal(reponse.status, 200);
    assert.deepEqual(vus, ["no-store|", "no-store|2"]);
  });

  it("ne reprend pas un 401", async () => {
    let appels = 0;
    const fetchImpl = async () => {
      appels += 1;
      return new Response("non", { status: 401 });
    };
    const reponse = await fetchAvecReprise("http://api.test/jeton/", {}, { attendre, fetchImpl });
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
    assert.match(front, /healthCheckPath:\s*\/healthz/);
    assert.match(front, /keepAliveTimeout 65000/);
    assert.doesNotMatch(front, /healthCheckPath:\s*\/\s*(?:\n|$)/);
    const route = readFileSync(new URL("../app/healthz/route.ts", import.meta.url), "utf8");
    assert.match(route, /status:\s*"ok"/);
    assert.doesNotMatch(route, /origineApi|listerCatalogue/);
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
