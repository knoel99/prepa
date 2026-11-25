import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { memoPartage } from "./memoPartage.ts";

describe("copie partagée d'une lecture", () => {
  it("lit une fois pour des appels simultanés, puis sert la copie jusqu'à l'échéance", async () => {
    let lectures = 0;
    let t = 0;
    const lire = memoPartage(async () => ({ n: ++lectures }), 1000, () => t);
    const [a, b, c] = await Promise.all([lire(), lire(), lire()]);
    assert.equal(lectures, 1);
    assert.equal(a, b);
    assert.equal(b, c);
    t = 999;
    assert.equal(await lire(), a);
    t = 1000;
    // Échue : la copie d'avant tout de suite, la relecture en arrière-plan.
    assert.equal(await lire(), a);
    await new Promise((r) => setImmediate(r));
    assert.deepEqual(await lire(), { n: 2 });
    assert.equal(lectures, 2);
  });

  it("une copie échue ne fait pas attendre une relecture lente", async () => {
    let t = 0;
    let liberer: (v: string) => void = () => {};
    let premiere = true;
    const lire = memoPartage(() => {
      if (premiere) {
        premiere = false;
        return Promise.resolve("v1");
      }
      return new Promise<string>((r) => { liberer = r; });
    }, 10, () => t);
    assert.equal(await lire(), "v1");
    t = 20;
    assert.equal(await lire(), "v1");
    assert.equal(await lire(), "v1");
    liberer("v2");
    await new Promise((r) => setImmediate(r));
    assert.equal(await lire(), "v2");
  });

  it("garde la dernière valeur si la relecture échoue ou rend null", async () => {
    let t = 0;
    let mode: "ok" | "erreur" | "null" = "ok";
    const lire = memoPartage(async () => {
      if (mode === "erreur") throw new Error("API absente");
      return mode === "null" ? null : "catalogue";
    }, 10, () => t);
    assert.equal(await lire(), "catalogue");
    t = 20;
    mode = "erreur";
    assert.equal(await lire(), "catalogue");
    await new Promise((r) => setImmediate(r));
    mode = "null";
    assert.equal(await lire(), "catalogue");
    await new Promise((r) => setImmediate(r));
    assert.equal(await lire(), "catalogue");
  });

  it("rend null tant qu'aucune lecture n'a réussi", async () => {
    const lire = memoPartage(async (): Promise<string | null> => {
      throw new Error("API absente");
    }, 10);
    assert.equal(await lire(), null);
  });
});
