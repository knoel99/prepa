import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import {
  DETAIL_APPEL,
  ETAPES_ACCUEIL,
  HREF_CATALOGUE,
  HREF_FORFAITS,
  HREF_INSCRIPTION,
  LIBELLE_CATALOGUE,
  LIBELLE_CTA,
  LIBELLE_FORFAITS,
  LIENS_NAV,
  POINTS_ACCUEIL,
  QUESTIONS_ACCUEIL,
  TITRE_ACCUEIL,
  apercuEpreuves,
  sousTitreAccueil,
} from "./accueil.ts";
import { DESCRIPTION_CATALOGUE, DESCRIPTION_SITE } from "./seo.ts";

const INTERDIT = /illimit|claude|opus|sonnet|haiku|gpt|gemini|mistral|llama|openai/i;

function textesPublics(): string {
  return [
    TITRE_ACCUEIL,
    LIBELLE_CTA,
    LIBELLE_FORFAITS,
    LIBELLE_CATALOGUE,
    DETAIL_APPEL,
    DESCRIPTION_SITE,
    DESCRIPTION_CATALOGUE,
    ...POINTS_ACCUEIL.flatMap((point) => [point.titre, point.detail]),
    ...ETAPES_ACCUEIL.flatMap((etape) => [etape.titre, etape.detail]),
    ...QUESTIONS_ACCUEIL.flatMap((question) => [question.question, question.reponse]),
  ].join("\n");
}

describe("accroche de l'accueil", () => {
  it("prend le nombre d'épreuves en argument, sans effectif en dur", () => {
    assert.equal(
      sousTitreAccueil(176),
      "176 épreuves avec rapports de jury, copies commentées et corrigés, pour savoir ce que le jury attend.",
    );
    assert.equal(
      sousTitreAccueil(12),
      "12 épreuves avec rapports de jury, copies commentées et corrigés, pour savoir ce que le jury attend.",
    );
    assert.equal(
      sousTitreAccueil(1),
      "1 épreuve avec rapports de jury, copies commentées et corrigés, pour savoir ce que le jury attend.",
    );
    assert.equal(sousTitreAccueil(0), null);
    assert.equal(sousTitreAccueil(-3), null);
    assert.equal(sousTitreAccueil(1.5), null);
    assert.equal(TITRE_ACCUEIL, "Travaillez les vrais sujets de concours, copie à l'appui.");
    assert.doesNotMatch(textesPublics(), /\b176\b/);
  });

  it("envoie vers l'inscription, les forfaits et le catalogue", () => {
    assert.equal(LIBELLE_CTA, "Commencer gratuitement");
    assert.equal(HREF_INSCRIPTION, "/compte/inscription");
    assert.equal(LIBELLE_FORFAITS, "Voir les forfaits");
    assert.equal(HREF_FORFAITS, "/tarifs");
    assert.equal(LIBELLE_CATALOGUE, "Voir tous les sujets et corrigés");
    assert.equal(HREF_CATALOGUE, "/epreuves");
    assert.deepEqual(
      LIENS_NAV.map((lien) => lien.href),
      ["/epreuves", "/entrainement", "/tarifs"],
    );
  });

  it("donne trois bénéfices, trois étapes, et quatre à cinq questions factuelles", () => {
    assert.equal(POINTS_ACCUEIL.length, 3);
    assert.deepEqual(
      ETAPES_ACCUEIL.map((etape) => etape.titre),
      ["Choisir un sujet", "Rédiger", "Comparer à une belle copie"],
    );
    assert.ok(QUESTIONS_ACCUEIL.length >= 4 && QUESTIONS_ACCUEIL.length <= 5);
    assert.doesNotMatch(textesPublics(), INTERDIT);
    assert.doesNotMatch(textesPublics(), /Lecture seule/);
  });
});

describe("aperçu du catalogue", () => {
  it("reste dans les épreuves reçues et préfère les épreuves réelles", () => {
    const stock = [
      { slug: "demo", concours: "Démo", annee: 2026, matiere: "Maths" },
      { slug: "ancien", concours: "X-ENS", annee: 2020, matiere: "Maths A" },
      { slug: "recent", concours: "Centrale", annee: 2024, matiere: "Physique" },
    ];
    const vu = apercuEpreuves(stock, 2);
    assert.deepEqual(
      vu.map((ep) => ep.slug),
      ["recent", "ancien"],
    );
    assert.equal(apercuEpreuves(stock, 0).length, 0);
    assert.deepEqual(
      apercuEpreuves([{ slug: "demo", concours: "Démo", annee: 2024, matiere: "Maths" }]).map(
        (ep) => ep.slug,
      ),
      ["demo"],
    );
  });
});

describe("pages", () => {
  it("l'accueil lit le count de l'API et le catalogue suit les pages", () => {
    const accueil = readFileSync(new URL("../app/page.tsx", import.meta.url), "utf8");
    const catalogue = readFileSync(new URL("../app/epreuves/page.tsx", import.meta.url), "utf8");
    assert.match(accueil, /listerEpreuves\(/);
    assert.match(accueil, /page\.count/);
    assert.match(accueil, /sousTitreAccueil\(nombre\)/);
    assert.match(accueil, /pageTarifs\(/);
    assert.doesNotMatch(accueil, /listerCatalogueComplet/);
    assert.doesNotMatch(accueil, /Lecture seule/);
    assert.doesNotMatch(accueil, /\b176\b/);
    assert.doesNotMatch(accueil, /["'`]N épreuves/);
    assert.doesNotMatch(accueil, /sousTitreAccueil\(\s*["'`]N["'`]\s*\)/);
    assert.match(catalogue, /listerCatalogueComplet/);
    assert.match(catalogue, /canonical: "\/epreuves"/);
    assert.doesNotMatch(catalogue, /const PAGE_SIZE/);
    const barre = readFileSync(new URL("../components/BarreNavigation.tsx", import.meta.url), "utf8");
    assert.match(barre, /LIBELLE_CTA/);
    assert.match(barre, /entete__burger/);
    assert.match(barre, /Se déconnecter/);
    assert.match(barre, /href=\{HREF_COMPTE\}/);
  });
});
