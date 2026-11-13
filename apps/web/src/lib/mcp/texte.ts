/**
 * Découpe et bornage des documents renvoyés par le serveur MCP.
 *
 * Un corrigé peut dépasser plusieurs centaines de milliers de caractères : un
 * client IA ne doit jamais le recevoir en bloc par accident. Deux garde-fous :
 * la sélection par question (`extraireQuestion`) et le plafond dur (`borner`).
 *
 * Un corrigé dont la numérotation repart à 1 à chaque exercice répète « Question 1 » sous
 * plusieurs `## Exercice k` : la demande se qualifie alors par la section parente,
 * « Exercice 2 Q3 », « Exercice 2, question 3 » ou « Exercice 2 > Question 3 » (forme
 * rendue par le sommaire pour une question en double).
 */

/** Plafond d'un document dans une réponse (caractères). Environ 12 000 jetons. */
export const MAX_CARACTERES = 40_000;

/** Nombre maximal d'entrées du sommaire renvoyé avec un document. */
export const MAX_SOMMAIRE = 150;

export type EntreeSommaire = { niveau: number; titre: string; question: string };

type Section = { niveau: number; titre: string; debut: number; fin: number; parent: Section | null };

const TITRE = /^(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$/;

/** Titres Markdown (niveaux 1 à 6) hors blocs de code, avec leur plage de lignes. */
function sections(lignes: readonly string[]): Section[] {
  const trouvees: Section[] = [];
  let clos: string | null = null;
  lignes.forEach((ligne, i) => {
    const barriere = /^[ \t]*(```|~~~)/.exec(ligne);
    if (barriere) {
      if (clos === null) clos = barriere[1]!;
      else if (clos === barriere[1]) clos = null;
      return;
    }
    if (clos !== null) return;
    const m = TITRE.exec(ligne);
    if (m) {
      trouvees.push({ niveau: m[1]!.length, titre: m[2]!, debut: i, fin: lignes.length, parent: null });
    }
  });
  trouvees.forEach((section, i) => {
    const suivante = trouvees.slice(i + 1).find((autre) => autre.niveau <= section.niveau);
    section.fin = suivante ? suivante.debut : lignes.length;
    section.parent =
      trouvees
        .slice(0, i)
        .reverse()
        .find((autre) => autre.niveau < section.niveau && autre.niveau >= 2) ?? null;
  });
  return trouvees;
}

/** Libellé court d'une section parente : « Exercice 2 — Séries » → « Exercice 2 ». */
function courtParent(titre: string): string {
  return titre.split(/\s+[—–:-]\s+|\s*[—–:]\s*/)[0]!.trim() || titre;
}

/** Libellé qualifié par la section parente, pour une question en double. */
function qualifie(s: Section): string {
  return s.parent ? `${courtParent(s.parent.titre)} > ${s.titre}` : s.titre;
}

/** Clés présentes plusieurs fois parmi les sections de niveau ≥ 2. */
function clesEnDouble(toutes: readonly Section[]): Set<string> {
  const vues = new Map<string, number>();
  for (const s of toutes) {
    const cle = cleQuestion(s.titre);
    if (cle) vues.set(cle, (vues.get(cle) ?? 0) + 1);
  }
  return new Set([...vues].filter(([, n]) => n > 1).map(([cle]) => cle));
}

/**
 * « Exercice 2 Q3 », « Exercice 2, question 3 », « Exercice 2 > Question 3 » →
 * `{ parent: "Exercice 2", question: "Q3" }` ; une demande simple → `null`.
 */
export function decouperDemande(demande: string): { parent: string; question: string } | null {
  const explicite = /^(.*\S)\s*[>›»,;]\s*(\S.*)$/.exec(demande);
  const implicite = /^(.*\S)\s+((?:questions?|q)\s*\.?\s*[0-9ivx].*)$/i.exec(demande);
  const m = explicite ?? implicite;
  if (!m || !cleQuestion(m[1]!) || !cleQuestion(m[2]!)) return null;
  return { parent: m[1]!, question: m[2]! };
}

/**
 * Forme comparable d'un numéro ou d'un titre de question : sans accents,
 * sans mise en forme, sans le mot « question » ni ponctuation.
 * « Question 2.a » et « 2a » donnent tous deux `2a`.
 */
export function cleQuestion(texte: string): string {
  return texte
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .replace(/\$[^$]*\$/g, "")
    .replace(/[*_`]/g, "")
    .replace(/\bquestions?\b|\bq(?=\s*\d)/g, "")
    .replace(/[^a-z0-9]/g, "");
}

/** Titres de niveau 2 à 4 : la liste proposée au client pour choisir une question. */
export function sommaire(markdown: string): EntreeSommaire[] {
  const toutes = sections(markdown.split("\n")).filter((s) => s.niveau >= 2);
  const doubles = clesEnDouble(toutes);
  return toutes
    .filter((s) => s.niveau <= 4)
    .slice(0, MAX_SOMMAIRE)
    .map((s) => {
      const cle = cleQuestion(s.titre);
      // En double (numérotation qui repart à 1 par exercice) : la demande à passer
      // porte la section parente, « Exercice 2 > Question 1 ».
      const question = doubles.has(cle) && s.parent ? qualifie(s) : cle;
      return { niveau: s.niveau, titre: s.titre, question };
    });
}

export type Extrait =
  | { ok: true; texte: string; titres: string[] }
  | { ok: false; sommaire: EntreeSommaire[] };

/**
 * Vrai si `autre` commence par `cle` sans couper un nombre (`2` prend `2a`, jamais `20`),
 * arabe ou romain : « Partie I » ne prend pas « Partie II » (corrigés de dissertation,
 * docs/CORRIGES.md, `### Partie I — …`).
 */
function prolonge(autre: string, cle: string): boolean {
  if (autre.length <= cle.length || !autre.startsWith(cle)) return false;
  const finCle = cle.charAt(cle.length - 1);
  const suite = autre.charAt(cle.length);
  if (/[0-9]/.test(finCle) && /[0-9]/.test(suite)) return false;
  return !(/[ivx]/.test(finCle) && /[ivx]/.test(suite));
}

/**
 * Sections dont le titre porte la question demandée, avec leurs sous-sections.
 * Égalité d'abord (`2a` ne prend que 2a) ; sinon préfixe (`2` prend 2a et 2b).
 * Aucune correspondance : on rend le sommaire pour que le client choisisse.
 */
export function extraireQuestion(markdown: string, demande: string): Extrait {
  const lignes = markdown.split("\n");
  const toutes = sections(lignes).filter((s) => s.niveau >= 2);
  if (!cleQuestion(demande)) return { ok: false, sommaire: sommaire(markdown) };

  const choisir = (candidates: readonly Section[], cle: string): Section[] => {
    const exactes = candidates.filter((s) => cleQuestion(s.titre) === cle);
    return exactes.length > 0
      ? exactes
      : candidates.filter((s) => prolonge(cleQuestion(s.titre), cle));
  };
  // Demande qualifiée par la section parente (« Exercice 2 Q3 ») : seules les questions
  // sous cet exercice ; sinon (ou sans résultat) la demande entière (« Partie II », « 2a »).
  let retenues: Section[] = [];
  const decoupe = decouperDemande(demande);
  if (decoupe) {
    const parents = choisir(toutes, cleQuestion(decoupe.parent));
    const sous = toutes.filter((s) => {
      for (let a = s.parent; a; a = a.parent) if (parents.includes(a)) return true;
      return false;
    });
    retenues = choisir(sous, cleQuestion(decoupe.question));
  }
  if (retenues.length === 0) retenues = choisir(toutes, cleQuestion(demande));
  if (retenues.length === 0) return { ok: false, sommaire: sommaire(markdown) };

  // Une section déjà couverte par une retenue plus large n'est pas répétée.
  const racines = retenues.filter(
    (s) => !retenues.some((autre) => autre !== s && autre.debut <= s.debut && s.fin <= autre.fin),
  );
  const texte = racines.map((s) => lignes.slice(s.debut, s.fin).join("\n").trim()).join("\n\n");
  const doubles = clesEnDouble(toutes);
  const titres = racines.map((s) =>
    doubles.has(cleQuestion(s.titre)) && s.parent ? qualifie(s) : s.titre,
  );
  return { ok: true, texte, titres };
}

export type Borne = { texte: string; tronque: boolean; totalCaracteres: number };

/** Coupe à `max` caractères, sur une fin de ligne si possible. */
export function borner(texte: string, max: number = MAX_CARACTERES): Borne {
  if (texte.length <= max) return { texte, tronque: false, totalCaracteres: texte.length };
  const coupe = texte.lastIndexOf("\n", max);
  const fin = coupe > max * 0.5 ? coupe : max;
  return { texte: texte.slice(0, fin), tronque: true, totalCaracteres: texte.length };
}
