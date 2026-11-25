import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { MARQUE } from "./marque.ts";
import {
  DESCRIPTION_CATALOGUE,
  DESCRIPTION_SITE,
  IMAGE_ACCUEIL_META,
  cheminsSitemap,
  descriptionEpreuve,
  donneesFilAriane,
  donneesRessource,
  metaPage,
  referencementEpreuve,
  titreEpreuve,
  titreVueEpreuve,
  vueFiche,
} from "./seo.ts";

describe("titre d'une fiche", () => {
  it("distingue les concours de Polytechnique et des ENS en 2010", () => {
    const session = { filiere_libelle: "MP", matiere_libelle: "Informatique", annee: 2010 };
    assert.equal(titreEpreuve({ ...session, concours: "X" }), "École polytechnique MP Informatique 2010");
    assert.equal(titreEpreuve({ ...session, concours: "ENS" }), "ENS MP Informatique 2010");
  });

  it("reprend les libellés de l'API, banque comprise", () => {
    assert.equal(
      titreEpreuve({ concours: "x", filiere_libelle: "MP", matiere_libelle: "Maths B", annee: 2023 }),
      "X-ENS MP Maths B 2023",
    );
  });
});

describe("fil d'Ariane schema.org", () => {
  it("numérote chaque niveau et donne des adresses absolues", () => {
    const donnees = donneesFilAriane([
      { nom: "Annales corrigées", chemin: "/epreuves" },
      { nom: "Ingénieurs", chemin: "/epreuves?famille=ingenieurs" },
      { nom: "Maths A 2024", chemin: "/epreuves/demo" },
    ]);
    assert.deepEqual(
      donnees.itemListElement.map((n) => [n.position, n.name, n.item]),
      [
        [1, "Annales corrigées", "https://sujet-corriges.ai/epreuves"],
        [2, "Ingénieurs", "https://sujet-corriges.ai/epreuves?famille=ingenieurs"],
        [3, "Maths A 2024", "https://sujet-corriges.ai/epreuves/demo"],
      ],
    );
  });
});

describe("balises de partage", () => {
  it("donne à une fiche son adresse, pas celle de l'accueil", () => {
    const meta = metaPage({
      titre: "Agro-Véto BCPST Anglais 2026",
      description:
        "Agro-Véto BCPST Anglais 2026. Énoncé, rapport de jury et documents du catalogue.",
      canonical: "/epreuves/agro-veto_bcpst_anglais_2026",
    });
    assert.equal(
      meta.alternates?.canonical,
      "https://sujet-corriges.ai/epreuves/agro-veto_bcpst_anglais_2026",
    );
    assert.equal(meta.openGraph?.url, "https://sujet-corriges.ai/epreuves/agro-veto_bcpst_anglais_2026");
    assert.equal(meta.openGraph?.title, "Agro-Véto BCPST Anglais 2026");
    assert.equal(
      meta.openGraph?.description,
      "Agro-Véto BCPST Anglais 2026. Énoncé, rapport de jury et documents du catalogue.",
    );
    assert.deepEqual(meta.twitter, {
      card: "summary_large_image",
      title: "Agro-Véto BCPST Anglais 2026",
      description:
        "Agro-Véto BCPST Anglais 2026. Énoncé, rapport de jury et documents du catalogue.",
    });
    assert.equal(meta.openGraph?.images, undefined);
  });

  it("pose l'image statique 1200×630 sur l'accueil", () => {
    const meta = metaPage({
      titre: MARQUE,
      titreAbsolu: true,
      description: DESCRIPTION_SITE,
      canonical: "/",
      image: IMAGE_ACCUEIL_META,
    });
    assert.equal(meta.openGraph?.url, "https://sujet-corriges.ai/");
    assert.deepEqual(meta.openGraph?.images, [IMAGE_ACCUEIL_META]);
    assert.deepEqual(meta.twitter?.images, [IMAGE_ACCUEIL_META]);
    assert.equal(IMAGE_ACCUEIL_META.width, 1200);
    assert.equal(IMAGE_ACCUEIL_META.height, 630);
    assert.doesNotMatch(DESCRIPTION_SITE, /Lecture seule/);
    assert.doesNotMatch(DESCRIPTION_CATALOGUE, /Lecture seule/);
    assert.match(DESCRIPTION_SITE, /rapports du jury/);
    assert.match(DESCRIPTION_SITE, /rédigés par IA/);
  });

  it("nomme le site dans le titre de partage de la page Soutenir", () => {
    const meta = metaPage({
      titre: "Soutenir",
      titrePartage: `Soutenir · ${MARQUE}`,
      description: "Dons.",
      canonical: "/soutenir",
    });
    assert.equal(meta.title, "Soutenir");
    assert.equal(meta.openGraph?.title, `Soutenir · ${MARQUE}`);
    assert.equal(meta.twitter?.title, `Soutenir · ${MARQUE}`);
  });
});

describe("adresses indexables d'une fiche", () => {
  const tout = { sujet: true, rapport: true, corrige: true, copie: false };
  const publies = { brut: {}, guide: {} };

  it("indexe le corrigé par défaut sous l'adresse nue", () => {
    const ref = referencementEpreuve("x_mp_a_2024", undefined, tout, { demande: undefined, publies });
    assert.deepEqual(ref, { noindex: false, canonical: "/epreuves/x_mp_a_2024", actif: "corrige" });
    const brut = referencementEpreuve("x_mp_a_2024", "corrige", tout, { demande: "brut", publies });
    assert.equal(brut.canonical, "/epreuves/x_mp_a_2024");
  });

  it("donne au corrigé guidé, au sujet et au rapport leur propre adresse", () => {
    const guide = referencementEpreuve("s", "corrige", tout, { demande: "guide", publies });
    assert.deepEqual(guide, { noindex: false, canonical: "/epreuves/s?doc=corrige&mode=guide", actif: "corrige" });
    assert.equal(referencementEpreuve("s", "sujet", tout).canonical, "/epreuves/s?doc=sujet");
    assert.equal(referencementEpreuve("s", "rapport", tout).canonical, "/epreuves/s?doc=rapport");
  });

  it("sans corrigé brut, le guidé est la vue nue", () => {
    const ref = referencementEpreuve("s", undefined, tout, { demande: undefined, publies: { brut: null, guide: {} } });
    assert.equal(ref.canonical, "/epreuves/s");
  });

  it("garde hors index une fiche sans document", () => {
    const vide = { sujet: false, rapport: false, corrige: false, copie: false };
    assert.equal(referencementEpreuve("s", undefined, vide).noindex, true);
  });

  it("liste l'adresse nue et le guidé dans le plan du site", () => {
    const f = { slug: "s", sujet: true, rapport: false, corrige_brut: true, corrige_guide: true, copie_ia: false };
    assert.deepEqual(cheminsSitemap(f), ["/epreuves/s", "/epreuves/s?doc=corrige&mode=guide"]);
    assert.deepEqual(cheminsSitemap({ ...f, corrige_brut: false }), ["/epreuves/s"]);
    assert.deepEqual(cheminsSitemap({ ...f, sujet: false, corrige_brut: false, corrige_guide: false }), []);
  });
});

describe("titre et données d'une vue", () => {
  const ep = { concours: "CCINP", filiere_libelle: "MP", matiere_libelle: "Maths 1", annee: 2025 };

  it("nomme ce que la vue donne à lire", () => {
    assert.equal(titreVueEpreuve(ep, vueFiche("corrige", "brut")), "Corrigé CCINP MP Maths 1 2025");
    assert.equal(titreVueEpreuve(ep, vueFiche("corrige", "guide")), "Corrigé guidé CCINP MP Maths 1 2025");
    assert.equal(titreVueEpreuve(ep, "rapport"), "Rapport du jury CCINP MP Maths 1 2025");
    assert.match(descriptionEpreuve(ep, "corrige"), /rédigé par IA/);
  });

  it("décrit la fiche en LearningResource avec ses sources officielles", () => {
    const d = donneesRessource({ ...ep, sujet_url: "https://banque.example/s.pdf", rapport_url: null }, "corrige", "/epreuves/s");
    assert.equal(d["@type"], "LearningResource");
    assert.equal(d.url, "https://sujet-corriges.ai/epreuves/s");
    assert.deepEqual(d.isBasedOn, ["https://banque.example/s.pdf"]);
    assert.equal(d.isAccessibleForFree, true);
    assert.ok(d.creativeWorkStatus);
  });

  it("annonce la version Markdown de la page", () => {
    const m = metaPage({ titre: "t", description: "d", canonical: "/epreuves/s", markdown: "/epreuves/s.md" });
    assert.deepEqual(m.alternates?.types, { "text/markdown": "https://sujet-corriges.ai/epreuves/s.md" });
  });
});
