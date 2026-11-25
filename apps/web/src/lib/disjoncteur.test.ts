import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { ApiInjoignable, creerDisjoncteur } from "./disjoncteur.ts";

function horloge() {
  let t = 0;
  return { maintenant: () => t, avancer: (ms: number) => { t += ms; } };
}

const ok = () => Promise.resolve(new Response("ok"));
const panne = () => Promise.reject(new TypeError("fetch failed"));

describe("disjoncteur des appels API", () => {
  it("s'ouvre après deux échecs réseau de suite, puis n'appelle plus l'API", async () => {
    const h = horloge();
    const d = creerDisjoncteur({ seuil: 2, pauseMs: 10_000, maintenant: h.maintenant });
    await assert.rejects(d.appeler(panne));
    assert.equal(d.etat(), "ferme");
    await assert.rejects(d.appeler(panne));
    assert.equal(d.etat(), "ouvert");
    const signaux: (AbortSignal | undefined)[] = [];
    await assert.rejects(
      d.appeler((coupe) => {
        signaux.push(coupe);
        return coupe?.aborted ? Promise.reject(coupe.reason) : ok();
      }),
      ApiInjoignable,
    );
    assert.equal(signaux.length, 1);
    assert.equal(signaux[0]?.aborted, true);
  });

  it("ouvert, sert encore ce que le cache rend sans réseau", async () => {
    const h = horloge();
    const d = creerDisjoncteur({ seuil: 1, maintenant: h.maintenant });
    await assert.rejects(d.appeler(panne));
    const reponse = await d.appeler(() => Promise.resolve(new Response("en cache")));
    assert.equal(await reponse.text(), "en cache");
    assert.equal(d.etat(), "ouvert");
  });

  it("après la pause, un essai réussi le referme ; un essai raté le rouvre", async () => {
    const h = horloge();
    const d = creerDisjoncteur({ seuil: 2, pauseMs: 10_000, maintenant: h.maintenant });
    await assert.rejects(d.appeler(panne));
    await assert.rejects(d.appeler(panne));
    h.avancer(10_001);
    assert.equal(d.etat(), "essai");
    await assert.rejects(d.appeler(panne));
    assert.equal(d.etat(), "ouvert");
    h.avancer(10_001);
    await d.appeler(ok);
    assert.equal(d.etat(), "ferme");
  });

  it("une réponse de l'API, même 404 ou 500, compte comme un succès ; 502/503/504 non", async () => {
    const d = creerDisjoncteur({ seuil: 2 });
    await d.appeler(() => Promise.resolve(new Response("", { status: 503 })));
    await d.appeler(() => Promise.resolve(new Response("", { status: 404 })));
    await d.appeler(() => Promise.resolve(new Response("", { status: 502 })));
    assert.equal(d.etat(), "ferme");
    await d.appeler(() => Promise.resolve(new Response("", { status: 504 })));
    assert.equal(d.etat(), "ouvert");
    const d2 = creerDisjoncteur({ seuil: 2 });
    await d2.appeler(() => Promise.resolve(new Response("", { status: 500 })));
    await d2.appeler(() => Promise.resolve(new Response("", { status: 500 })));
    assert.equal(d2.etat(), "ferme");
  });

  it("pendant l'essai, les autres appels restent coupés", async () => {
    const h = horloge();
    const d = creerDisjoncteur({ seuil: 1, pauseMs: 1_000, maintenant: h.maintenant });
    await assert.rejects(d.appeler(panne));
    h.avancer(1_001);
    let liberer: (r: Response) => void = () => {};
    const essai = d.appeler(() => new Promise<Response>((r) => { liberer = r; }));
    await assert.rejects(d.appeler((coupe) => (coupe ? Promise.reject(new Error("coupé")) : ok())), ApiInjoignable);
    liberer(new Response("ok"));
    await essai;
    assert.equal(d.etat(), "ferme");
  });
});
