/**
 * Décodeur en streaming et représentation compacte de l'instantané JSON du catalogue
 * (`GET /api/catalog/instantane/`).
 *
 * - Streaming : extrait et décode chaque fiche une par une depuis le flux gzip/UTF-8
 *   sans jamais garder la chaîne JSON complète (~3,5 Mio) en mémoire.
 * - Compactage : interne les chaînes répétées (concours, filière, matière, disciplines)
 *   et tasse les 8 drapeaux booléens dans un entier bitfield sur un prototype léger.
 *   Les 7 620 fiches occupent ainsi ~4–5 Mio au lieu de ~22 Mio.
 */
import type { Readable } from "node:stream";
import type { FicheInstantane } from "../lib/recherche.ts";

const B_SUJET = 1;
const B_APERCU_SUJET = 2;
const B_APERCU_CORRIGE = 4;
const B_RAPPORT = 8;
const B_CORRIGE_BRUT = 16;
const B_CORRIGE_GUIDE = 32;
const B_CORRIGE_RELU = 64;
const B_COPIE_IA = 128;

const VIDE: readonly string[] = Object.freeze([]);

class FicheCompacte implements FicheInstantane {
  slug: string;
  concours: string;
  filiere: string;
  filiere_libelle: string;
  matiere: string;
  matiere_libelle: string;
  disciplines?: string[];
  annee: number;
  ajoute_le?: string;
  private readonly _f: number;

  constructor(
    slug: string,
    concours: string,
    filiere: string,
    filiereLibelle: string,
    matiere: string,
    matiereLibelle: string,
    disciplines: string[] | undefined,
    annee: number,
    ajouteLe: string | undefined,
    drapeaux: number,
  ) {
    this.slug = slug;
    this.concours = concours;
    this.filiere = filiere;
    this.filiere_libelle = filiereLibelle;
    this.matiere = matiere;
    this.matiere_libelle = matiereLibelle;
    if (disciplines !== undefined) this.disciplines = disciplines;
    this.annee = annee;
    if (ajouteLe !== undefined) this.ajoute_le = ajouteLe;
    this._f = drapeaux;
  }

  get sujet(): boolean {
    return (this._f & B_SUJET) !== 0;
  }
  get apercu_sujet(): boolean {
    return (this._f & B_APERCU_SUJET) !== 0;
  }
  get apercu_corrige(): boolean {
    return (this._f & B_APERCU_CORRIGE) !== 0;
  }
  get rapport(): boolean {
    return (this._f & B_RAPPORT) !== 0;
  }
  get corrige_brut(): boolean {
    return (this._f & B_CORRIGE_BRUT) !== 0;
  }
  get corrige_guide(): boolean {
    return (this._f & B_CORRIGE_GUIDE) !== 0;
  }
  get corrige_relu(): boolean {
    return (this._f & B_CORRIGE_RELU) !== 0;
  }
  get copie_ia(): boolean {
    return (this._f & B_COPIE_IA) !== 0;
  }
}

function compacterFiche(
  brut: Record<string, unknown>,
  interner: (s: string) => string,
  internerDisc: (d: unknown) => string[] | undefined,
): FicheInstantane {
  let f = 0;
  if (brut.sujet) f |= B_SUJET;
  if (brut.apercu_sujet) f |= B_APERCU_SUJET;
  if (brut.apercu_corrige) f |= B_APERCU_CORRIGE;
  if (brut.rapport) f |= B_RAPPORT;
  if (brut.corrige_brut) f |= B_CORRIGE_BRUT;
  if (brut.corrige_guide) f |= B_CORRIGE_GUIDE;
  if (brut.corrige_relu) f |= B_CORRIGE_RELU;
  if (brut.copie_ia) f |= B_COPIE_IA;
  return new FicheCompacte(
    String(brut.slug ?? ""),
    interner(String(brut.concours ?? "")),
    interner(String(brut.filiere ?? "")),
    interner(String(brut.filiere_libelle ?? "")),
    interner(String(brut.matiere ?? "")),
    interner(String(brut.matiere_libelle ?? "")),
    internerDisc(brut.disciplines),
    Number(brut.annee ?? 0),
    typeof brut.ajoute_le === "string" ? interner(brut.ajoute_le) : undefined,
    f,
  );
}

/**
 * Lit un flux JSON d'instantané `{"version": 1, "fiches": [...]}` et renvoie les
 * fiches compactées, ou `null` si la version est incompatible ou le JSON invalide.
 */
export async function lireInstantaneStream(flux: Readable): Promise<FicheInstantane[] | null> {
  const chaines = new Map<string, string>();
  const groupesDisc = new Map<string, string[]>();
  const interner = (s: string): string => {
    let v = chaines.get(s);
    if (v === undefined) {
      v = s;
      chaines.set(s, v);
    }
    return v;
  };
  const internerDisc = (d: unknown): string[] | undefined => {
    if (!Array.isArray(d)) return undefined;
    if (d.length === 0) return VIDE as string[];
    const cle = d.join("\0");
    let v = groupesDisc.get(cle);
    if (v === undefined) {
      v = d.map((x) => interner(String(x)));
      groupesDisc.set(cle, v);
    }
    return v;
  };

  const fiches: FicheInstantane[] = [];
  let versionOk = false;
  let dansFiches = false;
  let finiFiches = false;
  let profondeur = 0;
  let dansChaine = false;
  let echappe = false;
  let enTete = "";
  let tamponObjet = "";

  const decoder = new TextDecoder("utf-8");

  const traiterTexte = (morceau: string) => {
    let i = 0;
    if (!dansFiches) {
      enTete += morceau;
      const mVer = /"version"\s*:\s*(\d+)/.exec(enTete);
      if (mVer) versionOk = mVer[1] === "1";
      const idx = enTete.indexOf('"fiches"');
      if (idx === -1) {
        if (enTete.length > 4096) enTete = enTete.slice(-2048);
        return;
      }
      const crochet = enTete.indexOf("[", idx + 8);
      if (crochet === -1) return;
      dansFiches = true;
      morceau = enTete.slice(crochet + 1);
      enTete = "";
      i = 0;
    }

    if (finiFiches) {
      if (!versionOk) {
        enTete += morceau;
        const mVer = /"version"\s*:\s*(\d+)/.exec(enTete);
        if (mVer) versionOk = mVer[1] === "1";
      }
      return;
    }

    let debutSlice = profondeur > 0 ? 0 : -1;
    for (; i < morceau.length; i += 1) {
      const c = morceau.charCodeAt(i);
      if (dansChaine) {
        if (echappe) {
          echappe = false;
        } else if (c === 92) {
          echappe = true;
        } else if (c === 34) {
          dansChaine = false;
        }
        continue;
      }
      if (c === 34) {
        dansChaine = true;
        continue;
      }
      if (c === 123) {
        if (profondeur === 0) {
          tamponObjet = "";
          debutSlice = i;
        }
        profondeur += 1;
      } else if (c === 125) {
        profondeur -= 1;
        if (profondeur === 0) {
          const brutJson = tamponObjet + morceau.slice(debutSlice, i + 1);
          tamponObjet = "";
          debutSlice = -1;
          const obj = JSON.parse(brutJson) as Record<string, unknown>;
          fiches.push(compacterFiche(obj, interner, internerDisc));
        }
      } else if (c === 93 && profondeur === 0) {
        finiFiches = true;
        if (!versionOk) {
          enTete = morceau.slice(i + 1);
          const mVer = /"version"\s*:\s*(\d+)/.exec(enTete);
          if (mVer) versionOk = mVer[1] === "1";
        }
        return;
      }
    }
    if (profondeur > 0 && debutSlice >= 0) {
      tamponObjet += morceau.slice(debutSlice);
    }
  };

  for await (const morceau of flux) {
    const texte = typeof morceau === "string" ? morceau : decoder.decode(morceau as Buffer, { stream: true });
    traiterTexte(texte);
  }
  const reste = decoder.decode();
  if (reste) traiterTexte(reste);

  // Libère les tables temporaires d'interning.
  chaines.clear();
  groupesDisc.clear();

  return versionOk && finiFiches ? fiches : null;
}
