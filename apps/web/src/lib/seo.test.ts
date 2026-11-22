import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { MARQUE } from "./marque.ts";
import {
  DESCRIPTION_CATALOGUE,
  DESCRIPTION_SITE,
  IMAGE_ACCUEIL_META,
  donneesFilAriane,
  metaPage,
  titreEpreuve,
} from "./seo.ts";

describe("titre d'une fiche", () => {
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
