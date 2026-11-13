// Textes et règles de l'accueil (`app/page.tsx`).
//
// Module pur, importé aussi par `BarreNavigation` (composant client) : aucune
// lecture de fichier ni rendu Markdown ici. Le spécimen vit dans `specimenCorrige.ts`.
// Aucun chiffre en dur : le seul effectif affiché est le `count` de l'API.

import type { SectionRail } from "./sectionRail.ts";
import { BADGE_IA_NON_VERIFIE } from "./badgeCorrige.ts";
import { libelleBanque } from "./banques.ts";
import { etiquetteCopieCommentee } from "./copiesAffichage.ts";
import { hrefModeCorrige, USAGE_MODE_CORRIGE } from "./corriges.ts";
import { ANNEE_DEFAUT, CHEMIN_CATALOGUE } from "./filtres.ts";
import { libelleFiliere } from "./filieres.ts";
import { libelleMatiere } from "./libelleMatiere.ts";
import { dispoListe } from "./seo.ts";
import type { EpreuveList } from "./types.ts";

/** Espace insécable (U+00A0). */
const INSECABLE = " ";

/** Typographie française : espace insécable avant « ; : ? ! » et à l'intérieur des guillemets. */
export function fr(texte: string): string {
  return texte.replace(/ ([;:?!»])/g, `${INSECABLE}$1`).replace(/« /g, `«${INSECABLE}`);
}

// ------------------------------------------------------------------ Liens

export const LIBELLE_CATALOGUE = "Voir toutes les annales corrigées";

export const HREF_INSCRIPTION = "/compte/inscription";

export const HREF_SOUTENIR = "/soutenir";

export const HREF_CONTRIBUER = "/contribuer";

export const HREF_CONNEXION = "/compte/connexion";

export const HREF_COMPTE = "/compte";

export const HREF_CATALOGUE = CHEMIN_CATALOGUE;

/** Liens du bandeau, dans l'ordre. « Soutenir » est le bouton plein, à part. */
export const LIENS_NAV = [
  { href: HREF_CATALOGUE, libelle: "Annales", section: "catalogue" },
  // /methode redirige vers cette section de l'accueil : le lien y va directement.
  { href: "/#methode", libelle: "Méthode", section: "methode" },
  { href: HREF_CONTRIBUER, libelle: "Contribuer", section: "contribuer" },
] as const satisfies readonly { href: string; libelle: string; section: SectionRail }[];

export const LIBELLE_SOUTENIR = "Soutenir";

/** Champ de recherche du bandeau (GET /epreuves?q=…). */
export const PLACEHOLDER_RECHERCHE = "Rechercher une épreuve…";

/** Second bouton de l'accroche, après la lecture. */
export const LIBELLE_CONTRIBUER = "Comment contribuer";

// ------------------------------------------------------------- Utilitaires

type EpreuveApercu = { concours: string; filiere: string; annee: number; matiere: string };

/** Le semis de démonstration (« Démo » ou slug `demo`), quelle que soit la casse. */
export function estDemo(ep: Pick<EpreuveApercu, "concours">): boolean {
  return libelleBanque(ep.concours).toLocaleLowerCase("fr") === "démo";
}

/** Année décroissante, puis matière en ordre alphabétique français. */
function parRecence(a: EpreuveApercu, b: EpreuveApercu): number {
  return b.annee - a.annee || a.matiere.localeCompare(b.matiere, "fr");
}

// ------------------------------------------------------ Accroche (§2.1)

/** Le site couvre ingénieurs et commerce, bientôt enseignement et fonction publique. */
export const SURTITRE_ACCUEIL = "Concours des grandes écoles";

/** « rapports du jury » insécable : le titre ne coupe pas ce groupe. */
export const TITRE_ACCUEIL = `Les sujets de concours, avec rapports${INSECABLE}du${INSECABLE}jury et corrigés.`;

export const CHAPO_ACCUEIL =
  "Les énoncés et, une fois parus, les rapports du jury sont ceux que publient les banques de concours. Le texte affiché de l'énoncé est transcrit par IA. Les corrigés sont rédigés par IA, question par question, dans la numérotation du sujet.";

/** Capsule de l'accroche : la lecture. */
export const LIBELLE_LECTURE = "Voir les annales corrigées";

export const REPERES_ACCUEIL = [
  "Lecture libre, sans compte",
  "Gratuit, financé par des dons",
  fr("Corrigés non officiels, avec un lien « Signaler une erreur »"),
] as const;

/** Seul chiffre dynamique de la page : le `count` de l'API, masqué s'il est invalide. */
export function surtitreAccueil(nombreEpreuves: number | null): string {
  if (nombreEpreuves === null || !Number.isInteger(nombreEpreuves) || nombreEpreuves < 1) {
    return SURTITRE_ACCUEIL;
  }
  const mot = nombreEpreuves === 1 ? "épreuve" : "épreuves";
  return `${SURTITRE_ACCUEIL} · ${nombreEpreuves.toLocaleString("fr-FR")} ${mot} en ligne`;
}

// ------------------------------------------------------ Spécimen (§2.1)

export const TITRE_SPECIMEN = "Extrait d'un corrigé guidé";

export const PASTILLE_SPECIMEN = "Sujet de démonstration";

/** Même consigne que la bascule Guidé de la fiche, plus l'ordre de lecture du rapport. */
export const CONSIGNE_SPECIMEN = `${USAGE_MODE_CORRIGE.guide} Le rapport du jury se lit en dernier.`;

export const ETIQUETTE_ENONCE = "Énoncé";

export const ETIQUETTE_CORRIGE = "Corrigé guidé";

export const ETIQUETTE_JURY = "Rapport du jury";

export const PRECISION_JURY = "document de démonstration";

export const MENTION_SPECIMEN = fr(
  "Spécimen de format : sujet et rapport de démonstration écrits pour le site, pas une épreuve officielle. Le rendu est celui des corrigés guidés publiés.",
);

export const LIBELLE_SPECIMEN_REPLI = "Parcourir les annales corrigées";

/** Vrai corrigé guidé publié (jamais la Démo), sinon le catalogue. */
export function lienSpecimen(ep: EpreuveList | null): { href: string; libelle: string } {
  if (!ep) return { href: HREF_CATALOGUE, libelle: LIBELLE_SPECIMEN_REPLI };
  return {
    href: hrefModeCorrige(ep.slug, "guide"),
    libelle: fr(
      `Lire un corrigé guidé publié : ${libelleMatiere(ep.matiere)}, ${libelleBanque(ep.concours)} ${libelleFiliere(ep.filiere)} ${ep.annee}`,
    ),
  };
}

/** Épreuve réelle la plus récente avec un corrigé guidé ; celles qui ont un rapport passent devant. */
export function epreuveAvecGuide<T extends EpreuveList>(epreuves: readonly T[]): T | null {
  const guidees = epreuves.filter((ep) => ep.has_corrige_guide === true && !estDemo(ep));
  const avecRapport = guidees.filter((ep) => dispoListe(ep).rapport);
  return [...(avecRapport.length > 0 ? avecRapport : guidees)].sort(parRecence)[0] ?? null;
}

// ------------------------------------------------ Épreuves récentes (§2.2)

export const TITRE_RECENTES = "Épreuves récentes";

export const HORS_LIGNE_RECENTES =
  "Le catalogue ne répond pas pour le moment. Les épreuves restent accessibles depuis la page Annales corrigées.";

export const VIDE_RECENTES = "Aucune épreuve n'est publiée pour le moment.";

/** Nombre de fiches montrées sur l'accueil. Plafond d'affichage, pas un effectif. */
export const TAILLE_APERCU = 6;

export type TonPiece = "accent" | "neutre" | "jury";

export type PieceEpreuve = { libelle: string; ton: TonPiece };

/** Ce que la fiche publie, d'après les drapeaux de la liste. Rien n'est inventé. */
export function piecesEpreuve(ep: EpreuveList, anneeCourante: string = ANNEE_DEFAUT): PieceEpreuve[] {
  const pieces: PieceEpreuve[] = [];
  if (ep.has_corrige_guide) pieces.push({ libelle: "Corrigé guidé", ton: "accent" });
  if (ep.has_corrige_brut) pieces.push({ libelle: "Corrigé brut", ton: "accent" });
  if (!ep.has_corrige_guide && !ep.has_corrige_brut && etiquetteCopieCommentee(ep)) {
    pieces.push({ libelle: "Corrigé IA", ton: "accent" });
  }
  if (dispoListe(ep).rapport) pieces.push({ libelle: "Rapport du jury", ton: "jury" });
  else if (String(ep.annee) === anneeCourante) {
    pieces.push({ libelle: "Rapport pas encore en ligne", ton: "neutre" });
  }
  return pieces;
}

/** Récentes et variées : la plus récente de chaque couple filière-matière, puis le reste. Démo en dernier recours. */
export function apercuEpreuves<T extends EpreuveApercu>(
  epreuves: readonly T[],
  taille: number = TAILLE_APERCU,
): T[] {
  if (!Number.isInteger(taille) || taille < 1) return [];
  const reelles = epreuves.filter((ep) => !estDemo(ep));
  const source = [...(reelles.length > 0 ? reelles : epreuves)].sort(parRecence);
  const vus = new Set<string>();
  const premiers: T[] = [];
  const reste: T[] = [];
  for (const ep of source) {
    const cle = `${ep.filiere}|${ep.matiere}`;
    (vus.has(cle) ? reste : premiers).push(ep);
    vus.add(cle);
  }
  return [...premiers, ...reste].slice(0, taille);
}

export type CatalogueAccueil<T> = {
  /** Vrai si l'API n'a pas répondu ou a répondu autre chose qu'une page de catalogue. */
  horsLigne: boolean;
  /** Effectif du catalogue (`count`), `null` s'il est absent ou invalide. */
  nombre: number | null;
  recentes: T[];
  guide: T | null;
};

/**
 * Lit la première page du catalogue pour l'accueil. Une réponse inattendue
 * (pas de tableau `results`) compte comme hors ligne : la page reste rendue,
 * sans 500.
 */
export function lireCatalogueAccueil<T extends EpreuveList>(page: unknown): CatalogueAccueil<T> {
  const brut = page as { count?: unknown; results?: unknown } | null | undefined;
  if (!brut || typeof brut !== "object" || !Array.isArray(brut.results)) {
    return { horsLigne: true, nombre: null, recentes: [], guide: null };
  }
  const resultats = brut.results as T[];
  const nombre = typeof brut.count === "number" && Number.isInteger(brut.count) ? brut.count : null;
  return {
    horsLigne: false,
    nombre,
    recentes: apercuEpreuves(resultats),
    guide: epreuveAvecGuide(resultats),
  };
}

// ------------------------------------------------ Concours et vues

export const TITRE_CONCOURS = "Par concours";

export const LEAD_CONCOURS =
  "Chaque concours ouvre ses annales : sujets, rapports du jury et corrigés. Les plus consultés d'abord.";

export const TITRE_PLUS_VUS = "Les plus vus";

/** Effectifs d'une tuile : « 12 épreuves · 3 corrigées · 1 234 vues ». Zéro vue : rien. */
export function detailTuile(nbEpreuves: number, nbCorrigees: number, vues: string): string {
  const morceaux = [`${nbEpreuves.toLocaleString("fr-FR")} épreuve${nbEpreuves === 1 ? "" : "s"}`];
  if (nbCorrigees > 0) {
    morceaux.push(`${nbCorrigees.toLocaleString("fr-FR")} corrigée${nbCorrigees === 1 ? "" : "s"}`);
  }
  if (vues) morceaux.push(vues);
  return morceaux.join(" · ");
}

// ------------------------------------------- Méthode et limites (§2.3)

export const TITRE_METHODE = "Comment un corrigé est rédigé";

export const LEAD_METHODE = fr(
  "Le corrigé s'ajoute aux documents de l'épreuve sans les remplacer : la fiche garde le lien vers l'énoncé et, dès sa parution, vers le rapport du jury.",
);

export const SOURCES_CORRIGE = [
  {
    id: "toujours",
    legende: "Toujours",
    pieces: [
      {
        id: "enonce",
        titre: "L'énoncé",
        detail: "Tel que la banque l'a publié. Le corrigé suit sa numérotation.",
      },
    ],
  },
  {
    id: "selon",
    legende: "Selon les épreuves",
    pieces: [
      {
        id: "programme",
        titre: "Le programme de l'année",
        detail: "Le texte officiel en vigueur l'année du concours, pour s'en tenir aux outils qu'il prévoit.",
      },
      {
        id: "rapport",
        titre: "Le rapport du jury",
        detail: fr(
          "Celui de la même épreuve, quand il a servi à la rédaction : ce n'est pas le cas d'un corrigé écrit avant sa parution.",
        ),
      },
    ],
  },
] as const;

export const LEGENDE_SORTIE = "Rédigé par IA";

export const TITRE_SORTIE = "Le corrigé";

export const PASTILLE_SORTIE = "Non officiel";

export const MODES_ACCUEIL = [
  { mode: "Brut", detail: fr(USAGE_MODE_CORRIGE.brut) },
  {
    mode: "Guidé",
    detail:
      "Présentation du sujet, indications à ouvrir une à une, solution repliée, encadrés Méthode, Piège et Attentes du jury, puis un bilan.",
  },
] as const;

export const NOTE_MODES = "Selon les épreuves, une version ou les deux sont publiées.";

export const TITRE_LIMITES = "Ce qu'il faut savoir";

export const LIMITES_ACCUEIL = [
  {
    titre: "Pas officiel.",
    detail: "Ni la banque ni le jury n'ont écrit ou relu ces corrigés. L'énoncé et le rapport du jury font foi.",
  },
  {
    titre: "Pas vérifié, sauf mention.",
    detail: fr(
      `Les corrigés brut et guidé portent la mention « ${BADGE_IA_NON_VERIFIE} » ; après une relecture enregistrée, elle devient « Rédigé par IA, vérifié le » suivi de la date.`,
    ),
  },
  {
    titre: "Pas à l'abri d'une erreur.",
    // Le lien mène à l'onglet Discussions de la fiche (`hrefSignalerErreur`) :
    // plusieurs fils possibles, lecture libre, ouverture d'un fil avec un compte.
    detail: fr(
      "Calcul faux, étape sautée, justification trop rapide : relisez chaque ligne. Le lien « Signaler une erreur » ouvre les discussions publiques de l'épreuve ; y écrire demande un compte.",
    ),
  },
  {
    titre: "Pas toujours appuyé sur le rapport.",
    detail:
      "Un corrigé peut avoir été rédigé sans le rapport du jury, en particulier avant sa parution. Quand la fiche le propose, lisez aussi le rapport, après avoir cherché.",
  },
] as const;

// ------------------------------------------- Un site communautaire (§2.4)

export const TITRE_COMPTE = "Un site gratuit et communautaire";

export const LEAD_COMPTE =
  "La lecture reste libre. Un compte sert à poser vos questions et à proposer des corrections.";

export type UsageCompte = {
  id: "discussions" | "contribuer";
  titre: string;
  detail: string;
  lien?: { href: string; libelle: string };
};

export const USAGES_COMPTE: readonly UsageCompte[] = [
  {
    id: "discussions",
    titre: "Poser une question, signaler une erreur",
    detail:
      "Ouvrez un fil dans les discussions publiques de l'épreuve, au besoin sur une question précise du corrigé. Les fils se lisent sans compte.",
  },
  {
    id: "contribuer",
    titre: "Proposer une modification",
    detail: fr(
      "Sur un passage du corrigé, le bouton « Modifier » permet de proposer une rédaction corrigée ou plus claire.",
    ),
    lien: { href: HREF_CONTRIBUER, libelle: "Comment contribuer" },
  },
];

export const MICRO_SOUTIEN = fr(
  "Le site est gratuit : les dons financent l'hébergement et la génération des corrigés.",
);

export const LIBELLE_DON = "Soutenir le site";

// --------------------------------------------- Questions fréquentes (§2.5)

export const TITRE_QUESTIONS = "Questions fréquentes";

export function questionsAccueil(): readonly { question: string; reponse: string }[] {
  return [
    {
      question: "Faut-il un compte ou payer pour lire ?",
      reponse:
        "Non. Sujets, rapports du jury et corrigés se lisent sans compte, gratuitement, et le catalogue est le même pour tous. Le site ne vend rien : il vit de dons.",
    },
    {
      question: "Qui rédige les corrigés ?",
      reponse:
        "Une IA, à partir de l'énoncé et, selon les épreuves, du programme officiel de l'année et du rapport du jury de la même épreuve. Ces corrigés ne sont pas officiels et peuvent contenir des erreurs ; chacun porte un lien « Signaler une erreur ».",
    },
    {
      question: "Ce sont bien les sujets des concours ?",
      reponse:
        "Oui. Chaque fiche renvoie vers l'énoncé officiel, sur le site de la banque ou, à défaut, sur une archive publique qui le reproduit ; de même pour le rapport du jury, une fois paru. Sur une fiche d'épreuve, le texte de l'énoncé est transcrit par IA depuis le PDF officiel, qui fait foi, et le corrigé est rédigé par IA.",
    },
    {
      question: "Corrigé brut ou corrigé guidé : lequel lire ?",
      reponse:
        "Le guidé pendant que vous cherchez : indications de plus en plus précises, solution repliée, encadrés Méthode, Piège et Attentes du jury. Le brut après coup, pour vérifier vos réponses. Selon les épreuves, une version ou les deux sont publiées.",
    },
    {
      question: "Peut-on partager une fiche avec sa classe ?",
      reponse:
        "Oui. Chaque fiche a une adresse stable et se lit sans compte. Le corrigé reste une aide de travail non officielle ; une erreur se signale dans les discussions publiques de l'épreuve.",
    },
  ].map((q) => ({ question: fr(q.question), reponse: fr(q.reponse) }));
}

// ---------------------------------------------------- Appel final (§2.6)

export const TITRE_APPEL = "Lecture libre, site gratuit.";

export const DETAIL_APPEL = fr(
  "Les sujets se lisent dès maintenant, sans compte. Pour aider : signaler une erreur, proposer une modification ou soutenir l'hébergement.",
);
