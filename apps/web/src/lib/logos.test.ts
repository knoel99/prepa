import assert from "node:assert/strict";
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import { describe, it } from "node:test";

import fc from "fast-check";

import { FAMILLES, banquesDeFamille, libelleBanque } from "./banques.ts";
import { imagesBanque, LOGOS, logoBanque, sigleDe } from "./logos.ts";

const PUBLIC = new URL("../../public/", import.meta.url);
const DOSSIER = new URL("logos/", PUBLIC);

describe("registre des logos", () => {
  it("donne à chaque banque rangée dans une famille un logo ou un sigle (repli compris)", () => {
    for (const { id } of FAMILLES) {
      for (const libelle of banquesDeFamille(id)) {
        assert.ok(imagesBanque(libelle).length > 0 || sigleDe(libelle).length > 0, libelle);
      }
    }
    // Repli : les initiales du libellé, sans entrée au registre.
    assert.equal(logoBanque("CAP"), null);
    assert.equal(sigleDe("CAP"), "CAP");
    assert.equal(sigleDe("Rédacteur territorial"), "RT");
  });

  it("chaque entrée : source, date, sigle ; fichier présent, ≤ 100 Ko", () => {
    for (const libelle of Object.keys(LOGOS)) {
      const logo = logoBanque(libelle);
      assert.ok(logo);
      assert.match(logo.recupere, /^\d{4}-\d{2}-\d{2}$/);
      assert.ok(logo.sigle.length > 0 && logo.sigle.length <= 5, libelle);
      if (logo.fichier === null) {
        assert.ok(logo.source.length > 10, `raison du sigle pour ${libelle}`);
        continue;
      }
      for (const image of imagesBanque(libelle)) {
        assert.ok(image.fichier);
        assert.match(image.source, /^https:\/\//, libelle);
        assert.match(image.recupere, /^\d{4}-\d{2}-\d{2}$/);
        assert.match(image.fichier, /^\/logos\/[a-z0-9-]+\.(svg|png)$/);
        const fichier = new URL(`.${image.fichier}`, PUBLIC);
        assert.ok(existsSync(fichier), image.fichier);
        assert.ok(statSync(fichier).size <= 100 * 1024, `${image.fichier} dépasse 100 Ko`);
        assert.ok(image.largeur > 0 && image.hauteur > 0);
      }
    }
  });

  it("les nouvelles banques disposent de leur logo officiel", () => {
    for (const banque of ["INSP", "IEP", "ENM", "Geipi Polytech", "ENS", "BEL", "ATS"]) {
      assert.ok(logoBanque(banque)?.fichier, banque);
    }
  });

  it("réserve le badge-sigle aux concours sans logo propre identifié et à la démo", () => {
    assert.deepEqual(Object.keys(LOGOS).filter((banque) => imagesBanque(banque).length === 0),
      [
        "Agrégation",
        "CAPES",
        "CRPE",
        "DNB",
        "BIA",
        "BIMer",
        "Bac général",
        "Bac technologique",
        "Bac professionnel",
        "BTS maritime",
        "CAPa",
        "ENS Louis-Lumière",
        "La Fémis",
        "ENSATT",
        "CNSMD de Paris",
        "CNSMD de Lyon",
        "Castor informatique",
        "Concours général des métiers",
        "Olympiades nationales de mathématiques",
        "Olympiades internationales de mathématiques",
        "Olympiades internationales de chimie",
        "Olympiades nationales de la chimie",
        "Olympiades nationales de géosciences",
        "CAPET",
        "CAPLP",
        "CAPEPS",
        "PsyEN",
        "Douanes",
        "DGFiP",
        "Concours général",
        "Démo",
      ]);
    assert.deepEqual(imagesBanque("ENS").map((image) => image.nom),
      ["ENS-PSL (Ulm)", "ENS de Lyon", "ENS Paris-Saclay", "ENS Rennes"]);
    assert.deepEqual(imagesBanque("BEL").map((image) => image.nom),
      ["ENS-PSL (Ulm)", "ENS de Lyon"]);
    assert.match(logoBanque("ATS")?.nom ?? "", /organisateur/);
  });

  it("aucun fichier orphelin dans public/logos", () => {
    const servis = new Set(
      Object.keys(LOGOS)
        .flatMap((libelle) => imagesBanque(libelle).map((image) => image.fichier))
        .filter(Boolean),
    );
    for (const nom of readdirSync(DOSSIER)) {
      assert.ok(servis.has(`/logos/${nom}`), `${nom} n'est pas dans le registre`);
    }
  });

  it("les SVG sont nettoyés : ni script, ni on*=, ni référence externe", () => {
    for (const nom of readdirSync(DOSSIER).filter((n) => n.endsWith(".svg"))) {
      const texte = readFileSync(new URL(nom, DOSSIER), "utf8");
      assert.ok(!/<script/i.test(texte), `${nom} : script`);
      assert.ok(!/<foreignObject/i.test(texte), `${nom} : foreignObject`);
      assert.ok(!/\son[a-z]+\s*=/i.test(texte), `${nom} : attribut on*`);
      for (const [, valeur] of texte.matchAll(/href\s*=\s*"([^"]*)"/gi)) {
        assert.ok(
          valeur.startsWith("#") || /^data:image\/(png|jpeg|gif);base64,/.test(valeur),
          `${nom} : référence ${valeur.slice(0, 40)}`,
        );
      }
      for (const [, cible] of texte.matchAll(/url\(\s*['"]?([^)'"]*)/gi)) {
        assert.ok(cible.startsWith("#"), `${nom} : url(${cible})`);
      }
    }
  });

  it("toutes les graphies d'une banque mènent au même logo", () => {
    assert.equal(logoBanque("x"), logoBanque("X-ENS"));
    assert.equal(logoBanque("centrale-supelec"), logoBanque("Centrale-Supélec"));
  });

  it("propriété : le sigle de repli est court et non vide", () => {
    fc.assert(
      fc.property(fc.string({ minLength: 1, maxLength: 40 }).filter((s) => /\p{L}/u.test(s)), (nom) => {
        const sigle = sigleDe(nom);
        assert.ok(sigle.length >= 1 && sigle.length <= 5, `${nom} → ${sigle}`);
        if (!logoBanque(nom)) assert.equal(sigle, sigle.toLocaleUpperCase("fr"));
        assert.ok(libelleBanque(nom).length > 0);
      }),
    );
  });
});
