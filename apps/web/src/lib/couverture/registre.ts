import { createHash } from "node:crypto";
import { estMp3 } from "../affichageFiche.ts";
import { motsRecherche, normaliser } from "../recherche.ts";
import { slugValide } from "../slug.ts";
import { requeteHttp } from "../../serveur/httpClient.ts";

const colonnes = [
  "identifiant",
  "session",
  "modalité",
  "concours ou banque",
  "matière",
  "couverture GitHub",
  "site",
  "contrôle positif UTC",
  "intervention",
  "modèle",
  "effort",
  "vitesse",
  "sujet",
  "dossier GitHub",
  "fiche du site",
] as const;

export type Epreuve = Record<(typeof colonnes)[number], string> & {
  épreuve?: string;
  filière?: string;
  rapport?: string;
  enregistrement?: string;
  notice?: string;
  "sessions IA"?: string;
  "historique éditorial"?: string;
  "contrôle des fichiers UTC"?: string;
};

export function sourcesEpreuve({
  sujet,
  enregistrement,
  rapport,
  notice,
}: Pick<Epreuve, "sujet" | "enregistrement" | "rapport" | "notice">) {
  const liens: { url: string; libelle: string }[] = [];
  if (sujet.startsWith("https://")) {
    const audio = sujet === enregistrement || estMp3(sujet);
    liens.push({ url: sujet, libelle: audio ? "Sujet audio (MP3)" : "Sujet" });
  }
  if (enregistrement?.startsWith("https://") && enregistrement !== sujet) {
    liens.push({ url: enregistrement, libelle: "Enregistrement (MP3)" });
  }
  if (rapport?.startsWith("https://")) liens.push({ url: rapport, libelle: "Rapport du jury" });
  if (notice?.startsWith("https://")) liens.push({ url: notice, libelle: "Notice d’admission" });
  return liens;
}

export function controleFichiers(epreuve: Epreuve): string | null {
  const date = epreuve["contrôle des fichiers UTC"];
  if (!date || !epreuve["dossier GitHub"] || !slugValide(epreuve.identifiant)) return null;
  return Number.isFinite(Date.parse(date)) ? date : null;
}

export type Groupe = { matiere?: string; banque?: string; modalite?: string };

export function groupeDemande(params: Record<string, string | string[] | undefined>): Groupe {
  const groupe: Groupe = {};
  for (const cle of ["matiere", "banque", "modalite"] as const) {
    const valeur = params[cle];
    if (typeof valeur === "string" && valeur.trim()) groupe[cle] = valeur.trim().slice(0, 160);
  }
  return groupe;
}

export function duGroupe(epreuve: Epreuve, groupe: Groupe): boolean {
  return (
    (!groupe.matiere || epreuve.matière === groupe.matiere) &&
    (!groupe.banque || epreuve["concours ou banque"] === groupe.banque) &&
    (!groupe.modalite || epreuve.modalité === groupe.modalite)
  );
}

export function chercherEpreuves(epreuves: Epreuve[], recherche: string): Epreuve[] {
  const identifiant = recherche.trim().toLowerCase();
  if (!identifiant) return epreuves;
  const exacte = epreuves.find((e) => e.identifiant === identifiant);
  if (exacte) return [exacte];

  const mots = motsRecherche(recherche);
  const sessions = mots.filter((mot) => /^\d{4}$/.test(mot));
  const termes = mots.filter((mot) => !/^\d{4}$/.test(mot));
  return epreuves.filter((e) => {
    if (!sessions.every((annee) => annee === e.session)) return false;
    const texte = normaliser(
      [
        e.identifiant,
        e.épreuve,
        e.filière,
        e["concours ou banque"],
        e.modalité,
        e.matière,
        e["couverture GitHub"],
        e.site,
        e.intervention,
        e.modèle,
        e.effort,
        e.vitesse,
        e["sessions IA"],
        e["historique éditorial"],
      ].join(" "),
    );
    return termes.every((terme) => texte.includes(terme));
  });
}

/** Les guillemets du format TSV protègent les tabulations, les sauts de ligne et les guillemets doubles. */
export function lireEpreuves(texte: string): Epreuve[] {
  const lignes: string[][] = [];
  let ligne: string[] = [];
  let champ = "";
  let entreGuillemets = false;
  let debut = 0;
  for (let i = 0; i < texte.length; i++) {
    const c = texte[i];
    if (c === '"') {
      champ += texte.slice(debut, i);
      if (entreGuillemets && texte[i + 1] === '"') {
        champ += '"';
        i++;
      } else {
        entreGuillemets = !entreGuillemets;
      }
      debut = i + 1;
    } else if (!entreGuillemets && c === "\t") {
      ligne.push(champ + texte.slice(debut, i));
      champ = "";
      debut = i + 1;
    } else if (!entreGuillemets && c === "\n") {
      ligne.push((champ + texte.slice(debut, i)).replace(/\r$/, ""));
      lignes.push(ligne);
      ligne = [];
      champ = "";
      debut = i + 1;
    }
  }
  if (entreGuillemets) throw new Error("Champ TSV incomplet");
  champ += texte.slice(debut);
  if (champ || ligne.length) lignes.push([...ligne, champ.replace(/\r$/, "")]);
  const entete = lignes.shift();
  if (!entete || !colonnes.every((c) => entete.includes(c))) throw new Error("Colonnes du bilan manquantes");
  return lignes.map((champs) => {
    if (champs.length !== entete.length) throw new Error("Ligne du bilan incomplète");
    return Object.fromEntries(entete.map((c, i) => [c, champs[i]])) as Epreuve;
  });
}

const DUREE_REGISTRE_MS = 5 * 60_000;
let versionEnMemoire:
  | { blob: string; expireA: number; lecture: Promise<Epreuve[] | null>; minuterie?: ReturnType<typeof setTimeout> }
  | undefined;

export type LecteurUrl = (url: string) => Promise<Buffer | null>;

async function lireViaHttp(url: string): Promise<Buffer | null> {
  const reponse = await requeteHttp(url, {
    headers: { Accept: "application/vnd.github.raw+json" },
    delaiMs: 7000,
  });
  return reponse.status >= 200 && reponse.status < 300 ? reponse.corps : null;
}

export async function chargerEpreuves(
  fichier: string,
  blob?: string,
  lire: LecteurUrl = lireViaHttp,
): Promise<Epreuve[] | null> {
  if (!/^\d{4}-\d{2}-\d{2}\.tsv$/.test(fichier) || (blob && !/^[0-9a-f]{40}$/.test(blob))) return null;
  if (!blob) return telechargerEpreuves(fichier, undefined, lire);
  const maintenant = Date.now();
  if (versionEnMemoire?.blob === blob && maintenant < versionEnMemoire.expireA) return versionEnMemoire.lecture;

  if (versionEnMemoire?.minuterie) clearTimeout(versionEnMemoire.minuterie);
  const version: NonNullable<typeof versionEnMemoire> = {
    blob,
    expireA: maintenant + DUREE_REGISTRE_MS,
    lecture: telechargerEpreuves(fichier, blob, lire),
  };
  version.minuterie = setTimeout(() => {
    if (versionEnMemoire === version) versionEnMemoire = undefined;
  }, DUREE_REGISTRE_MS);
  version.minuterie.unref?.();
  versionEnMemoire = version;
  const epreuves = await version.lecture;
  if (!epreuves && versionEnMemoire === version) {
    clearTimeout(version.minuterie);
    versionEnMemoire = undefined;
  }
  return epreuves;
}

async function telechargerEpreuves(fichier: string, blob: string | undefined, lire: LecteurUrl): Promise<Epreuve[] | null> {
  const brut = `https://raw.githubusercontent.com/knoel99/corriges-concours/master/campagnes/x-ens/bilans/${fichier}`;
  const urls = blob
    ? [`${brut}?version=${blob}`, `https://api.github.com/repos/knoel99/corriges-concours/git/blobs/${blob}`]
    : [brut];
  for (const url of urls) {
    try {
      const corps = await lire(url);
      if (!corps) continue;
      if (blob && createHash("sha1").update(`blob ${corps.length}\0`).update(corps).digest("hex") !== blob) continue;
      return lireEpreuves(corps.toString("utf8"));
    } catch {
      // Le fichier figé reste accessible par son identifiant Git si le tableau du jour a changé.
    }
  }
  return null;
}
