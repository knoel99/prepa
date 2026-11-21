import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import {
  BADGE_IA_NON_VERIFIE,
  badgeVariante,
  dateVerification,
  hrefSignalerErreur,
  texteBadgeIa,
  type ProvenanceCorrige,
} from "./badgeCorrige.ts";

const IA: ProvenanceCorrige = {
  avec_rapport_jury: true,
  provider: "opus",
  model: "claude-opus-4-8",
  validation: { validee_le: "2026-10-05T12:00:00Z" },
};

describe("badge rédigé par IA", () => {
  it("donne la date déjà en base, sans nommer la source ni l'auteur", () => {
    const texte = texteBadgeIa(IA);
    assert.equal(texte, "Rédigé par IA, vérifié le 5 octobre 2026");
    assert.equal(texte?.includes(IA.provider), false);
    assert.equal(texte?.includes(IA.model), false);
    assert.equal(dateVerification("  "), null);
    assert.equal(dateVerification("pas une date"), null);
  });

  it("dit non vérifié quand la date manque ou est illisible", () => {
    assert.equal(BADGE_IA_NON_VERIFIE, "Rédigé par IA, non vérifié");
    assert.equal(texteBadgeIa({ ...IA, validation: null }), BADGE_IA_NON_VERIFIE);
    assert.equal(texteBadgeIa({ ...IA, validation: undefined }), "Rédigé par IA, non vérifié");
    assert.equal(
      texteBadgeIa({ ...IA, validation: { validee_le: "   " } }),
      "Rédigé par IA, non vérifié",
    );
    assert.equal(
      texteBadgeIa({ ...IA, validation: { validee_le: "demain" } }),
      "Rédigé par IA, non vérifié",
    );
  });

  it("ne badge pas une copie qui n'est pas un corrigé", () => {
    assert.equal(texteBadgeIa({ ...IA, avec_rapport_jury: false }), null);
  });

  it("ne badge pas un corrigé humain", () => {
    assert.equal(texteBadgeIa({ ...IA, provider: "", model: "" }), null);
    assert.equal(texteBadgeIa({ ...IA, provider: "   ", model: IA.model }), null);
    assert.equal(texteBadgeIa({ ...IA, provider: IA.provider, model: "" }), null);
  });

  it("ne déduit pas le badge d'un fichier sans source correspondante", () => {
    assert.equal(badgeVariante("opus", [IA]), "Rédigé par IA, vérifié le 5 octobre 2026");
    assert.equal(badgeVariante("cours", [IA]), null);
    assert.equal(badgeVariante("opus", [{ ...IA, avec_rapport_jury: false }]), null);
    assert.equal(badgeVariante(undefined, [IA]), null);
    const texte = badgeVariante("opus", [IA]);
    assert.equal(texte?.includes("opus"), false);
    assert.equal(texte?.includes("claude"), false);
  });

  it("ouvre le fil de discussion déjà prévu sur la fiche", () => {
    assert.equal(
      hrefSignalerErreur("x-ens_mp_maths-a_2024"),
      "/epreuves/x-ens_mp_maths-a_2024?doc=discussions#nouveau-fil",
    );
    assert.equal(hrefSignalerErreur("x-ens_mp_maths-a_2024").startsWith("mailto:"), false);
  });
});

describe("lecture mobile du corrigé", () => {
  it("reflue le texte et conserve les formats dans un menu à toutes les largeurs", () => {
    const css = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");
    assert.match(
      css,
      /@media \(max-width: 639\.98px\) \{[^}]*\.document-corrige \.copie-prose p\.bloc:not\(\.document__titre\) \{[^}]*display: inline;/,
    );
    const panneau = readFileSync(new URL("../components/DocumentPanneau.tsx", import.meta.url), "utf8");
    assert.match(panneau, /<MenuOutils libelle="Formats">/);
  });

  it("affiche la révision publiée sans utiliser le modèle de génération", () => {
    const panneau = readFileSync(new URL("../components/DocumentPanneau.tsx", import.meta.url), "utf8");
    const onglets = readFileSync(new URL("../components/EpreuveTabs.tsx", import.meta.url), "utf8");
    assert.equal(panneau.includes("provider"), false);
    assert.match(panneau, /historique\.modele/);
    assert.match(panneau, /Historique sur GitHub/);
    assert.equal(onglets.includes("libelleCorrige(copie.provider"), false);
    assert.match(onglets, /texteBadgeIa\(/);
    assert.match(onglets, /hrefSignalerErreur\(/);
  });
});
