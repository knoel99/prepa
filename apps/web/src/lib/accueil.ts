import type { SectionRail } from "./sectionRail.ts";
import { CHEMIN_CATALOGUE } from "./filtres.ts";

export const TITRE_ACCUEIL = "Travaillez les vrais sujets de concours, copie à l'appui.";

export const SURTITRE_ACCUEIL = "Prépas scientifiques · concours";

export const LIBELLE_CTA = "Commencer gratuitement";

export const LIBELLE_FORFAITS = "Voir les forfaits";

export const LIBELLE_CATALOGUE = "Voir tous les sujets et corrigés";

export const HREF_INSCRIPTION = "/compte/inscription";

export const HREF_FORFAITS = "/tarifs";

export const HREF_CONNEXION = "/compte/connexion";

export const HREF_COMPTE = "/compte";

export const HREF_CATALOGUE = CHEMIN_CATALOGUE;

export const LIENS_NAV = [
  { href: HREF_CATALOGUE, libelle: "Sujets et corrigés", section: "catalogue" },
  { href: "/entrainement", libelle: "S'entraîner", section: "entrainement" },
  { href: HREF_FORFAITS, libelle: "Tarifs", section: "tarifs" },
] as const satisfies readonly { href: string; libelle: string; section: SectionRail }[];

export const POINTS_ACCUEIL = [
  {
    titre: "Sujets et rapports de jury",
    detail: "Chaque épreuve avec ce qu'en dit le jury.",
  },
  {
    titre: "Copies commentées et corrigés",
    detail: "Voyez ce qui rapporte des points.",
  },
  {
    titre: "Entraînement",
    detail: "Rédigez, puis comparez à une belle copie.",
  },
] as const;

export const ETAPES_ACCUEIL = [
  {
    titre: "Choisir un sujet",
    detail: "Prenez une épreuve du catalogue, avec son énoncé et, s'il est publié, le rapport du jury.",
  },
  {
    titre: "Rédiger",
    detail: "Écrivez votre copie sur ce sujet, ou partez d'un sujet d'entraînement inédit.",
  },
  {
    titre: "Comparer à une belle copie",
    detail: "Relisez une copie commentée ou un corrigé de la même épreuve.",
  },
] as const;

export const QUESTIONS_ACCUEIL = [
  {
    question: "Faut-il un compte pour lire les épreuves ?",
    reponse:
      "Non. Le catalogue, les sujets, les rapports de jury, les copies commentées et les corrigés se consultent sans compte. Le compte sert à l'entraînement et au dépôt d'une copie.",
  },
  {
    question: "Ce sont bien les sujets des concours ?",
    reponse:
      "Oui. Chaque fiche reprend une épreuve publiée par sa banque, et le rapport du jury lorsque la banque l'a publié.",
  },
  {
    question: "Quelle différence entre une copie commentée et un corrigé ?",
    reponse:
      "Une copie commentée suit le sujet et le programme. Le corrigé, en plus, tient compte du rapport du jury de la même épreuve.",
  },
  {
    question: "Un sujet d'entraînement est-il une annale ?",
    reponse:
      "Non. C'est un sujet inédit, au format concours. Les annales officielles restent dans le catalogue.",
  },
  {
    question: "Faut-il payer pour s'inscrire ?",
    reponse:
      "Non. L'inscription est gratuite. Les forfaits payants sont décrits sur la page Tarifs ; le paiement n'est pas encore ouvert. Le catalogue est le même pour tous, et les limites d'usage peuvent varier.",
  },
] as const;

export const TITRE_APPEL = "Créer un compte";

export const DETAIL_APPEL = "L'inscription est gratuite. Le compte sert à l'entraînement et au dépôt d'une copie.";

export const LIENS_PIED = [
  { href: HREF_CATALOGUE, libelle: "Sujets et corrigés" },
  { href: "/entrainement", libelle: "S'entraîner" },
  { href: HREF_FORFAITS, libelle: "Tarifs" },
  { href: HREF_CONNEXION, libelle: "Connexion" },
] as const;

/** Nombre de fiches montrées sur l'accueil. Plafond d'affichage, pas un effectif. */
export const TAILLE_APERCU = 4;

/**
 * Phrase du sous-titre. Le nombre vient du catalogue (`count` de l'API).
 * `null` s'il n'y a aucune épreuve à annoncer : on n'invente pas un effectif.
 */
export function sousTitreAccueil(nombreEpreuves: number): string | null {
  if (!Number.isInteger(nombreEpreuves) || nombreEpreuves < 1) return null;
  const mot = nombreEpreuves === 1 ? "épreuve" : "épreuves";
  const nombre = nombreEpreuves.toLocaleString("fr-FR");
  return `${nombre} ${mot} avec rapports de jury, copies commentées et corrigés, pour savoir ce que le jury attend.`;
}

type EpreuveApercu = {
  concours: string;
  annee: number;
  matiere: string;
};

/** Quelques épreuves réelles : les plus récentes, le semis Démo en dernier recours. */
export function apercuEpreuves<T extends EpreuveApercu>(
  epreuves: readonly T[],
  taille: number = TAILLE_APERCU,
): T[] {
  if (!Number.isInteger(taille) || taille < 1) return [];
  const reelles = epreuves.filter((ep) => ep.concours !== "Démo");
  const source = reelles.length > 0 ? reelles : [...epreuves];
  return [...source]
    .sort((a, b) => b.annee - a.annee || a.matiere.localeCompare(b.matiere, "fr"))
    .slice(0, taille);
}
