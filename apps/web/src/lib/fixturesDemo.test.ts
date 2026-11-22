import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { lireFixtureDemo } from "./fixturesDemo.ts";

describe("fixtures de démonstration", () => {
  it("refuse un nom avec dossier ou remontée", () => {
    assert.throws(() => lireFixtureDemo("../x.md"), /Fixture refusée/);
    assert.throws(() => lireFixtureDemo("a/b.md"), /Fixture refusée/);
    assert.throws(() => lireFixtureDemo("sujet_demo_mp_maths-a_2024.pdf"), /Fixture refusée/);
  });

  it("lit un nom valide depuis apps/web", () => {
    assert.match(lireFixtureDemo("sujet_demo_mp_maths-a_2024.md"), /^# Épreuve de Mathématiques A/);
  });

  it("lève sur un fichier absent", () => {
    assert.throws(() => lireFixtureDemo("absent_demo.md"));
  });
});
