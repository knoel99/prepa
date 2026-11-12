import assert from "node:assert/strict";
import { describe, it } from "node:test";

import fc from "fast-check";

import {
  BLOCS_MAX_NOMBRE,
  ancreDeLaSelection,
  blocValide,
  blocsDuFil,
  erreurBlocs,
  libelleBlocs,
  normaliserBlocs,
} from "./questionBlocs.ts";

describe("ids de blocs", () => {
  it("accepte l12 et l13-17, refuse le reste", () => {
    assert.equal(blocValide("l12"), true);
    assert.equal(blocValide("l13-17"), true);
    assert.equal(blocValide("l1000000"), true);
    for (const mauvais of ["", "l0", "l012", "l17-13", "l5-5", "l13-07", "bloc", "l12 ", "L12"]) {
      assert.equal(blocValide(mauvais), false, mauvais);
    }
  });

  it("normalise comme dataset.blocsSelectionnes", () => {
    assert.deepEqual(normaliserBlocs("  l15   l12 l15 l13-17 "), {
      ok: true,
      stocke: "l15 l12 l13-17",
      ids: ["l15", "l12", "l13-17"],
    });
    assert.deepEqual(normaliserBlocs([" l20 ", "l20"]), {
      ok: true,
      stocke: "l20",
      ids: ["l20"],
    });
    assert.deepEqual(normaliserBlocs(""), { ok: true, stocke: "", ids: [] });
    assert.deepEqual(normaliserBlocs(null), { ok: true, stocke: "", ids: [] });
    assert.equal(erreurBlocs("l12 l0"), "Identifiant de bloc invalide.");
    assert.equal(erreurBlocs(Array.from({ length: BLOCS_MAX_NOMBRE + 1 }, (_, i) => `l${i + 1}`)), "Trop de blocs (400 au plus).");
    assert.equal(erreurBlocs("l12"), null);
  });

  it("nomme les lignes, et se résume au-delà de huit blocs", () => {
    assert.equal(libelleBlocs([]), "");
    assert.equal(libelleBlocs(["l12"]), "ligne 12");
    assert.equal(libelleBlocs(["l13-17", "l20"]), "lignes 13 à 17, ligne 20");
    assert.equal(libelleBlocs(["l1", "l2", "l3", "l4", "l5", "l6", "l7", "l8", "l9"]), "9 blocs");
  });

  it("rattache le titre qui précède le premier bloc", () => {
    const reperes = [
      { id: "l1", ancre: "question-1" },
      { id: "l2", ancre: null },
      { id: "l3", ancre: "" },
      { id: "l8-10", ancre: "question-2" },
      { id: "l11", ancre: null },
    ];
    assert.equal(ancreDeLaSelection(reperes, ["l2", "l3"]), "question-1");
    assert.equal(ancreDeLaSelection(reperes, ["l8-10"]), "question-2");
    assert.equal(ancreDeLaSelection(reperes, ["l11", "l2"]), "question-2");
    assert.equal(ancreDeLaSelection(reperes, []), null);
    assert.equal(ancreDeLaSelection(reperes, ["l99"]), null);
    assert.equal(ancreDeLaSelection([{ id: "l4", ancre: null }], ["l4"]), null);
  });

  it("relit la liste renvoyée par l'API", () => {
    assert.deepEqual(blocsDuFil(["l12", "l13-17"]), ["l12", "l13-17"]);
    assert.deepEqual(blocsDuFil(undefined), []);
    assert.deepEqual(blocsDuFil("l12"), []);
    assert.deepEqual(blocsDuFil(["l12", 4]), []);
    assert.deepEqual(blocsDuFil(["pas-un-bloc"]), []);
  });
});

describe("propriétés (fast-check) : références de blocs", () => {
  const jeton = fc.oneof(
    fc.integer({ min: 1, max: 999 }).map((n) => `l${n}`),
    fc
      .tuple(fc.integer({ min: 1, max: 500 }), fc.integer({ min: 1, max: 500 }))
      .map(([a, b]) => `l${a}-${a + b}`),
    fc.constantFrom("l0", "l01", "x1", "l3-3", "l5-2", "", "  "),
  );

  it("la forme stockée se relit à l'identique", () => {
    fc.assert(
      fc.property(fc.array(jeton, { maxLength: 20 }), (jetons) => {
        const r = normaliserBlocs(jetons.join(" "));
        if (!r.ok) return;
        assert.ok(r.ids.every(blocValide));
        assert.equal(new Set(r.ids).size, r.ids.length);
        const relu = normaliserBlocs(r.stocke);
        assert.deepEqual(relu, r);
        assert.deepEqual(normaliserBlocs(r.ids), r);
      }),
    );
  });
});
