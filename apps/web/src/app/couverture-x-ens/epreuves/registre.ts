import { createHash } from "node:crypto";

const colonnes = [
  "identifiant", "session", "modalité", "concours ou banque", "matière", "couverture GitHub",
  "site", "contrôle positif UTC", "intervention", "modèle", "effort", "vitesse", "sujet",
  "dossier GitHub", "fiche du site",
] as const;

export type Epreuve = Record<typeof colonnes[number], string> & { épreuve?: string; filière?: string };

/** Les guillemets du format TSV protègent les tabulations, les sauts de ligne et les guillemets doubles. */
export function lireEpreuves(texte: string): Epreuve[] {
  const lignes: string[][] = [];
  let ligne: string[] = [], champ = "", entreGuillemets = false;
  for (let i = 0; i < texte.length; i++) {
    const c = texte[i];
    if (c === '"') {
      if (entreGuillemets && texte[i + 1] === '"') { champ += '"'; i++; }
      else entreGuillemets = !entreGuillemets;
    } else if (!entreGuillemets && c === "\t") {
      ligne.push(champ); champ = "";
    } else if (!entreGuillemets && c === "\n") {
      ligne.push(champ.replace(/\r$/, "")); lignes.push(ligne); ligne = []; champ = "";
    } else {
      champ += c;
    }
  }
  if (entreGuillemets) throw new Error("Champ TSV incomplet");
  if (champ || ligne.length) lignes.push([...ligne, champ.replace(/\r$/, "")]);
  const entete = lignes.shift();
  if (!entete || !colonnes.every((c) => entete.includes(c))) throw new Error("Colonnes du bilan manquantes");
  return lignes.map((champs) => {
    if (champs.length !== entete.length) throw new Error("Ligne du bilan incomplète");
    return Object.fromEntries(entete.map((c, i) => [c, champs[i]])) as Epreuve;
  });
}

export async function chargerEpreuves(fichier: string, blob?: string): Promise<Epreuve[] | null> {
  if (!/^\d{4}-\d{2}-\d{2}\.tsv$/.test(fichier) || (blob && !/^[0-9a-f]{40}$/.test(blob))) return null;
  const brut = `https://raw.githubusercontent.com/knoel99/corriges-concours/master/campagnes/x-ens/bilans/${fichier}`;
  const urls = blob
    ? [`${brut}?version=${blob}`, `https://api.github.com/repos/knoel99/corriges-concours/git/blobs/${blob}`]
    : [brut];
  for (const url of urls) {
    try {
      const reponse = await fetch(url, {
        headers: { Accept: "application/vnd.github.raw+json" },
        next: { revalidate: 300 }, signal: AbortSignal.timeout(7000),
      });
      if (!reponse.ok) continue;
      const corps = Buffer.from(await reponse.arrayBuffer());
      if (blob && createHash("sha1").update(`blob ${corps.length}\0`).update(corps).digest("hex") !== blob) continue;
      return lireEpreuves(corps.toString("utf8"));
    } catch {
      // Le fichier figé reste accessible par son identifiant Git si le tableau du jour a changé.
    }
  }
  return null;
}
