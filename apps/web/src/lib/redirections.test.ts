import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  CLES_ANCIEN_ACCUEIL,
  REDIRECTIONS_RETRAITS,
  redirectionsAncienAccueil,
  redirectionsRetraits,
  redirectionsSlugs,
  SLUGS_RENOMMES,
} from "./redirections.ts";

describe("redirections des pages retirées", () => {
  it("envoie chaque ancienne page vers sa remplaçante, en permanent", () => {
    const table = Object.fromEntries(REDIRECTIONS_RETRAITS.map((r) => [r.source, r.destination]));
    assert.equal(table["/tarifs"], "/soutenir");
    assert.equal(table["/abonnement/:chemin*"], "/soutenir");
    assert.equal(table["/entrainement"], "/epreuves");
    assert.equal(table["/entrainement/:chemin*"], "/epreuves");
    assert.equal(table["/cgv"], "/mentions-legales");
    assert.equal(table["/compte"], "/contribuer");
    assert.equal(table["/compte/:chemin*"], "/contribuer");
    assert.ok(redirectionsRetraits().every((r) => r.permanent === true));
  });

  it("renvoie chaque ancienne fiche HEC vers sa fiche BCE, en 308, sous-chemins compris", () => {
    const regles = redirectionsSlugs();
    const table = Object.fromEntries(regles.map((r) => [r.source, r.destination]));
    assert.equal(
      table["/epreuves/hec_ecg_maths-approfondies_2025"],
      "/epreuves/bce_ecg_maths-approfondies-essec-hec_2025",
    );
    assert.equal(table["/epreuves/hec_ecg_management_2025"], "/epreuves/bce_ect_management-hec_2025");
    assert.equal(
      table["/epreuves/hec_ecg_esh_2025/:chemin*"],
      "/epreuves/bce_ecg_esh-essec-hec_2025/:chemin*",
    );
    assert.ok(regles.every((r) => r.permanent === true));
    const hec = Object.entries(SLUGS_RENOMMES).filter(([ancien]) => ancien.startsWith("hec_"));
    assert.equal(hec.length, 9);
    for (const [ancien, nouveau] of hec) {
      assert.match(ancien, /^hec_ecg_[a-z0-9-]+_2025$/);
      assert.match(nouveau, /^bce_ec[gt]_[a-z0-9-]+_2025$/);
    }
  });

  it("renvoie chaque fiche en double d'un corrigé vers la fiche du registre, même session", () => {
    const table = Object.fromEntries(redirectionsSlugs().map((r) => [r.source, r.destination]));
    assert.equal(Object.keys(SLUGS_RENOMMES).length, 9 + 25);
    assert.equal(
      table["/epreuves/ens-de-cachan_d1_droit-civil_2012"],
      "/epreuves/ens-rennes_d1_droit-civil_2012",
    );
    assert.equal(
      table["/epreuves/agro-veto_bcpst_svt-sur-documents_2016/:chemin*"],
      "/epreuves/agro-veto_bcpst_svt_2016/:chemin*",
    );
    for (const [ancien, nouveau] of Object.entries(SLUGS_RENOMMES)) {
      assert.notEqual(ancien, nouveau);
      // Une redirection ne mène jamais vers une autre ancienne adresse.
      assert.equal(SLUGS_RENOMMES[nouveau], undefined, nouveau);
      assert.equal(ancien.split("_").at(-1), nouveau.split("_").at(-1), ancien);
    }
  });
});

describe("ancien catalogue sur l'accueil", () => {
  it("renvoie / vers /epreuves dès qu'un paramètre de filtre est présent, requête recopiée", () => {
    const regles = redirectionsAncienAccueil();
    assert.deepEqual(
      regles.map((r) => r.has[0]?.key),
      [...CLES_ANCIEN_ACCUEIL],
    );
    assert.ok(regles.every((r) => r.source === "/" && r.destination === "/epreuves" && r.permanent));
  });
});
