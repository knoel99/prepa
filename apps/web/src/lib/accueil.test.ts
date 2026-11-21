import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  CHAPO_ACCUEIL,
  CONSIGNE_SPECIMEN,
  ETIQUETTE_CORRIGE,
  ETIQUETTE_ENONCE,
  ETIQUETTE_JURY,
  HORS_LIGNE_RECENTES,
  HREF_CATALOGUE,
  HREF_CONTRIBUER,
  HREF_SOUTENIR,
  LEAD_METHODE,
  LEGENDE_SORTIE,
  LIBELLE_CONTRIBUER,
  LIBELLE_LECTURE,
  LIBELLE_SOUTENIR,
  LIBELLE_SPECIMEN_REPLI,
  LIENS_NAV,
  LIMITES_ACCUEIL,
  MENTION_SPECIMEN,
  PLACEHOLDER_RECHERCHE,
  MODES_ACCUEIL,
  NOTE_MODES,
  PASTILLE_SORTIE,
  PASTILLE_SPECIMEN,
  PRECISION_JURY,
  SOURCES_CORRIGE,
  TITRE_ACCUEIL,
  TITRE_LIMITES,
  TITRE_METHODE,
  TITRE_QUESTIONS,
  TITRE_RECENTES,
  TITRE_SORTIE,
  TITRE_SPECIMEN,
  VIDE_RECENTES,
  apercuEpreuves,
  epreuveAvecGuide,
  estDemo,
  fr,
  lienSpecimen,
  lireCatalogueAccueil,
  piecesEpreuve,
  questionsAccueil,
} from "./accueil.ts";
import { BADGE_IA_NON_VERIFIE } from "./badgeCorrige.ts";
import { USAGE_MODE_CORRIGE } from "./corriges.ts";
import { ANNEE_DEFAUT } from "./filtres.ts";
import { DESCRIPTION_CATALOGUE, DESCRIPTION_SITE } from "./seo.ts";
import type { EpreuveList } from "./types.ts";

const INTERDIT =
  /illimit|claude|opus|sonnet|haiku|fable|anthropic|gpt|openai|gemini|mistral|magistral|llama|deepseek|kimi|moonshot|glm|nemotron|nvidia|openrouter/i;

/**
 * Pas de tutoiement. `\b` de JavaScript ne connaît que l'ASCII : « complètes »
 * y finirait par le mot « tes ». Les bornes sont donc des lettres Unicode.
 */
const TUTOIEMENT = /(?<![\p{L}\p{N}])(tu|toi|ton|ta|tes)(?![\p{L}\p{N}])/iu;

const SUPERLATIFS =
  /meilleur|garanti|n°\s?1|numéro un|incroyable|révolution|unique|témoign|\+\s?\d|\/20/i;

const ANCIEN_VOCABULAIRE = /Lecture seule|copies? commentées?|Corrections de copies/i;

/** Tous les textes de l'accueil et du bandeau. */
function textesAccueil(): string {
  return [
    TITRE_ACCUEIL,
    CHAPO_ACCUEIL,
    LIBELLE_LECTURE,
    LIBELLE_CONTRIBUER,
    LIBELLE_SOUTENIR,
    PLACEHOLDER_RECHERCHE,
    ...LIENS_NAV.map((lien) => lien.libelle),
    TITRE_SPECIMEN,
    PASTILLE_SPECIMEN,
    CONSIGNE_SPECIMEN,
    ETIQUETTE_ENONCE,
    ETIQUETTE_CORRIGE,
    ETIQUETTE_JURY,
    PRECISION_JURY,
    MENTION_SPECIMEN,
    LIBELLE_SPECIMEN_REPLI,
    TITRE_METHODE,
    LEAD_METHODE,
    ...SOURCES_CORRIGE.flatMap((groupe) => [
      groupe.legende,
      ...groupe.pieces.flatMap((piece) => [piece.titre, piece.detail]),
    ]),
    LEGENDE_SORTIE,
    TITRE_SORTIE,
    PASTILLE_SORTIE,
    ...MODES_ACCUEIL.flatMap((m) => [m.mode, m.detail]),
    NOTE_MODES,
    TITRE_LIMITES,
    ...LIMITES_ACCUEIL.flatMap((l) => [l.titre, l.detail]),
    TITRE_RECENTES,
    HORS_LIGNE_RECENTES,
    VIDE_RECENTES,
    TITRE_QUESTIONS,
    ...questionsAccueil().flatMap((q) => [q.question, q.reponse]),
  ].join("\n");
}

function textesPublics(): string {
  return [
    textesAccueil(),
    DESCRIPTION_SITE,
    DESCRIPTION_CATALOGUE,
  ].join("\n");
}

function epreuve(partiel: Partial<EpreuveList> = {}): EpreuveList {
  return {
    slug: "x-ens_mp_maths-a_2025",
    concours: "X-ENS",
    filiere: "MP",
    matiere: "Maths A",
    annee: 2025,
    has_sujet: true,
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
    has_corrige_brut_pdf: false,
    has_corrige_brut_tex: false,
    has_corrige_guide_pdf: false,
    has_corrige_guide_tex: false,
    has_sujet_tex: false,
    has_corrige_brut: false,
    has_corrige_guide: false,
    sujet_url: "https://exemple.fr/sujet.pdf",
    rapport_url: null,
    ...partiel,
  };
}

describe("garde-fous des textes de l'accueil", () => {
  it("ne nomme ni modèle ni fournisseur, ne promet pas d'illimité", () => {
    assert.doesNotMatch(textesPublics(), INTERDIT);
  });

  it("n'écrit aucun chiffre en dur", () => {
    assert.doesNotMatch(textesAccueil(), /\d/);
  });

  it("vouvoie, sans superlatif ni preuve sociale", () => {
    assert.doesNotMatch(textesPublics(), TUTOIEMENT);
    assert.doesNotMatch(textesPublics(), SUPERLATIFS);
    // La borne Unicode reconnaît bien un tutoiement, et pas « complètes ».
    assert.match("Lis ta copie.", TUTOIEMENT);
    assert.doesNotMatch("Réponses complètes", TUTOIEMENT);
  });

  it("abandonne l'ancien vocabulaire et toute promesse d'enseignants", () => {
    assert.doesNotMatch([textesAccueil(), DESCRIPTION_SITE].join("\n"), ANCIEN_VOCABULAIRE);
    assert.doesNotMatch(textesAccueil(), /enseignant/i);
  });

  it("pose l'espace insécable de la typographie française", () => {
    assert.doesNotMatch(textesAccueil(), / [;:?!»]|« /);
    assert.equal(
      fr("Oui ? « a » : b ; c !"),
      "Oui ? « a » : b ; c !",
    );
  });
});

describe("honnêteté", () => {
  it("dit que les corrigés sont rédigés par IA et que les rapports paraissent plus tard", () => {
    assert.match(CHAPO_ACCUEIL, /rédigés par IA/);
    assert.match(CHAPO_ACCUEIL, /une fois parus/);
    assert.doesNotMatch(CHAPO_ACCUEIL, /chaque corrigé/i);
    assert.match(CHAPO_ACCUEIL, /corrigés non officiels/);
    assert.match(CHAPO_ACCUEIL, /sans compte/);
  });

  it("signale le spécimen comme démonstration", () => {
    for (const texte of [PASTILLE_SPECIMEN, PRECISION_JURY, MENTION_SPECIMEN]) {
      assert.match(texte, /démonstration/);
    }
    assert.match(MENTION_SPECIMEN, /pas une épreuve officielle/);
    assert.ok(CONSIGNE_SPECIMEN.startsWith(USAGE_MODE_CORRIGE.guide));
  });

  it("sépare ce qui sert toujours de ce qui sert selon les épreuves", () => {
    assert.equal(SOURCES_CORRIGE[0].legende, "Toujours");
    assert.equal(SOURCES_CORRIGE[1].legende, "Selon les épreuves");
    assert.ok(LIMITES_ACCUEIL.some((l) => l.titre === "Pas toujours appuyé sur le rapport."));
    assert.ok(
      LIMITES_ACCUEIL.some(
        (l) => l.detail.includes(BADGE_IA_NON_VERIFIE) && l.detail.includes("Les corrigés brut et guidé"),
      ),
    );
    assert.doesNotMatch(textesAccueil(), /chaque corrigé (s'appuie|porte la mention)/i);
  });

  it("ne vend rien : ni prix, ni forfait, ni IA intégrée", () => {
    const tout = textesPublics();
    assert.doesNotMatch(tout, /€|forfait|abonnement|tarif|S'entraîner|Déposer|Demander à l'IA|Commencer gratuitement/i);
    assert.doesNotMatch(tout, /compte pour (écrire|publier)|discussions publiques|vérifié le/i);
    assert.match(questionsAccueil()[0]!.reponse, /dons/);
  });

  it("la provenance des énoncés n'est pas attribuée à la seule banque", () => {
    const provenance = questionsAccueil().find((q) => q.question.startsWith("Ce sont bien les sujets"));
    assert.ok(provenance);
    assert.match(provenance.reponse, /archive publique/);
    assert.doesNotMatch(provenance.reponse, /publié par la banque/);
    assert.match(provenance.reponse, /le texte de l'énoncé est transcrit par IA depuis le PDF officiel, qui fait foi, et le corrigé est rédigé par IA\./);
    assert.match(LEAD_METHODE, /la fiche garde le lien vers l'énoncé/);
  });
});

describe("liens de l'accueil", () => {
  it("lecture d'abord ; le bandeau mène aux annales et à la méthode, le bouton à la contribution", () => {
    assert.equal(LIBELLE_LECTURE, "Voir les annales corrigées");
    assert.equal(HREF_CATALOGUE, "/epreuves");
    assert.equal(HREF_SOUTENIR, "/soutenir");
    assert.equal(LIBELLE_SOUTENIR, "Soutenir");
    assert.equal(HREF_CONTRIBUER, "/contribuer");
    assert.equal(LIBELLE_CONTRIBUER, "Contribuer");
    assert.deepEqual(
      LIENS_NAV.map((lien) => [lien.href, lien.libelle]),
      [
        ["/epreuves", "Annales"],
        ["/methode", "Méthode"],
      ],
    );
  });
});

describe("fonctions de l'accueil", () => {
  it("aperçu : récent et varié, un couple filière-matière d'abord", () => {
    const stock = [
      epreuve({ slug: "a25", annee: 2025, matiere: "Maths A" }),
      epreuve({ slug: "a26", annee: 2026, matiere: "Maths A" }),
      epreuve({ slug: "p26", annee: 2026, matiere: "Physique" }),
    ];
    assert.deepEqual(
      apercuEpreuves(stock).map((ep) => ep.slug),
      ["a26", "p26", "a25"],
    );
    assert.deepEqual(apercuEpreuves(stock, 0), []);
    assert.deepEqual(
      apercuEpreuves(stock, 2).map((ep) => ep.slug),
      ["a26", "p26"],
    );
  });

  it("catalogue de l'accueil : une réponse inattendue compte comme hors ligne, sans lever", () => {
    for (const brut of [null, undefined, "x", 42, {}, { path: "/api/catalog/epreuves/" }, { count: 3, results: null }]) {
      assert.deepEqual(lireCatalogueAccueil(brut), { horsLigne: true, nombre: null, recentes: [], guide: null });
    }
    const vu = lireCatalogueAccueil({ count: 12, results: [epreuve({ slug: "a" })] });
    assert.equal(vu.horsLigne, false);
    assert.equal(vu.nombre, 12);
    assert.deepEqual(vu.recentes.map((ep) => ep.slug), ["a"]);
    assert.equal(lireCatalogueAccueil({ count: "12", results: [] }).nombre, null);
    assert.equal(lireCatalogueAccueil({ count: 1.5, results: [] }).nombre, null);
  });

  it("aperçu : la Démo seulement en dernier recours", () => {
    const demo = epreuve({ slug: "demo_mp_maths-a_2024", concours: "Démo", annee: 2027 });
    const reelle = epreuve({ slug: "reelle", annee: 2020 });
    assert.deepEqual(
      apercuEpreuves([demo, reelle]).map((ep) => ep.slug),
      ["reelle"],
    );
    assert.deepEqual(
      apercuEpreuves([demo]).map((ep) => ep.slug),
      ["demo_mp_maths-a_2024"],
    );
    assert.equal(estDemo({ concours: "Démo" }), true);
    assert.equal(estDemo({ concours: "demo" }), true);
    assert.equal(estDemo({ concours: "X-ENS" }), false);
  });

  it("pièces d'une épreuve : ce que la fiche publie, rien d'inventé", () => {
    assert.deepEqual(piecesEpreuve(epreuve({ rapport_url: "https://exemple.fr/r.pdf" })), [
      { libelle: "Rapport du jury", ton: "jury" },
    ]);
    assert.deepEqual(piecesEpreuve(epreuve({ annee: Number(ANNEE_DEFAUT) })), [
      { libelle: "Rapport pas encore en ligne", ton: "neutre" },
    ]);
    assert.deepEqual(piecesEpreuve(epreuve({ annee: 2019 })), []);
    assert.deepEqual(
      piecesEpreuve(epreuve({ has_corrige_brut: true, has_corrige_guide: true, annee: 2019 })),
      [
        { libelle: "Corrigé guidé", ton: "accent" },
        { libelle: "Corrigé brut", ton: "accent" },
      ],
    );
    assert.deepEqual(piecesEpreuve(epreuve({ nb_copies: 1, annee: 2019 })), [
      { libelle: "Corrigé IA", ton: "accent" },
    ]);
  });

  it("spécimen : lien vers un vrai corrigé guidé, avec rapport de préférence", () => {
    const demo = epreuve({ slug: "demo", concours: "Démo", annee: 2026, has_corrige_guide: true });
    const recenteSansRapport = epreuve({ slug: "sans", annee: 2026, has_corrige_guide: true });
    const avecRapport = epreuve({
      slug: "avec",
      annee: 2024,
      has_corrige_guide: true,
      rapport_url: "https://exemple.fr/r.pdf",
    });
    assert.equal(epreuveAvecGuide([demo, recenteSansRapport, avecRapport])?.slug, "avec");
    assert.equal(epreuveAvecGuide([demo, recenteSansRapport])?.slug, "sans");
    assert.equal(epreuveAvecGuide([demo, epreuve()]), null);
    assert.deepEqual(lienSpecimen(null), {
      href: "/epreuves",
      libelle: "Parcourir les annales corrigées",
    });
    const lien = lienSpecimen(avecRapport);
    assert.equal(lien.href, "/epreuves/avec?doc=corrige&mode=guide");
    assert.match(lien.libelle, /Maths A, X-ENS MP 2024$/);
  });

});
