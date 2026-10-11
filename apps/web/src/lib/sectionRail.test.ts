import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { ariaCourant, sectionRail } from "./sectionRail.ts";

describe("section active du rail", () => {
  it("le catalogue est /epreuves, pas l'accueil", () => {
    assert.equal(sectionRail("/"), null);
    assert.equal(sectionRail("/epreuves"), "catalogue");
    assert.equal(sectionRail("/epreuves/x-ens_mp_maths-a_2024"), "catalogue");
  });

  it("les dépôts restent dans le compte", () => {
    assert.equal(sectionRail("/compte/depots/nouveau"), "compte");
    assert.equal(sectionRail("/compte"), "compte");
    assert.equal(sectionRail("/compte/verification"), "compte");
    assert.equal(sectionRail("/compte/connexion"), "connexion");
  });

  it("un préfixe homonyme ne compte pas", () => {
    assert.equal(sectionRail("/entrainements"), null);
    assert.equal(sectionRail("/epreuvesx"), null);
    assert.equal(sectionRail("/tarification"), null);
  });

  it("la page des tarifs est sa propre section", () => {
    assert.equal(sectionRail("/tarifs"), "tarifs");
    assert.equal(ariaCourant("/tarifs", "/tarifs", "tarifs"), "page");
  });

  it("page exacte puis section", () => {
    assert.equal(ariaCourant("/epreuves", "/epreuves", "catalogue"), "page");
    assert.equal(ariaCourant("/epreuves/a", "/epreuves", "catalogue"), "true");
    assert.equal(ariaCourant("/", "/epreuves", "catalogue"), undefined);
    assert.equal(ariaCourant("/entrainement", "/epreuves", "catalogue"), undefined);
  });
});
