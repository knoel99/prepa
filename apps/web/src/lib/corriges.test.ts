import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  USAGE_MODE_CORRIGE,
  aDesCorrigesPublies,
  copiesOrigine,
  corrigesPublies,
  exportsCorrige,
  hrefModeCorrige,
  modeCorrige,
} from "./corriges.ts";
import { adresseDuDocument, ongletActif, ongletDisponible } from "./onglets.ts";
import { dispoListe } from "./seo.ts";
import type { CopieDetail, EpreuveDetail, EpreuveList, NatureCopie } from "./types.ts";

function copie(id: number, nature: NatureCopie = "copie", avec_rapport_jury = false, aTexte = true): CopieDetail {
  return {
    id,
    type: nature !== "copie" || avec_rapport_jury ? "corrigé" : "copie IA",
    nature,
    avec_rapport_jury,
    provider: "p",
    model: "m",
    published: true,
    cout_usd: null,
    a_texte: aTexte,
  };
}

describe("corrigés publiés", () => {
  it("sépare copies d'origine et corrigés", () => {
    const copies = [copie(1), copie(2, "corrige_brut"), copie(3, "corrige_guide"), copie(4, "copie", true)];
    assert.deepEqual(copiesOrigine(copies).map((c) => c.id), [1, 4]);
    const { brut, guide } = corrigesPublies(copies);
    assert.equal(brut?.id, 2);
    assert.equal(guide?.id, 3);
  });

  it("repli : une ancienne copie avec rapport du jury tient le rôle du brut", () => {
    const { brut, guide } = corrigesPublies([copie(1, "copie", true), copie(3, "corrige_guide")]);
    assert.equal(brut?.id, 1);
    assert.equal(guide?.id, 3);
    // Sans guidé, pas de repli : l'épreuve garde l'affichage historique.
    assert.equal(corrigesPublies([copie(1, "copie", true)]).brut, null);
    assert.equal(aDesCorrigesPublies([copie(1, "copie", true)]), false);
  });

  it("mode : brut par défaut, un mode absent bascule sur l'autre", () => {
    assert.equal(modeCorrige(undefined, { brut: 1, guide: 1 }), "brut");
    assert.equal(modeCorrige("guide", { brut: 1, guide: 1 }), "guide");
    assert.equal(modeCorrige("brut", { brut: null, guide: 1 }), "guide");
    assert.equal(modeCorrige("guide", { brut: 1, guide: null }), "brut");
    assert.equal(modeCorrige("n'importe", { brut: 1, guide: 1 }), "brut");
    assert.equal(modeCorrige(undefined, { brut: null, guide: null }), null);
    assert.equal(hrefModeCorrige("s", "guide"), "/epreuves/s?doc=corrige&mode=guide");
  });

  it("onglets : corrigés publiés, un seul onglet Corrigé IA, sans doublon Copie IA", () => {
    const dispo = ongletDisponible(epreuve([copie(1, "copie", true), copie(2, "corrige_brut")]));
    assert.equal(dispo.corrige, true);
    assert.equal(dispo.copie, false, "l'ancienne copie d'origine n'a plus d'onglet");
    assert.equal(ongletActif(undefined, dispo), "corrige");
    assert.equal(ongletActif("copie", dispo), "corrige", "?doc=copie retombe sur le corrigé");
    const seul = ongletDisponible(epreuve([copie(2, "corrige_guide")]));
    assert.equal(seul.copie, false);
  });

  it("onglets : sans corrigé publié, les anciennes copies passent par leurs variantes", () => {
    const sans = epreuve([copie(1, "copie", true)], { sujet_url: null, has_sujet_markdown: false });
    assert.deepEqual(ongletDisponible(sans), { sujet: false, rapport: false, corrige: false, copie: false });
    const avec = epreuve([copie(1, "copie", true)], {
      sujet_url: null,
      has_sujet_markdown: false,
      copies_commentees: [{ variante: "p", cle_md: "copies/x/mp/a/2024/p.md", cle_pdf: null }],
    });
    assert.deepEqual(ongletDisponible(avec), { sujet: false, rapport: false, corrige: true, copie: true });
    assert.equal(ongletActif(undefined, ongletDisponible(avec)), "corrige");
  });

  it("liste : corrigés publiés, pas d'onglet Copie IA", () => {
    const ligne = {
      slug: "s",
      sujet_url: null,
      rapport_url: null,
      has_sujet_markdown: false,
      has_rapport_markdown: false,
      has_sujet_pdf: false,
      has_rapport_pdf: false,
      has_copie_markdown: false,
      has_copie_pdf: false,
      copies_commentees: [],
      has_corrige: true,
      has_corrige_brut: true,
      has_corrige_guide: true,
      nb_copies: 1,
    } as unknown as EpreuveList;
    assert.deepEqual(dispoListe(ligne), { sujet: false, rapport: false, corrige: true, copie: false });
  });
});

function epreuve(copies: CopieDetail[], extra: Partial<EpreuveDetail> = {}): EpreuveDetail {
  return {
    slug: "s",
    concours: "X",
    filiere: "MP",
    matiere: "Maths A",
    annee: 2024,
    has_sujet: true,
    has_rapport: false,
    has_sujet_markdown: true,
    has_rapport_markdown: false,
    has_sujet_pdf: false,
    has_rapport_pdf: false,
    has_copie_markdown: true,
    has_copie_pdf: false,
    copies_commentees: [],
    nb_copies: copies.length,
    has_corrige: false,
    has_corrige_brut: false,
    has_corrige_guide: false,
    has_corrige_brut_pdf: false,
    has_corrige_brut_tex: false,
    has_corrige_guide_pdf: false,
    has_corrige_guide_tex: false,
    has_sujet_tex: false,
    sujet_url: "https://exemple.test/sujet",
    rapport_url: null,
    copies,
    historique_corrige: null,
    cle_sujet_pdf: "annales/x/mp/maths-a/2024/sujet.pdf",
    cle_rapport_pdf: "annales/x/mp/maths-a/2024/rapport.pdf",
    ...extra,
  };
}

describe("adresse du corps affiché", () => {
  it("ne charge que l'onglet ouvert", () => {
    const publies = epreuve([copie(1, "corrige_brut"), copie(2, "corrige_guide"), copie(3, "copie", true)]);
    assert.deepEqual(adresseDuDocument(publies, "sujet", undefined, undefined), {
      sorte: "fichier",
      role: "sujet",
    });
    assert.deepEqual(adresseDuDocument(publies, "corrige", undefined, undefined), {
      sorte: "mode",
      mode: "brut",
    });
    assert.deepEqual(adresseDuDocument(publies, "corrige", "guide", undefined), {
      sorte: "mode",
      mode: "guide",
    });
    const repli = epreuve([copie(4, "copie", true), copie(5, "corrige_guide")]);
    assert.deepEqual(adresseDuDocument(repli, "corrige", undefined, undefined), {
      sorte: "mode",
      mode: "brut",
    });
    // Ancienne copie sans variante enregistrée : rien à lire.
    assert.equal(adresseDuDocument(epreuve([copie(7), copie(8)]), "copie", undefined, "8"), null);
    const variante = epreuve([], {
      copies_commentees: [{ variante: "opus", cle_md: "copies/opus.md", cle_pdf: null }],
    });
    assert.deepEqual(adresseDuDocument(variante, "copie", undefined, undefined), {
      sorte: "variante",
      cle: "copies/opus.md",
    });
    assert.equal(adresseDuDocument(publies, null, undefined, undefined), null);
  });
});

describe("phrase d'usage des deux corrigés", () => {
  it("garde les textes de la bascule, partagés avec l'accueil", () => {
    assert.deepEqual(USAGE_MODE_CORRIGE, {
      brut: "Réponses complètes dans la numérotation du sujet : pour vérifier et s'autocorriger.",
      guide:
        "Cherchez d'abord seul. En cas de blocage, ouvrez une indication, réessayez, puis seulement la solution.",
    });
  });
});

describe("exports PDF et LaTeX du corrigé", () => {
  it("liens du mode affiché, seulement s'ils existent", () => {
    const dispo = {
      has_corrige_brut_pdf: true,
      has_corrige_brut_tex: true,
      has_corrige_guide_pdf: true,
      has_corrige_guide_tex: false,
    };
    assert.deepEqual(exportsCorrige("ccinp_mp_physique_2026", "brut", dispo), {
      pdf: {
        href: "/api/catalog/documents/corriges/ccinp_mp_physique_2026/brut.pdf",
        label: "Ouvrir le PDF du corrigé brut",
      },
      latex: {
        href: "/api/catalog/documents/corriges/ccinp_mp_physique_2026/brut.tex",
        label: "Ouvrir la source LaTeX du corrigé brut",
      },
    });
    const guide = exportsCorrige("s", "guide", dispo);
    assert.equal(guide.pdf?.href, "/api/catalog/documents/corriges/s/guide.pdf");
    assert.equal(guide.latex, null);
  });

  it("rien de publié : aucun lien", () => {
    const rien = {
      has_corrige_brut_pdf: false,
      has_corrige_brut_tex: false,
      has_corrige_guide_pdf: false,
      has_corrige_guide_tex: false,
    };
    assert.deepEqual(exportsCorrige("s", "guide", rien), { pdf: null, latex: null });
  });
});
