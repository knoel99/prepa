import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { hrefContributions, hrefEditerCorrige, hrefProposerCorrige, hrefSignalerErreur } from "./github.ts";

const SLUG = "ccinp_mp_physique_2026";
const DEPOT = "https://github.com/knoel99/corriges-concours";

describe("liens de contribution GitHub", () => {
  it("signale une erreur avec le formulaire erreur.yml prérempli", () => {
    assert.equal(
      hrefSignalerErreur(SLUG, "guide"),
      `${DEPOT}/issues/new?template=erreur.yml&title=%5Berreur%5D%20${SLUG}&epreuve=${SLUG}` +
        `&lien=https%3A%2F%2Fsujet-corriges.ai%2Fepreuves%2F${SLUG}&document=Corrig%C3%A9%20guid%C3%A9`,
    );
    const url = new URL(hrefSignalerErreur(SLUG, "brut"));
    assert.equal(url.searchParams.get("title"), `[erreur] ${SLUG}`);
    assert.equal(url.searchParams.get("lien"), `https://sujet-corriges.ai/epreuves/${SLUG}`);
    assert.equal(url.searchParams.get("document"), "Corrigé brut");
  });

  it("hors corrigé publié (ancienne copie, sujet, rapport), le document vaut « Autre »", () => {
    assert.equal(new URL(hrefSignalerErreur(SLUG, null)).searchParams.get("document"), "Autre");
  });

  it("propose ou réserve un corrigé avec le formulaire corrige.yml", () => {
    const url = new URL(hrefProposerCorrige(SLUG));
    assert.equal(`${url.origin}${url.pathname}`, `${DEPOT}/issues/new`);
    assert.deepEqual(Object.fromEntries(url.searchParams), {
      template: "corrige.yml",
      title: `[corrigé] ${SLUG}`,
      epreuve: SLUG,
      lien: `https://sujet-corriges.ai/epreuves/${SLUG}`,
    });
  });

  it("édite directement le fichier publié du mode", () => {
    assert.equal(
      hrefEditerCorrige(`2026/ccinp/${SLUG}`, "guide"),
      `${DEPOT}/edit/master/2026/ccinp/${SLUG}/guide.md`,
    );
    assert.equal(hrefEditerCorrige(`2026/ccinp/${SLUG}`, "brut").endsWith("/brut.md"), true);
  });

  it("cherche les contributions par slug", () => {
    assert.equal(hrefContributions(SLUG), `${DEPOT}/issues?q=${SLUG}`);
    assert.equal(hrefContributions("a b"), `${DEPOT}/issues?q=a%20b`);
  });
});
