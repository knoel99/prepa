// Textes et règles de l'accueil (`app/page.tsx`).
//
// Module pur, importé aussi par `BarreNavigation` (composant client) : aucune
// lecture de fichier ni rendu Markdown ici. Le spécimen vit dans `specimenCorrige.ts`.

import type { SectionRail } from "./sectionRail.ts";
import { libelleBanque } from "./banques.ts";
import { hrefModeCorrige, USAGE_MODE_CORRIGE } from "./corriges.ts";
import { CHEMIN_CATALOGUE } from "./filtres.ts";
import { comparerFr, fmtNombreFr } from "./formatFr.ts";
import type { FicheInstantane } from "./recherche.ts";

const collateurFr = comparerFr;

/** Espace insécable (U+00A0). */
const INSECABLE = " ";

/** Typographie française : espace insécable avant « ; : ? ! » et à l'intérieur des guillemets. */
export function fr(texte: string): string {
  return texte.replace(/ ([;:?!»])/g, `${INSECABLE}$1`).replace(/« /g, `«${INSECABLE}`);
}

// ------------------------------------------------------------------ Liens

export const HREF_SOUTENIR = "/soutenir";

export const HREF_CONTRIBUER = "/contribuer";

export const HREF_CATALOGUE = CHEMIN_CATALOGUE;

export const HREF_METHODE = "/methode";

export const HREF_STATISTIQUES = "/statistiques";

/** Liens du bandeau, dans l'ordre. « Contribuer » est le bouton plein, à part. */
export const LIENS_NAV = [
  { href: HREF_CATALOGUE, libelle: "Annales", section: "catalogue" },
  { href: HREF_METHODE, libelle: "Méthode", section: "methode" },
] as const satisfies readonly { href: string; libelle: string; section: SectionRail }[];

/** Lien vers /contribuer : menu latéral et pied de page. */
export const LIBELLE_CONTRIBUER = "Contribuer";

/** Bouton plein du bandeau (à la façon d'un « Déposer une annonce »), vers /soutenir. */
export const LIBELLE_DON = "Faire un don";

/** Lien de don : pied de page et menu latéral, seulement si un lien est configuré. */
export const LIBELLE_SOUTENIR = "Soutenir";

/** Formulaire de recherche du bandeau, auquel le catalogue rattache ses filtres. */
export const IDS_RECHERCHE_BANDEAU = ["recherche-bandeau"] as const;

/** Champ de recherche du bandeau (GET /epreuves?q=…). */
export const PLACEHOLDER_RECHERCHE = "Rechercher une épreuve…";

// ------------------------------------------------------------- Utilitaires

/** Le semis de démonstration (« Démo » ou slug `demo`), quelle que soit la casse. */
export function estDemo(ep: Pick<FicheInstantane, "concours">): boolean {
  return libelleBanque(ep.concours).toLowerCase() === "démo";
}

// ------------------------------------------------------ Accroche (§2.1)

// Accroche choisie par le propriétaire du site : seuls textes autorisés à employer un
// superlatif ou à tutoyer (garde-fous de `accueil.test.ts`).
export const TITRE_ACCUEIL = "La plus grande base de données de corrigés de France";

export const CHAPO_ACCUEIL = "Apprends et comprends gratuitement avec les IA frontières.";

export const LIBELLE_LECTURE = "Voir les annales corrigées";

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
export function lienSpecimen(ep: FicheInstantane | null): { href: string; libelle: string } {
  if (!ep) return { href: HREF_CATALOGUE, libelle: LIBELLE_SPECIMEN_REPLI };
  return {
    href: hrefModeCorrige(ep.slug, "guide"),
    libelle: fr(
      `Lire un corrigé guidé publié : ${ep.matiere_libelle}, ${libelleBanque(ep.concours)} ${ep.filiere_libelle} ${ep.annee}`,
    ),
  };
}

/** Épreuve réelle la plus récente avec un corrigé guidé ; celles qui ont un rapport passent devant. */
export function epreuveAvecGuide(fiches: readonly FicheInstantane[]): FicheInstantane | null {
  const guidees = fiches.filter((ep) => ep.corrige_guide && !estDemo(ep));
  const avecRapport = guidees.filter((ep) => ep.rapport);
  return (
    [...(avecRapport.length > 0 ? avecRapport : guidees)].sort(
      (a, b) => b.annee - a.annee || collateurFr(a.matiere_libelle, b.matiere_libelle),
    )[0] ?? null
  );
}

// ------------------------------------------------ Épreuves récentes (§2.2)

export const TITRE_AJOUTEES = "Récemment ajoutées";

export const TITRE_RECENTES = "Épreuves récentes";

export const HORS_LIGNE_RECENTES =
  "Le catalogue ne répond pas pour le moment. Les épreuves restent accessibles depuis la page Annales corrigées.";

export const VIDE_RECENTES = "Aucune épreuve n'est publiée pour le moment.";

// ------------------------------------------------------------ Concours

export const TITRE_CONCOURS = "Par concours";

export const TITRE_CATEGORIES = "Catégories";

/** Effectifs d'une tuile : « 12 épreuves · 3 corrigées ». */
export function detailTuile(nbEpreuves: number, nbCorrigees: number): string {
  const morceaux = [`${fmtNombreFr(nbEpreuves)} épreuve${nbEpreuves === 1 ? "" : "s"}`];
  if (nbCorrigees > 0) {
    morceaux.push(`${fmtNombreFr(nbCorrigees)} corrigée${nbCorrigees === 1 ? "" : "s"}`);
  }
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
    titre: "Pas vérifié.",
    detail: "Les corrigés brut et guidé sont rédigés et relus par IA, sans relecture humaine systématique.",
  },
  {
    titre: "Pas à l'abri d'une erreur.",
    // Le lien ouvre le formulaire d'issue du dépôt public (`lib/github.ts`).
    detail: fr(
      "Calcul faux, étape sautée, justification trop rapide : relisez chaque ligne. Le lien « Signaler une erreur » ouvre un formulaire sur GitHub, où la correction se discute publiquement.",
    ),
  },
  {
    titre: "Pas toujours appuyé sur le rapport.",
    detail:
      "Un corrigé peut avoir été rédigé sans le rapport du jury, en particulier avant sa parution. Quand la fiche le propose, lisez aussi le rapport, après avoir cherché.",
  },
] as const;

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
        "Une IA, à partir de l'énoncé et, selon les épreuves, du programme officiel de l'année et du rapport du jury de la même épreuve. Ces corrigés ne sont pas officiels et peuvent contenir des erreurs ; chacun porte un lien « Signaler une erreur » vers GitHub.",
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
        "Oui. Chaque fiche a une adresse stable et se lit sans compte. Le corrigé reste une aide de travail non officielle ; une erreur se signale sur GitHub, depuis la fiche.",
    },
  ].map((q) => ({ question: fr(q.question), reponse: fr(q.reponse) }));
}
