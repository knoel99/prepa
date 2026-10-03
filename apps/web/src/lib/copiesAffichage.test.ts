import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { etiquetteCopieCommentee, modeAffichageCopies, varianteOuverte } from "./copiesAffichage.ts";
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
  it("ouvre une seule variante directement et liste les autres sans en choisir", () => {
    assert.equal(modeAffichageCopies(0), "aucune");
    assert.equal(modeAffichageCopies(1), "direct");
    assert.equal(modeAffichageCopies(3), "liste");
    const trois = [{ variante: "haiku" }, { variante: "opus" }, { variante: "sonnet" }];
    assert.equal(varianteOuverte([{ variante: "opus" }], undefined), "opus");
    assert.equal(varianteOuverte(trois, undefined), null);
    assert.equal(varianteOuverte(trois, "sonnet"), "sonnet");
    assert.equal(varianteOuverte(trois, "absente"), null);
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
    assert.equal(ligne, "Copie commentée");
    assert.equal(String(ligne).includes("opus"), false);
    assert.equal(String(ligne).includes("IA"), false);
    assert.equal(String(ligne).includes("Corrigé"), false);
  });

  it("un corrigé seul reste le même lien, et une ligne vide n'en a pas", () => {
    assert.equal(etiquetteCopieCommentee(epreuve({ has_corrige: true, nb_copies: 1 })), "Copie commentée");
    assert.equal(etiquetteCopieCommentee(epreuve()), null);
  });
});
