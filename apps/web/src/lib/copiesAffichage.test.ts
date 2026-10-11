import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  corrigeOuvert,
  corrigeParDefaut,
  etiquetteCopieCommentee,
  hrefCorrige,
  libelleCorrige,
  modeAffichageCopies,
} from "./copiesAffichage.ts";
import type { EpreuveList } from "./types.ts";

function epreuve(partiel: Partial<EpreuveList> = {}): EpreuveList {
  return {
    slug: "x-ens_mp_maths-a_2022",
    concours: "X-ENS",
    filiere: "MP",
    matiere: "Maths A",
    annee: 2022,
    has_sujet: false,
    has_rapport: false,
    has_sujet_markdown: false,
    has_rapport_markdown: false,
    has_sujet_pdf: false,
    has_rapport_pdf: false,
    has_copie_markdown: false,
    has_copie_pdf: false,
    copies_commentees: [],
    nb_copies: 0,
    has_corrige: false,
    sujet_url: null,
    rapport_url: null,
    ...partiel,
  };
}

describe("affichage des copies commentées", () => {
  it("un seul fichier s'ouvre sans sélecteur ; plusieurs : sélecteur", () => {
    assert.equal(modeAffichageCopies(0), "aucune");
    assert.equal(modeAffichageCopies(1), "direct");
    assert.equal(modeAffichageCopies(3), "liste");
  });

  it("?corrige=<stem> ouvre ce corrigé ; sinon le premier, jamais aucun", () => {
    const trois = [{ variante: "haiku" }, { variante: "opus" }, { variante: "sonnet" }];
    assert.equal(corrigeOuvert([{ variante: "opus" }], undefined), "opus");
    assert.equal(corrigeOuvert(trois, undefined), "haiku");
    assert.equal(corrigeOuvert(trois, "sonnet"), "sonnet");
    assert.equal(corrigeOuvert(trois, "absente"), "haiku");
    assert.equal(corrigeOuvert([], "opus"), null);
  });

  it("par défaut, le plus récent quand les noms portent une date", () => {
    assert.equal(
      corrigeParDefaut([{ variante: "claude-2026-03-01" }, { variante: "claude-20261005" }, { variante: "opus" }]),
      "claude-20261005",
    );
    assert.equal(corrigeParDefaut([{ variante: "opus" }, { variante: "sonnet-2025-12-31" }]), "sonnet-2025-12-31");
    // Pas de date : ordre de l'API.
    assert.equal(corrigeParDefaut([{ variante: "claude-code" }, { variante: "opus" }]), "claude-code");
    // `maths-1`, `v2` : pas des dates.
    assert.equal(corrigeParDefaut([{ variante: "a" }, { variante: "maths-1" }, { variante: "v2" }]), "a");
  });

  it("l'adresse d'un corrigé garde doc=copie", () => {
    assert.equal(hrefCorrige("x_mp_maths-b_2026", "opus"), "/epreuves/x_mp_maths-b_2026?doc=copie&corrige=opus");
    assert.equal(hrefCorrige("s", "a b/c"), "/epreuves/s?doc=copie&corrige=a%20b%2Fc");
  });

  it("ne montre ni la source ni l'auteur dans le sélecteur", () => {
    assert.equal(libelleCorrige("", 0, 2), "Corrigé 1");
    assert.equal(libelleCorrige("opus", 1, 3, ["opus", "claude-opus-4-8"]), "Corrigé 2");
    assert.equal(libelleCorrige("opus-latex", 0, 2, ["opus"]), "Corrigé 1");
    assert.equal(libelleCorrige("copie IA", 0, 1), "Corrigé");
    assert.equal(libelleCorrige("cours", 0, 2, ["opus"]), "cours");
  });

  it("le catalogue ne pose qu'un lien, sans nommer une variante officielle", () => {
    const ligne = etiquetteCopieCommentee(
      epreuve({
        has_copie_markdown: true,
        nb_copies: 3,
        copies_commentees: [
          { variante: "haiku", cle_md: "copies/x-ens/mp/maths-a/2022/haiku.md", cle_pdf: null },
          { variante: "opus", cle_md: "copies/x-ens/mp/maths-a/2022/opus.md", cle_pdf: null },
          { variante: "sonnet", cle_md: "copies/x-ens/mp/maths-a/2022/sonnet.md", cle_pdf: null },
        ],
      }),
    );
    assert.equal(ligne, "Corrigés");
    assert.equal(String(ligne).includes("opus"), false);
    assert.equal(String(ligne).includes("IA"), false);
  });

  it("un corrigé seul reste le même lien, et une ligne vide n'en a pas", () => {
    assert.equal(etiquetteCopieCommentee(epreuve({ has_corrige: true, nb_copies: 1 })), "Corrigés");
    assert.equal(etiquetteCopieCommentee(epreuve()), null);
  });
});
