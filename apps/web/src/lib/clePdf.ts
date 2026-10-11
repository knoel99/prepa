import { filiereCanonique } from "./filieres.ts";

/** Identité affichée d'une épreuve, avant passage en segments d'URL. */
export type IdentiteEpreuve = {
  concours: string;
  filiere: string;
  matiere: string;
  annee: number;
};

const ANNEE = /^\d{4}$/;
const PLATE = /^annales\/([^/]+)\/(sujet|rapport)\.(pdf|md|markdown)$/i;
const HIERARCHIQUE = /^annales\/[^/]+\/[^/]+\/[^/]+\/\d{4}\/(sujet|rapport)\.pdf$/i;

/**
 * Même règle que ``bellecopie.corpus.index._slugify`` : ASCII, minuscules,
 * le reste des caractères devient un tiret.
 */
function slugifier(part: string): string {
  const ascii = part.normalize("NFKD").replace(/\p{M}/gu, "").replace(/[^\x00-\x7F]/g, "");
  return ascii
    .toLowerCase()
    .replace(/[^\w.-]+/g, "-")
    .replace(/^-+|-+$/g, "");
}

/** ``concours_filière_matière_année`` sans reste après l'année. */
function decouperSlug(corps: string): [string, string, string, string] | null {
  const morceaux = corps.split("_").filter((morceau) => morceau.length > 0);
  const index = morceaux.findIndex((morceau, i) => i >= 3 && ANNEE.test(morceau));
  if (index < 0) return null;
  const concours = morceaux.slice(0, index - 2).join("_");
  const filiere = morceaux[index - 2] ?? "";
  const matiere = morceaux[index - 1] ?? "";
  const annee = morceaux[index] ?? "";
  if (!concours || !filiere || !matiere || morceaux.length > index + 1) return null;
  return [concours, filiere, matiere, annee];
}

function cleDepuisIdentite(identite: IdentiteEpreuve, role: "sujet" | "rapport"): string {
  const concours = slugifier(identite.concours);
  const filiere = filiereCanonique(slugifier(identite.filiere));
  const matiere = slugifier(identite.matiere);
  const annee = slugifier(String(identite.annee));
  return `annales/${concours}/${filiere}/${matiere}/${annee}/${role}.pdf`;
}

/** Ancienne clé ``annales/<slug>/sujet.pdf`` vers la clé à barres obliques. */
export function reecrireClePlate(cle: string): string | null {
  const match = PLATE.exec(cle.trim());
  if (!match) return null;
  const decoupe = decouperSlug(match[1] ?? "");
  if (!decoupe) return null;
  const [concours, filiere, matiere, annee] = decoupe;
  const canon = [
    slugifier(concours),
    filiereCanonique(slugifier(filiere)),
    slugifier(matiere),
    slugifier(annee),
  ];
  if (canon.some((segment) => segment.length === 0)) return null;
  const role = (match[2] ?? "").toLowerCase();
  const ext = (match[3] ?? "").toLowerCase();
  return `annales/${canon.join("/")}/${role}.${ext}`;
}

/**
 * Clé du PDF de sujet ou de rapport. Jamais ``annales/<slug>/….pdf``.
 * Une clé déjà hiérarchique (fichier partagé sous la première filière) est gardée.
 */
export function clePdfAnnale(
  cle: string | null | undefined,
  identite: IdentiteEpreuve,
  role: "sujet" | "rapport",
): string {
  const stockee = cle?.trim() ?? "";
  if (stockee && HIERARCHIQUE.test(stockee) && stockee.toLowerCase().endsWith(`/${role}.pdf`)) {
    return stockee;
  }
  const reecrite = stockee ? reecrireClePlate(stockee) : null;
  if (reecrite?.toLowerCase().endsWith(`/${role}.pdf`)) return reecrite;
  return cleDepuisIdentite(identite, role);
}

/** Adresse same-origin du bouton « PDF » sur la fiche. Même préfixe que ``hrefDocument``. */
export function hrefPdfAnnale(
  cle: string | null | undefined,
  identite: IdentiteEpreuve,
  role: "sujet" | "rapport",
): string {
  return `/api/catalog/documents/${clePdfAnnale(cle, identite, role)}`;
}
