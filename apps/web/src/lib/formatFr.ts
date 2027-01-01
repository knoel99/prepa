/**
 * Formatage et tri français purs (nombres, dates UTC / Europe-Paris, listes, collation)
 * sans instancier les tables ICU de Node (`Intl.*`), économisant ~6 Mio de RAM au runtime.
 */

const MOIS_COURTS = [
  "janv.",
  "févr.",
  "mars",
  "avr.",
  "mai",
  "juin",
  "juil.",
  "août",
  "sept.",
  "oct.",
  "nov.",
  "déc.",
] as const;

const MOIS_LONGS = [
  "janvier",
  "février",
  "mars",
  "avril",
  "mai",
  "juin",
  "juillet",
  "août",
  "septembre",
  "octobre",
  "novembre",
  "décembre",
] as const;

const JOURS_LONGS = ["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"] as const;

const ESPACE_FINE = "\u202f";
const ESPACE_INSECABLE = "\u00a0";

/** Formate un nombre à la française (séparateur `\u202f`, virgule décimale). */
export function fmtNombreFr(valeur: number, maxDec = 3, minDec = 0): string {
  if (!Number.isFinite(valeur)) return String(valeur);
  const negatif = valeur < 0;
  const abs = Math.abs(valeur);
  const facteur = 10 ** maxDec;
  const arrondi = Math.round(abs * facteur) / facteur;
  const fixe = arrondi.toFixed(maxDec);
  const parties = fixe.split(".");
  const entier = parties[0] ?? "0";
  let dec = parties[1] ?? "";
  if (maxDec > minDec) {
    let fin = dec.length;
    while (fin > minDec && dec[fin - 1] === "0") fin -= 1;
    dec = dec.slice(0, fin);
  }
  const groupes = entier.replace(/\B(?=(\d{3})+(?!\d))/g, ESPACE_FINE);
  const signe = negatif && arrondi !== 0 ? "-" : "";
  return dec ? `${signe}${groupes},${dec}` : `${signe}${groupes}`;
}

export function fmtEurosFr(valeur: number): string {
  return `${fmtNombreFr(valeur, 2, 2)}${ESPACE_INSECABLE}€`;
}

export function fmtDollarsFr(valeur: number): string {
  return `${fmtNombreFr(valeur, 2, 2)}${ESPACE_INSECABLE}$US`;
}

export function fmtPourcentFr(ratio: number): string {
  return `${fmtNombreFr(Math.round(ratio * 100), 0)}${ESPACE_INSECABLE}%`;
}

export function fmtDateCourteUtc(date: Date): string {
  return `${date.getUTCDate()} ${MOIS_COURTS[date.getUTCMonth()]}`;
}

export function fmtDateLongueUtc(date: Date): string {
  return `${date.getUTCDate()} ${MOIS_LONGS[date.getUTCMonth()]} ${date.getUTCFullYear()}`;
}

export function fmtDateCompleteUtc(date: Date): string {
  return `${JOURS_LONGS[date.getUTCDay()]} ${fmtDateLongueUtc(date)}`;
}

/** Décalage horaire d'Europe/Paris en minutes (+60 hiver, +120 été : règle UE mars/octobre). */
function decalageParisMinutes(date: Date): number {
  const annee = date.getUTCFullYear();
  // Dernier dimanche de mars à 01:00 UTC
  const finMars = new Date(Date.UTC(annee, 2, 31, 1, 0, 0));
  const debutEte = Date.UTC(annee, 2, 31 - finMars.getUTCDay(), 1, 0, 0);
  // Dernier dimanche d'octobre à 01:00 UTC
  const finOct = new Date(Date.UTC(annee, 9, 31, 1, 0, 0));
  const finEte = Date.UTC(annee, 9, 31 - finOct.getUTCDay(), 1, 0, 0);
  const ts = date.getTime();
  return ts >= debutEte && ts < finEte ? 120 : 60;
}

const pad2 = (n: number) => (n < 10 ? `0${n}` : String(n));

export function fmtDateParisLong(date: Date): string {
  const loc = new Date(date.getTime() + decalageParisMinutes(date) * 60_000);
  return `${loc.getUTCDate()} ${MOIS_LONGS[loc.getUTCMonth()]} ${loc.getUTCFullYear()} à ${pad2(loc.getUTCHours())}:${pad2(loc.getUTCMinutes())}`;
}

export function fmtDateParisCourt(date: Date): string {
  const loc = new Date(date.getTime() + decalageParisMinutes(date) * 60_000);
  return `${pad2(loc.getUTCDate())}/${pad2(loc.getUTCMonth() + 1)}/${loc.getUTCFullYear()} ${pad2(loc.getUTCHours())}:${pad2(loc.getUTCMinutes())}`;
}

/** Équivalent de `new Intl.ListFormat("fr", { type: "conjunction" }).format(items)`. */
export function fmtListeFr(elements: readonly string[]): string {
  if (elements.length === 0) return "";
  if (elements.length === 1) return elements[0]!;
  if (elements.length === 2) return `${elements[0]} et ${elements[1]}`;
  return `${elements.slice(0, -1).join(", ")} et ${elements[elements.length - 1]}`;
}

/** Comparaison lexicographique ASCII rapide (slugs, dates ISO, années). */
export function comparerAscii(a: string, b: string): number {
  return a < b ? -1 : a > b ? 1 : 0;
}

function clePrimaireFr(s: string): string {
  return s
    .replace(/œ/g, "oe")
    .replace(/Œ/g, "oe")
    .replace(/æ/g, "ae")
    .replace(/Æ/g, "ae")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
}

const cacheBaseFr = new Map<string, string>();
function baseFr(s: string): string {
  const vu = cacheBaseFr.get(s);
  if (vu !== undefined) return vu;
  const cle = clePrimaireFr(s);
  if (cacheBaseFr.size >= 4_000) cacheBaseFr.clear();
  cacheBaseFr.set(s, cle);
  return cle;
}

function estChiffre(code: number): boolean {
  return code >= 48 && code <= 57;
}

/**
 * Équivalent sans ICU de `Intl.Collator("fr", { sensitivity: "base", numeric: true })`.
 * Ignore casse et accents, déplie `œ`/`æ`, compare numériquement les suites de chiffres.
 */
export function comparerFrBaseNum(a: string, b: string): number {
  if (a === b) return 0;
  const ka = baseFr(a);
  const kb = baseFr(b);
  if (ka === kb) return 0;
  let ia = 0;
  let ib = 0;
  const la = ka.length;
  const lb = kb.length;
  while (ia < la && ib < lb) {
    const ca = ka.charCodeAt(ia);
    const cb = kb.charCodeAt(ib);
    if (estChiffre(ca) && estChiffre(cb)) {
      let ja = ia;
      while (ja < la && estChiffre(ka.charCodeAt(ja))) ja += 1;
      let jb = ib;
      while (jb < lb && estChiffre(kb.charCodeAt(jb))) jb += 1;
      // Ignore les zéros de tête pour comparer la valeur numérique.
      let sa = ia;
      while (sa < ja - 1 && ka.charCodeAt(sa) === 48) sa += 1;
      let sb = ib;
      while (sb < jb - 1 && kb.charCodeAt(sb) === 48) sb += 1;
      const na = ja - sa;
      const nb = jb - sb;
      if (na !== nb) return na - nb;
      for (let k = 0; k < na; k += 1) {
        const d = ka.charCodeAt(sa + k) - kb.charCodeAt(sb + k);
        if (d !== 0) return d;
      }
      ia = ja;
      ib = jb;
      continue;
    }
    if (ca !== cb) return ca - cb;
    ia += 1;
    ib += 1;
  }
  return la - lb;
}

/**
 * Équivalent sans ICU de `Intl.Collator("fr")` : ordre alphabétique français
 * (base sans accent ni casse, puis accents, puis minuscule avant majuscule).
 */
export function comparerFr(a: string, b: string): number {
  if (a === b) return 0;
  const ka = baseFr(a);
  const kb = baseFr(b);
  if (ka !== kb) return ka < kb ? -1 : 1;
  // Départage secondaire (accents, ligatures) puis tertiaire (minuscule avant majuscule).
  const la = a.toLowerCase();
  const lb = b.toLowerCase();
  if (la !== lb) {
    const na = la.normalize("NFD");
    const nb = lb.normalize("NFD");
    if (na !== nb) return na < nb ? -1 : 1;
    return la < lb ? -1 : 1;
  }
  // Même texte en minuscules : minuscule avant majuscule (ordre ICU français).
  for (let i = 0; i < Math.min(a.length, b.length); i += 1) {
    const ca = a[i]!;
    const cb = b[i]!;
    if (ca !== cb) {
      const aMin = ca === ca.toLowerCase();
      const bMin = cb === cb.toLowerCase();
      if (aMin !== bMin) return aMin ? -1 : 1;
      return ca < cb ? -1 : 1;
    }
  }
  return a.length - b.length;
}
