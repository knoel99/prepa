import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  DELAI_AIDE_MS,
  MESSAGE_DELAI,
  MESSAGE_QUOTA,
  MESSAGE_SESSION,
  executerDemandeAide,
  type JetonDemande,
} from "./aideAppel.ts";

const URL_AIDE = "http://api.test/api/catalog/ia/aide/";

function entetes(access: string): Headers {
  return new Headers({ Authorization: `Bearer ${access}` });
}

function demande(jeton: JetonDemande, reste: Partial<Parameters<typeof executerDemandeAide>[0]> = {}) {
  return executerDemandeAide({
    slug: "x-ens_pc_chimie-a_2026",
    cible: "question",
    demande: "Pourquoi ?",
    ancre: "2a",
    jeton,
    relancer: async () => null,
    url: URL_AIDE,
    entetes,
    ...reste,
  });
}

describe("appel d'aide", () => {
  it("borne l'appel à 30 secondes", () => {
    assert.equal(DELAI_AIDE_MS, 30_000);
  });

  it("demande de se reconnecter quand la session a expiré, sans appeler l'aide", async () => {
    let appels = 0;
    const resultat = await demande(
      { ok: false, motif: "expire" },
      {
        fetchImpl: async () => {
          appels += 1;
          return Response.json({ detail: MESSAGE_QUOTA }, { status: 429 });
        },
      },
    );
    assert.equal(resultat.erreur, MESSAGE_SESSION);
    assert.equal(appels, 0);
  });

  it("renouvelle un jeton refusé puis affiche le quota", async () => {
    const vus: string[] = [];
    let essai = 0;
    const resultat = await demande(
      { ok: true, access: "access-expire" },
      {
        relancer: async () => "access-neuf",
        fetchImpl: async (url, init) => {
          assert.equal(url, URL_AIDE);
          assert.equal(init?.method, "POST");
          vus.push(new Headers(init?.headers).get("Authorization") ?? "");
          essai += 1;
          if (essai === 1) return Response.json({ detail: "token expiré" }, { status: 401 });
          return Response.json({ detail: MESSAGE_QUOTA }, { status: 429 });
        },
      },
    );
    assert.deepEqual(vus, ["Bearer access-expire", "Bearer access-neuf"]);
    assert.equal(resultat.erreur, MESSAGE_QUOTA);
  });

  it("demande de se reconnecter si le renouvellement échoue", async () => {
    let relances = 0;
    const resultat = await demande(
      { ok: true, access: "access-expire" },
      {
        relancer: async () => {
          relances += 1;
          return null;
        },
        fetchImpl: async () => Response.json({ detail: "token expiré" }, { status: 401 }),
      },
    );
    assert.equal(relances, 1);
    assert.equal(resultat.erreur, MESSAGE_SESSION);
  });

  it("n'attend pas le corps d'un 401 pour demander de se reconnecter", async () => {
    const debut = Date.now();
    const resultat = await demande(
      { ok: true, access: "access-expire" },
      {
        fetchImpl: async () =>
          new Response(
            new ReadableStream({
              pull() {
                return new Promise(() => {});
              },
            }),
            { status: 401 },
          ),
      },
    );
    assert.equal(resultat.erreur, MESSAGE_SESSION);
    assert.ok(Date.now() - debut < 500);
  });

  it("affiche le 429 de quota", async () => {
    const resultat = await demande(
      { ok: true, access: "access-valide" },
      {
        fetchImpl: async () => Response.json({ detail: MESSAGE_QUOTA }, { status: 429 }),
      },
    );
    assert.equal(resultat.erreur, "Vous avez atteint votre quota pour aujourd'hui. Revenez demain.");
  });

  it("ne confond pas le plafond à la minute avec le quota du jour", async () => {
    const resultat = await demande(
      { ok: true, access: "access-valide" },
      {
        fetchImpl: async () =>
          Response.json(
            { detail: "Trop de demandes d'aide : réessayez dans une minute." },
            { status: 429 },
          ),
      },
    );
    assert.equal(resultat.erreur, "Trop de demandes d'aide : réessayez dans une minute.");
  });

  it("rend un message clair quand le délai est dépassé", async () => {
    const debut = Date.now();
    const resultat = await demande(
      { ok: true, access: "access-valide" },
      {
        delaiMs: 40,
        fetchImpl: (_url, init) =>
          new Promise((_resolve, reject) => {
            const signal = init?.signal;
            if (!signal) {
              reject(new Error("signal absent"));
              return;
            }
            signal.addEventListener("abort", () => {
              reject(signal.reason instanceof Error ? signal.reason : new Error("abort"));
            });
          }),
      },
    );
    assert.equal(resultat.erreur, MESSAGE_DELAI);
    const ecoule = Date.now() - debut;
    assert.ok(ecoule < 1_000, `attendu bien en dessous de 30 s, obtenu ${ecoule} ms`);
  });
});
