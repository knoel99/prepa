/**
 * Registre unique des logos de banques, par libellé d'écran (`libelleBanque`).
 *
 * Chaque logo a été téléchargé sur le site officiel de la banque, jamais
 * dessiné ni retouché (seuls les SVG sont nettoyés : ni script, ni attribut
 * `on*`, ni référence externe ; voir le test `logos.test.ts`). Pour en retirer
 * un, mettre `fichier: null` ici et supprimer le fichier de `public/logos/` :
 * la banque retombe sur son badge-sigle typographique.
 *
 * Un logo s'affiche en `<img>`, jamais inline. Le site n'a aucun partenariat
 * avec ces banques : la mention `MENTION_LOGOS` accompagne chaque section.
 */

import { libelleBanque } from "./banques.ts";

export type LogoBanque = {
  /** Chemin servi (`/logos/…`) ; `null` : badge-sigle. */
  fichier: string | null;
  /** Dimensions intrinsèques du fichier (ratio de l'`<img>`). */
  largeur: number;
  hauteur: number;
  /** Logo clair (blanc) : posé sur un fond sombre. */
  fond: "clair" | "sombre";
  /** Page officielle où le fichier a été pris, ou pourquoi il n'y en a pas. */
  source: string;
  /** Date de récupération (AAAA-MM-JJ). */
  recupere: string;
  /** Sigle du badge de repli. */
  sigle: string;
};

export const MENTION_LOGOS =
  "Logos : propriété de leurs titulaires, à titre d'identification.";

const RECUPERE = "2026-11-13";

function logo(
  fichier: string,
  largeur: number,
  hauteur: number,
  source: string,
  sigle: string,
  fond: "clair" | "sombre" = "clair",
): LogoBanque {
  return {
    fichier: `/logos/${fichier}`,
    largeur,
    hauteur,
    fond,
    source,
    recupere: RECUPERE,
    sigle,
  };
}

function sigle(sigle: string, raison: string): LogoBanque {
  return {
    fichier: null,
    largeur: 0,
    hauteur: 0,
    fond: "clair",
    source: raison,
    recupere: RECUPERE,
    sigle,
  };
}

const LOGOS: Readonly<Record<string, LogoBanque>> = {
  "X-ENS": logo(
    "x-ens.png",
    245,
    89,
    "https://www.polytechnique.edu/sites/default/files/nc-project/footer/logo.png",
    "X",
    "sombre",
  ),
  ENS: sigle(
    "ENS",
    "Pas de logo commun aux quatre ENS du concours ; celui d'ENS-PSL laisserait croire à une seule école.",
  ),
  "Mines-Ponts": logo(
    "mines-ponts.png",
    131,
    160,
    "https://concoursminesponts.fr/wp-content/uploads/2024/07/logoCCMP-250x305-1.png",
    "MP",
  ),
  "Centrale-Supélec": logo(
    "centrale-supelec.svg",
    226,
    58,
    "https://www.concours-centrale-supelec.fr/themes/custom/comect/logo_black.svg",
    "CS",
  ),
  CCINP: logo(
    "ccinp.png",
    168,
    120,
    "https://www.concours-commun-inp.fr/skins/ccp/resources/img/logo_ccp-wh.png",
    "CCINP",
    "sombre",
  ),
  "e3a-Polytech": logo(
    "e3a-polytech.png",
    200,
    34,
    "https://www.e3a-polytech.fr/wp-content/uploads/2024/09/cropped-logo_horizontal_200px2-1.png",
    "e3a",
  ),
  "Banque PT": logo(
    "banque-pt.png",
    175,
    101,
    "https://www.banquept.fr/img_pack/logo.gif",
    "PT",
  ),
  ATS: sigle(
    "ATS",
    "Le site officiel (concoursats.fr) n'affiche que le logo d'Arts et Métiers, organisateur, pas celui du concours.",
  ),
  G2E: logo(
    "g2e.png",
    248,
    120,
    "https://concoursg2e.univ-lorraine.fr/wp-content/uploads/2021/10/Logo-G2E-2013-Web-Quadri-1.png",
    "G2E",
  ),
  "Agro-Véto": logo(
    "agro-veto.svg",
    188,
    52,
    "https://concours-agro-veto.fr/sites/default/files/media/2025-07/logo-full.svg",
    "AV",
  ),
  BCE: logo(
    "bce.svg",
    227,
    86,
    "https://www.concours-bce.com/themes/custom/bce/img/logo-bce.svg",
    "BCE",
  ),
  HEC: sigle(
    "HEC",
    "Ancien libellé de la banque BCE : le logo de l'école HEC prêterait à confusion.",
  ),
  Agrégation: sigle(
    "AGRÉG",
    "Concours de l'Éducation nationale : pas de logo propre, celui du ministère laisserait croire à un partenariat.",
  ),
  CAPES: sigle(
    "CAPES",
    "Concours de l'Éducation nationale : pas de logo propre, celui du ministère laisserait croire à un partenariat.",
  ),
  INSP: sigle(
    "INSP",
    "Pas de logo récupéré : le site officiel n'en publie pas de réutilisable.",
  ),
  IEP: sigle(
    "IEP",
    "Concours communs à plusieurs instituts : aucun logo ne les représente tous.",
  ),
  ENM: sigle(
    "ENM",
    "Pas de logo récupéré : le site officiel n'en publie pas de réutilisable.",
  ),
  BEL: sigle(
    "BEL",
    "Banque d'épreuves littéraires : pas de logo propre, celui des ENS laisserait croire à une seule école.",
  ),
  "Geipi Polytech": sigle(
    "GEIPI",
    "Pas de logo récupéré : épreuves en lien seulement.",
  ),
  "Concours général": sigle(
    "CG",
    "Pas de logo récupéré : épreuves en lien seulement.",
  ),
  ECRICOME: logo(
    "ecricome.png",
    235,
    73,
    "https://www.ecricome.org/wp-content/uploads/2020/11/logo.png",
    "ECR",
  ),
  Démo: sigle("Démo", "Sujet de démonstration du site, sans banque."),
};

/** Logo d'une banque stockée (toutes graphies), ou `null` hors registre. */
export function logoBanque(concours: string): LogoBanque | null {
  const libelle = libelleBanque(concours);
  return Object.hasOwn(LOGOS, libelle) ? (LOGOS[libelle] ?? null) : null;
}

/** Libellés du registre (pour les tests et l'audit). */
export function banquesDuRegistre(): string[] {
  return Object.keys(LOGOS);
}

/** Sigle d'une banque hors registre : initiales du libellé, 4 caractères au plus. */
export function sigleDe(concours: string): string {
  const connu = logoBanque(concours);
  if (connu) return connu.sigle;
  const libelle = libelleBanque(concours);
  const mots = libelle.split(/[\s-]+/).filter(Boolean);
  const initiales =
    mots.length > 1 ? mots.map((mot) => mot[0]).join("") : libelle;
  return initiales.slice(0, 4).toLocaleUpperCase("fr");
}
