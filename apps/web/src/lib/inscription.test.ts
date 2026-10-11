import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  AVANTAGES_COMPTE,
  HREF_CONFIDENTIALITE,
  LIBELLE_QUINZE,
  MENTION_RGPD,
  NOM_LIEN_CONFIDENTIALITE,
  ensuiteFormulaire,
  validerSaisieInscription,
} from "./inscription.ts";

describe("inscription allégée", () => {
  it("annonce trois avantages, sans promesse d'aide sans limite", () => {
    assert.equal(AVANTAGES_COMPTE.length, 3);
    const texte = AVANTAGES_COMPTE.join(" ");
    assert.match(texte, /entraîner sur des sujets générés/);
    assert.match(texte, /aide sur un corrigé/);
    assert.match(texte, /Déposer sa copie/);
    assert.equal(/illimit|sans limite/i.test(texte), false);
    assert.equal(texte.includes("ne demande pas de compte"), false);
  });

  it("résume le RGPD en une ligne, avec le lien de la politique", () => {
    assert.equal(MENTION_RGPD.includes("\n"), false);
    assert.equal(MENTION_RGPD.length < 70, true);
    assert.match(MENTION_RGPD, /Finalité/);
    assert.match(MENTION_RGPD, /Base légale/);
    assert.match(MENTION_RGPD, /6\(1\)\(b\)/);
    assert.equal(HREF_CONFIDENTIALITE, "/confidentialite");
    assert.equal(NOM_LIEN_CONFIDENTIALITE, "Politique de confidentialité");
    assert.match(LIBELLE_QUINZE, /15 ans/);
  });

  it("n'exige pas de confirmation et laisse la longueur au serveur", () => {
    assert.equal(
      validerSaisieInscription({
        email: "ada@example.com",
        password: "phrase-de-passe-solide",
        quinze: "oui",
      }),
      null,
    );
    assert.equal(
      validerSaisieInscription({
        email: "ada@example.com",
        password: "court",
        quinze: "oui",
      }),
      null,
    );
    assert.match(
      validerSaisieInscription({
        email: "ada@example.com",
        password: "phrase-de-passe-solide",
        quinze: null,
      }) ?? "",
      /15 ans/,
    );
    assert.match(
      validerSaisieInscription({ email: "  ", password: "", quinze: "oui" }) ?? "",
      /e-mail/,
    );
  });

  it("conserve le paramètre ensuite", () => {
    assert.equal(ensuiteFormulaire("/entrainement"), "/entrainement");
    assert.equal(ensuiteFormulaire("/tarifs"), "/tarifs");
    assert.equal(
      ensuiteFormulaire("/epreuves/demo_mp_maths-a_2024?doc=copie"),
      "/epreuves/demo_mp_maths-a_2024?doc=copie",
    );
    assert.equal(ensuiteFormulaire("https://example.com"), undefined);
    assert.equal(ensuiteFormulaire(""), undefined);
  });
});
