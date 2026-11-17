import assert from "node:assert/strict";
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import { describe, it } from "node:test";

import fc from "fast-check";

import { FAMILLES, banquesDeFamille, libelleBanque } from "./banques.ts";
import { banquesDuRegistre, logoBanque, sigleDe } from "./logos.ts";

const PUBLIC = new URL("../../public/", import.meta.url);
const DOSSIER = new URL("logos/", PUBLIC);

describe("registre des logos", () => {
  it("couvre chaque banque rangée dans une famille", () => {
    for (const { id } of FAMILLES) {
      for (const libelle of banquesDeFamille(id)) {
        assert.ok(logoBanque(libelle), `logo ou sigle manquant pour ${libelle}`);
      }
    }
  });

  it("chaque entrée : source, date, sigle ; fichier présent, ≤ 100 Ko", () => {
    for (const libelle of banquesDuRegistre()) {
      const logo = logoBanque(libelle);
      assert.ok(logo);
      assert.match(logo.recupere, /^\d{4}-\d{2}-\d{2}$/);
      assert.ok(logo.sigle.length > 0 && logo.sigle.length <= 5, libelle);
      if (logo.fichier === null) {
        assert.ok(logo.source.length > 10, `raison du sigle pour ${libelle}`);
        continue;
      }
      assert.match(logo.source, /^https:\/\//, libelle);
      assert.match(logo.fichier, /^\/logos\/[a-z0-9-]+\.(svg|png)$/);
      const fichier = new URL(`.${logo.fichier}`, PUBLIC);
      assert.ok(existsSync(fichier), logo.fichier);
      assert.ok(statSync(fichier).size <= 100 * 1024, `${logo.fichier} dépasse 100 Ko`);
      assert.ok(logo.largeur > 0 && logo.hauteur > 0);
    }
  });

  it("les nouvelles banques disposent de leur logo officiel", () => {
    for (const banque of ["INSP", "IEP", "ENM", "Geipi Polytech"]) {
      assert.ok(logoBanque(banque)?.fichier, banque);
    }
  });

  it("aucun fichier orphelin dans public/logos", () => {
    const servis = new Set(
      banquesDuRegistre()
        .map((libelle) => logoBanque(libelle)?.fichier)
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
