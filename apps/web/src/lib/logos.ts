/**
 * Registre unique des logos de banques, par libellé d'écran (`libelleBanque`).
 *
 * Chaque logo a été téléchargé sur le site officiel de la banque, jamais
 * dessiné ni retouché (PNG compressés sans perte ; SVG nettoyés : ni script, ni attribut
 * `on*`, ni référence externe ; voir le test `logos.test.ts`). Pour en retirer
 * un, mettre `fichier: null` ici et supprimer le fichier de `public/logos/` :
 * la banque retombe sur son badge-sigle typographique.
 *
 * Un logo s'affiche en `<img>`, jamais inline. Le site n'a aucun partenariat
 * avec ces banques : la mention `MENTION_LOGOS` accompagne chaque section.
 */

import { libelleBanque } from "./banques.ts";

export type LogoBanque = {
  /** École ou organisateur représenté, lorsqu'il diffère du nom de la banque. */
  nom?: string;
  /** Autres écoles du concours, affichées avec leur propre identité. */
  associes?: readonly LogoBanque[];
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
  recupere = RECUPERE,
): LogoBanque {
  return {
    fichier: `/logos/${fichier}`,
    largeur,
    hauteur,
    fond,
    source,
    recupere,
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

const ENS_PSL: LogoBanque = {
  ...logo("ens-psl.png", 85, 137,
    "https://www.ens.psl.eu/sites/default/files/logo_ens-psl_noir-header_0.png",
    "ENS", "clair", "2026-11-17"),
  nom: "ENS-PSL (Ulm)",
};
const ENS_LYON: LogoBanque = {
  ...logo("ens-lyon.svg", 296.5, 91,
    "https://www.ens-lyon.fr/themes/custom/ens_theme/logo.svg",
    "ENS", "clair", "2026-11-17"),
  nom: "ENS de Lyon",
};
const ENS_SACLAY: LogoBanque = {
  ...logo("ens-paris-saclay.png", 1334, 305,
    "https://ens-paris-saclay.fr/sites/default/files/ENSPS_UPSAY_logo_couleur_2.png",
    "ENS", "clair", "2026-11-17"),
  nom: "ENS Paris-Saclay",
};
const ENS_RENNES: LogoBanque = {
  // Image extraite telle quelle de la page 1 de la notice officielle inter-ENS.
  ...logo("ens-rennes.png", 486, 191,
    "https://www.ens-lyon.fr/sites/default/files/2023-01/Notice2023_ENS.pdf#page=1",
    "ENS", "clair", "2026-11-17"),
  nom: "ENS Rennes",
};

const LOGOS: Readonly<Record<string, LogoBanque>> = {
  "X-ENS": logo(
    "x-ens.png",
    245,
    89,
    "https://www.polytechnique.edu/sites/default/files/nc-project/footer/logo.png",
    "X",
    "sombre",
  ),
  ENS: { ...ENS_PSL, associes: [ENS_LYON, ENS_SACLAY, ENS_RENNES] },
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
  ATS: {
    ...logo("arts-et-metiers.png", 401, 84,
      "https://www.concoursats.fr/ressources/images/logo-trans-322x84.png",
      "ATS", "clair", "2026-11-17"),
    nom: "Arts et Métiers — organisateur du concours ATS",
  },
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
  HEC: {
    ...logo("bce.svg", 227, 86,
      "https://www.concours-bce.com/themes/custom/bce/img/logo-bce.svg", "HEC"),
    nom: "BCE — ancien libellé HEC du catalogue",
  },
  Agrégation: sigle(
    "AGRÉG",
    "Aucun logo propre identifié. Le logotype du ministère de l'Éducation nationale est soumis à autorisation préalable (education.gouv.fr/contactez-nous-469388/category/demande-d-autorisation-de-reproduction-de-visuel-ou-du-logotype).",
  ),
  CAPES: sigle(
    "CAPES",
    "Aucun logo propre identifié. Le logotype du ministère de l'Éducation nationale est soumis à autorisation préalable (education.gouv.fr/contactez-nous-469388/category/demande-d-autorisation-de-reproduction-de-visuel-ou-du-logotype).",
  ),
  CRPE: sigle("CRPE", "Le ministère demande une autorisation pour la reproduction de son logo."),
  DNB: sigle("DNB", "Le ministère demande une autorisation pour la reproduction de son logo."),
  BIA: sigle("BIA", "Affichage du sigle de l’examen sans reproduire le logo du ministère."),
  BIMer: sigle("BIMer", "Sigle de l’épreuve ou de son organisateur."),
  "CFG": sigle("CFG", "Sigle de l’épreuve ou de son organisateur."),
  "Bac général": sigle("BAC", "Sigle de l’épreuve ou de son organisateur."),
  "Bac technologique": sigle("BAC", "Sigle de l’épreuve ou de son organisateur."),
  "Bac professionnel": sigle("BAC", "Sigle de l’épreuve ou de son organisateur."),
  "CAP": sigle("CAP", "Sigle de l’épreuve ou de son organisateur."),
  "BP": sigle("BP", "Sigle de l’épreuve ou de son organisateur."),
  "BMA": sigle("BMA", "Sigle de l’épreuve ou de son organisateur."),
  "CS": sigle("CS", "Sigle de l’épreuve ou de son organisateur."),
  BT: sigle("BT", "Sigle de l’épreuve ou de son organisateur."),
  "BTS": sigle("BTS", "Sigle de l’épreuve ou de son organisateur."),
  "BTSA": sigle("BTSA", "Sigle de l’épreuve ou de son organisateur."),
  "BTS maritime": sigle("BTSM", "Sigle de l’épreuve ou de son organisateur."),
  "CAPa": sigle("CAPa", "Sigle de l’épreuve ou de son organisateur."),
  "TCF": sigle("TCF", "Sigle de l’épreuve ou de son organisateur."),
  "DELF": sigle("DELF", "Sigle du diplôme de langue."),
  "DALF": sigle("DALF", "Sigle du diplôme de langue."),
  "ENS Louis-Lumière": sigle("ENSLL", "Sigle de l’épreuve ou de son organisateur."),
  "La Fémis": sigle("FÉMIS", "Sigle de l’épreuve ou de son organisateur."),
  "ENSATT": sigle("ENSAT", "Sigle de l’épreuve ou de son organisateur."),
  "CNSMD de Paris": sigle("CNSMD", "Sigle de l’épreuve ou de son organisateur."),
  "CNSMD de Lyon": sigle("CNSMD", "Sigle de l’épreuve ou de son organisateur."),
  "Castor informatique": sigle("CAST", "Sigle de l’épreuve ou de son organisateur."),
  "Concours général des métiers": sigle("CGM", "Sigle de l’épreuve ou de son organisateur."),
  "Olympiades nationales de mathématiques": sigle("ONM", "Sigle de l’épreuve ou de son organisateur."),
  "Olympiades internationales de mathématiques": sigle("OIM", "Sigle de l’épreuve ou de son organisateur."),
  "Olympiades internationales de chimie": sigle("IChO", "Sigle de l’épreuve ou de son organisateur."),
  "Olympiades nationales de la chimie": sigle("ONC", "Sigle de l’épreuve ou de son organisateur."),
  "Olympiades nationales de géosciences": sigle("ONG", "Sigle de l’épreuve ou de son organisateur."),
  "CAPET": sigle("CAPET", "Sigle de l’épreuve ou de son organisateur."),
  "CAPLP": sigle("CAPLP", "Sigle de l’épreuve ou de son organisateur."),
  "CAPEPS": sigle("CAPEP", "Sigle de l’épreuve ou de son organisateur."),
  "CPE": sigle("CPE", "Sigle de l’épreuve ou de son organisateur."),
  "PsyEN": sigle("PSYEN", "Sigle de l’épreuve ou de son organisateur."),
  "Douanes": sigle("DGDDI", "Sigle de l’épreuve ou de son organisateur."),
  "Greffier": sigle("GREF", "Sigle de l’épreuve ou de son organisateur."),
  "DSGJ": sigle("DSGJ", "Sigle de l’épreuve ou de son organisateur."),
  "CPIP": sigle("CPIP", "Sigle de l’épreuve ou de son organisateur."),
  "DGFiP": sigle("DGFIP", "Sigle de l’épreuve ou de son organisateur."),
  "Gendarmerie": sigle("GEND", "Sigle de l’épreuve ou de son organisateur."),
  "Rédacteur territorial": sigle("RT", "Sigle de l’épreuve ou de son organisateur."),
  "INP": sigle("INP", "Sigle de l’épreuve ou de son organisateur."),
  "CNG": sigle("CNG", "Sigle de l’épreuve ou de son organisateur."),
  INSP: logo(
    "insp.svg",
    423.3,
    261.9,
    "https://www.insp.gouv.fr/themes/custom/insp/logo.svg",
    "INSP",
    "clair",
    "2026-11-17",
  ),
  IEP: logo(
    "iep.png",
    270,
    287,
    "https://www.reseau-scpo.fr/IMG/logo/siteon0.png?1794553241",
    "IEP",
    "clair",
    "2026-11-17",
  ),
  ENM: logo(
    "enm.svg",
    301.1,
    144.6,
    "https://www.enm.justice.fr/api/loadSvg/E%CC%81cole_nationale_de_la_magistrature_logo.svg?src=http://back.enm.justice.fr//sites/default/files/2023-02/E%CC%81cole_nationale_de_la_magistrature_logo.svg",
    "ENM",
    "clair",
    "2026-11-17",
  ),
  BEL: { ...ENS_PSL, sigle: "BEL", associes: [ENS_LYON] },
  "Geipi Polytech": logo(
    "geipi-polytech.svg",
    449.29,
    101.21,
    "https://www.geipi-polytech.org/wp-content/uploads/2026/02/logo-geipi-polytech.svg",
    "GEIPI",
    "clair",
    "2026-11-17",
  ),
  "Concours général": sigle(
    "CG",
    "Aucun logo propre identifié pour le concours général des lycées. Le logotype du ministère de l'Éducation nationale est soumis à autorisation préalable.",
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

/** Images de la banque, ou des écoles qu'elle réunit ; aucune pour un badge-sigle. */
export function imagesBanque(concours: string): readonly LogoBanque[] {
  const principal = logoBanque(concours);
  if (!principal?.fichier) return [];
  return [principal, ...(principal.associes ?? [])];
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
