export const IDS_FORFAIT = ["gratuit", "pro", "max", "ultra"] as const;

export type IdForfait = (typeof IDS_FORFAIT)[number];

/** Codes d'avant le renommage (2026-11) : `max5` → « Max », `max20` → « Ultra ». */
const ANCIENS_CODES: Readonly<Record<string, IdForfait>> = { max5: "max", max20: "ultra" };

/** Code courant, ancien code converti, ou `null` si la valeur n'est pas un forfait. */
export function normaliserForfait(valeur: unknown): IdForfait | null {
  if (typeof valeur !== "string") return null;
  const code = ANCIENS_CODES[valeur] ?? valeur;
  return (IDS_FORFAIT as readonly string[]).includes(code) ? (code as IdForfait) : null;
}

const PRO = { fenetre: 10, heures: 5, semaine: 60 } as const;

const FACTEURS = { max: 5, ultra: 20 } as const;

export const quotasNonAffiches = {
  gratuit: { demandesJour: 3 },
  pro: PRO,
  max: {
    fenetre: PRO.fenetre * FACTEURS.max,
    heures: PRO.heures,
    semaine: PRO.semaine * FACTEURS.max,
  },
  ultra: {
    fenetre: PRO.fenetre * FACTEURS.ultra,
    heures: PRO.heures,
    semaine: PRO.semaine * FACTEURS.ultra,
  },
} as const;

const CORRECTIONS_ENSEIGNANTS: Record<IdForfait, boolean> = {
  gratuit: false,
  pro: false,
  max: true,
  ultra: true,
};

const LIBELLE_CORRECTIONS = "Corrections de copies par des enseignants incluses";

const PRIX_CENTIMES = { gratuit: 0, pro: 499, max: 2499, ultra: 9999 } as const;

const PHRASE =
  "Le catalogue, les sujets et les corrigés sont les mêmes pour tous.";

const NOTE_LIMITES =
  "Les limites d'usage se réinitialisent régulièrement et peuvent varier.";

const SANS_ENGAGEMENT = "Sans engagement";

const LIBELLE_INSCRIPTION = "S'inscrire";

const LIBELLE_ATTENTE = "Bientôt disponible";

export const HREF_INSCRIPTION_TARIFS = "/compte/inscription?ensuite=/tarifs";

export const HREF_CONNEXION_TARIFS = "/compte/connexion?ensuite=/tarifs";

export const LIBELLE_ABONNEMENT = "S'abonner";

export const LIBELLE_PORTAIL = "Changer de forfait";

export const LIBELLE_ACTUEL = "Forfait actuel";

export type ActionTarif =
  | { readonly type: "lien"; readonly href: string; readonly libelle: string }
  | { readonly type: "attente"; readonly libelle: typeof LIBELLE_ATTENTE };

export type CarteTarif = {
  readonly id: IdForfait;
  readonly nom: string;
  readonly ligne: string;
  readonly prix: string;
  readonly periode: "/mois" | null;
  readonly engagement: typeof SANS_ENGAGEMENT | null;
  readonly points: readonly string[];
  readonly misEnAvant: boolean;
  readonly action: ActionTarif;
};

export type QuestionTarif = {
  readonly question: string;
  readonly reponse: string;
  readonly lien?: { readonly href: "/cgv"; readonly libelle: string };
};

export type PageTarifs = {
  readonly titre: "Tarifs";
  readonly description: string;
  readonly phrase: string;
  readonly note: string;
  readonly cartes: readonly CarteTarif[];
  readonly questions: readonly QuestionTarif[];
};

export function formaterPrix(centimes: number): string {
  const euros = Math.trunc(centimes / 100);
  const reste = Math.abs(centimes % 100);
  if (reste === 0) return `${euros} €`;
  return `${euros},${String(reste).padStart(2, "0")} €`;
}

/** Prix mensuel le plus bas parmi les forfaits payants (« 4,99 € »), tiré de PRIX_CENTIMES. */
export function prixMinimumPayant(): string {
  return formaterPrix(Math.min(...Object.values(PRIX_CENTIMES).filter((centimes) => centimes > 0)));
}

function nomDe(id: IdForfait): string {
  switch (id) {
    case "gratuit":
      return "Gratuit";
    case "pro":
      return "Pro";
    case "max":
      return "Max";
    case "ultra":
      return "Ultra";
    default: {
      const inconnu: never = id;
      return inconnu;
    }
  }
}

function ligneDe(id: IdForfait): string {
  switch (id) {
    case "gratuit":
      return "Usage limité de l'IA";
    case "pro":
      return "Plus d'usage de l'IA que Gratuit";
    case "max":
      return `${FACTEURS.max} fois plus d'usage que Pro`;
    case "ultra":
      return `${FACTEURS.ultra} fois plus d'usage que Pro`;
    default: {
      const inconnu: never = id;
      return inconnu;
    }
  }
}

function pointsDeBase(id: IdForfait): readonly string[] {
  switch (id) {
    case "gratuit":
      return ["Sujets et rapports de jury", "Corrigés IA", "Entraînement"];
    case "pro":
      return ["Dépôt de copies"];
    case "max":
    case "ultra":
      return ["Dépôt et suivi des copies"];
    default: {
      const inconnu: never = id;
      return inconnu;
    }
  }
}

function pointsDe(id: IdForfait): readonly string[] {
  const base = pointsDeBase(id);
  return CORRECTIONS_ENSEIGNANTS[id] ? [...base, LIBELLE_CORRECTIONS] : base;
}

function carteDe(id: IdForfait): CarteTarif {
  const centimes = PRIX_CENTIMES[id];
  const payant = centimes > 0;
  return {
    id,
    nom: nomDe(id),
    ligne: ligneDe(id),
    prix: formaterPrix(centimes),
    periode: payant ? "/mois" : null,
    engagement: payant ? SANS_ENGAGEMENT : null,
    points: pointsDe(id),
    misEnAvant: id === "max",
    action:
      id === "gratuit"
        ? { type: "lien", href: HREF_INSCRIPTION_TARIFS, libelle: LIBELLE_INSCRIPTION }
        : { type: "attente", libelle: LIBELLE_ATTENTE },
  };
}

function descriptionDe(noms: readonly string[]): string {
  const liste =
    noms.length < 2 ? noms.join("") : `${noms.slice(0, -1).join(", ")} et ${noms[noms.length - 1]}`;
  return `${liste}. ${PHRASE}`;
}

export type DecisionTarif =
  | { readonly type: "lien"; readonly href: string; readonly libelle: string }
  | { readonly type: "attente"; readonly libelle: typeof LIBELLE_ATTENTE }
  | {
      readonly type: "abonnement";
      readonly forfait: Exclude<IdForfait, "gratuit">;
      readonly libelle: typeof LIBELLE_ABONNEMENT;
    }
  | { readonly type: "portail"; readonly libelle: typeof LIBELLE_PORTAIL }
  | { readonly type: "actuel"; readonly libelle: typeof LIBELLE_ACTUEL };

/** Bouton d'un forfait payant. Fermé, c'est le bouton désactivé d'aujourd'hui. */
export function decisionTarif(
  id: IdForfait,
  options: { paiementOuvert: boolean; forfaitCompte: IdForfait | null },
): DecisionTarif {
  if (id === "gratuit") {
    return { type: "lien", href: HREF_INSCRIPTION_TARIFS, libelle: LIBELLE_INSCRIPTION };
  }
  if (!options.paiementOuvert) {
    return { type: "attente", libelle: LIBELLE_ATTENTE };
  }
  const compte = options.forfaitCompte;
  if (compte === null) {
    return { type: "lien", href: HREF_CONNEXION_TARIFS, libelle: LIBELLE_ABONNEMENT };
  }
  if (compte === id) {
    return { type: "actuel", libelle: LIBELLE_ACTUEL };
  }
  if (compte !== "gratuit") {
    return { type: "portail", libelle: LIBELLE_PORTAIL };
  }
  return { type: "abonnement", forfait: id, libelle: LIBELLE_ABONNEMENT };
}

export function reponseMoyensPaiement(paiementOuvert: boolean): string {
  if (paiementOuvert) return "Carte bancaire, en abonnement mensuel sans engagement.";
  return "Le paiement n'est pas encore ouvert.";
}

export function nomForfait(id: string): string {
  switch (normaliserForfait(id)) {
    case "pro":
      return "Pro";
    case "max":
      return "Max";
    case "ultra":
      return "Ultra";
    default:
      return "Gratuit";
  }
}

export function pageTarifs(): PageTarifs {
  const cartes = IDS_FORFAIT.map(carteDe);
  return {
    titre: "Tarifs",
    description: descriptionDe(cartes.map((carte) => carte.nom)),
    phrase: PHRASE,
    note: NOTE_LIMITES,
    cartes,
    questions: [
      {
        question: "Peut-on résilier ?",
        reponse: "Les forfaits payants sont sans engagement.",
      },
      {
        question: "Et le droit de rétractation ?",
        reponse: "Il est décrit dans les conditions générales de vente.",
        lien: { href: "/cgv", libelle: "Lire les conditions générales de vente" },
      },
      {
        question: "Quels moyens de paiement ?",
        reponse: "Le paiement n'est pas encore ouvert.",
      },
    ],
  };
}
