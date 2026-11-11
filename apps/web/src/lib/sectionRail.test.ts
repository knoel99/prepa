import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { ariaCourant, sectionRail } from "./sectionRail.ts";

describe("section active du rail", () => {
  it("le catalogue est /epreuves, pas l'accueil", () => {
    assert.equal(sectionRail("/"), null);
    assert.equal(sectionRail("/epreuves"), "catalogue");
    assert.equal(sectionRail("/epreuves/x-ens_mp_maths-a_2024"), "catalogue");
  });

  it("les pages du compte restent dans le compte", () => {
    assert.equal(sectionRail("/compte"), "compte");
    assert.equal(sectionRail("/compte/verification"), "compte");
    assert.equal(sectionRail("/compte/connexion"), "connexion");
    assert.equal(sectionRail("/compte/inscription"), "inscription");
  });

  it("méthode, contribuer et soutenir sont leurs propres sections", () => {
    assert.equal(sectionRail("/methode"), "methode");
    assert.equal(sectionRail("/contribuer"), "contribuer");
    assert.equal(sectionRail("/soutenir"), "soutenir");
    assert.equal(ariaCourant("/soutenir", "/soutenir", "soutenir"), "page");
  });

  it("un préfixe homonyme ne compte pas", () => {
    assert.equal(sectionRail("/epreuvesx"), null);
    assert.equal(sectionRail("/methodes"), null);
    assert.equal(sectionRail("/soutenirs"), null);
  });

  it("page exacte puis section", () => {
    assert.equal(ariaCourant("/epreuves", "/epreuves", "catalogue"), "page");
    assert.equal(ariaCourant("/epreuves/a", "/epreuves", "catalogue"), "true");
    assert.equal(ariaCourant("/", "/epreuves", "catalogue"), undefined);
    assert.equal(ariaCourant("/methode", "/epreuves", "catalogue"), undefined);
  });
});
