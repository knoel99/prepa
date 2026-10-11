export const IDS_FORFAIT = ["gratuit", "pro", "max5", "max20"] as const;

export type IdForfait = (typeof IDS_FORFAIT)[number];

const DEMANDES_JOUR = 3;

const PRO = { fenetre: 10, heures: 5, semaine: 60 } as const;

const FACTEURS = { max5: 5, max20: 20 } as const;

const PRIX_CENTIMES = { gratuit: 0, pro: 499, max5: 2499, max20: 9999 } as const;

const PHRASE =
  "Le catalogue, les sujets et les corrigés sont les mêmes pour tous.";

const SANS_ENGAGEMENT = "Sans engagement";

const LIBELLE_INSCRIPTION = "S'inscrire";

const LIBELLE_ATTENTE = "Bientôt disponible";

export const HREF_INSCRIPTION_TARIFS = "/compte/inscription?ensuite=/tarifs";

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
  readonly quota: string | null;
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
  readonly cartes: readonly CarteTarif[];
  readonly questions: readonly QuestionTarif[];
};

export function formaterPrix(centimes: number): string {
  const euros = Math.trunc(centimes / 100);
  const reste = Math.abs(centimes % 100);
  if (reste === 0) return `${euros} €`;
  return `${euros},${String(reste).padStart(2, "0")} €`;
}

export function texteQuotaFenetre(demandes: number, heures: number, semaine: number): string {
  return `${demandes} demandes IA par fenêtre de ${heures} h et ${semaine} par semaine`;
}

function nomDe(id: IdForfait): string {
  switch (id) {
    case "gratuit":
      return "Gratuit";
    case "pro":
      return "Pro";
    case "max5":
      return `Max x${FACTEURS.max5}`;
    case "max20":
      return `Max x${FACTEURS.max20}`;
    default: {
      const inconnu: never = id;
      return inconnu;
    }
  }
}

function ligneDe(id: IdForfait): string {
  switch (id) {
    case "gratuit":
      return `${DEMANDES_JOUR} demandes IA par jour, sans suivi`;
    case "pro":
      return `${texteQuotaFenetre(PRO.fenetre, PRO.heures, PRO.semaine)}, sans suivi`;
    case "max5":
      return `${FACTEURS.max5} fois Pro, avec le suivi`;
    case "max20":
      return `${FACTEURS.max20} fois Pro, avec le suivi`;
    default: {
      const inconnu: never = id;
      return inconnu;
    }
  }
}

function quotaDe(id: IdForfait): string | null {
  switch (id) {
    case "gratuit":
    case "pro":
      return null;
    case "max5":
    case "max20":
      return texteQuotaFenetre(
        PRO.fenetre * FACTEURS[id],
        PRO.heures,
        PRO.semaine * FACTEURS[id],
      );
    default: {
      const inconnu: never = id;
      return inconnu;
    }
  }
}

function pointsDe(id: IdForfait): readonly string[] {
  switch (id) {
    case "gratuit":
      return ["Catalogue", "Sujets", "Corrigés", "Entraînement"];
    case "pro":
      return ["Dépôt de copies"];
    case "max5":
    case "max20":
      return ["Dépôt et suivi des copies"];
    default: {
      const inconnu: never = id;
      return inconnu;
    }
  }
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
    quota: quotaDe(id),
    points: pointsDe(id),
    misEnAvant: id === "max5",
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

export function pageTarifs(): PageTarifs {
  const cartes = IDS_FORFAIT.map(carteDe);
  return {
    titre: "Tarifs",
    description: descriptionDe(cartes.map((carte) => carte.nom)),
    phrase: PHRASE,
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
