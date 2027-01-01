import assert from "node:assert/strict";
import test from "node:test";
import { createHash } from "node:crypto";

import { chargerEpreuves, chercherEpreuves, controleFichiers, duGroupe, groupeDemande, lireEpreuves, sourcesEpreuve } from "./registre.ts";

const entete = [
  "identifiant", "session", "modalité", "concours ou banque", "matière", "couverture GitHub", "site",
  "contrôle positif UTC", "intervention", "modèle", "effort", "vitesse", "sujet", "dossier GitHub", "fiche du site",
];

test("relit les signatures et les intitulés protégés d’un bilan TSV", () => {
  const valeurs = ["s", "2025", "écrit", "ENS", "Arts", "Complet", "Édition vérifiée", "", "Révision",
    "GPT-6.2 Astra", "Ultra", "Non renseignée", "https://exemple.fr/s", "", ""];
  const ligne = valeurs.join("\t");
  const [ancien] = lireEpreuves(entete.join("\t") + "\r\n" + ligne + "\r\n");
  assert.equal(ancien!.intervention, "Révision");
  assert.deepEqual(sourcesEpreuve(ancien!), [{ url: ancien!.sujet, libelle: "Sujet" }]);
  assert.equal(ancien!.épreuve, undefined);
  assert.equal(ancien!["sessions IA"], undefined);
  const [avecSession] = lireEpreuves(entete.join("\t") + "\tsessions IA\n" + ligne + "\tastra_maths");
  assert.equal(avecSession!["sessions IA"], "astra_maths");
  const [nouveau] = lireEpreuves(entete.join("\t") + "\tépreuve\n" + ligne + '\t"Peindre ""Paris""\t(oral)\nA/L"');
  assert.equal(nouveau!.épreuve, 'Peindre "Paris"\t(oral)\nA/L');
  assert.equal(nouveau!.vitesse, "Non renseignée");
  assert.equal(controleFichiers(ancien!), null);
  const controle = { ...nouveau!, identifiant: "bel_al_cinema_2017", "dossier GitHub": "https://github.com/knoel99/corriges-concours/", "contrôle des fichiers UTC": "2026-11-25T05:12:42+00:00" };
  assert.equal(controleFichiers(controle), controle["contrôle des fichiers UTC"]);
  assert.equal(controleFichiers({ ...controle, identifiant: "../autre" }), null);
  assert.equal(controleFichiers({ ...controle, "contrôle des fichiers UTC": "" }), null);
  assert.equal(controleFichiers({ ...controle, "dossier GitHub": "" }), null);
  assert.throws(() => lireEpreuves(entete.join("\t") + "\nchamp unique"));
  assert.throws(() => lireEpreuves(entete.join("\t") + '\n"champ inachevé'));
});

test("partage la version Git validée et retente un téléchargement incomplet", async () => {
  const fichier = "2026-11-25.tsv";
  const tableau = (id: string) => entete.join("\t") + "\n" + [id, ...entete.slice(1).map(() => "")].join("\t");
  const hash = (texte: string) => createHash("sha1").update(`blob ${Buffer.byteLength(texte)}\0`).update(texte).digest("hex");
  const original = tableau("original");
  const suivant = tableau("suivant");
  let contenu = original;
  let appels = 0;
  const lire = async () => {
    appels += 1;
    return Buffer.from(contenu, "utf8");
  };

  const origine = hash(original);
  const [a, b] = await Promise.all([chargerEpreuves(fichier, origine, lire), chargerEpreuves(fichier, origine, lire)]);
  assert.equal(a?.[0]?.identifiant, "original");
  assert.strictEqual(a, b);
  assert.strictEqual(await chargerEpreuves(fichier, origine, lire), a);
  assert.equal(appels, 1);

  const nouveau = hash(suivant);
  assert.equal(await chargerEpreuves(fichier, nouveau, lire), null);
  contenu = suivant;
  const c = await chargerEpreuves(fichier, nouveau, lire);
  assert.equal(c?.[0]?.identifiant, "suivant");
  assert.equal(appels, 4);
});

test("présente les sources disponibles sur les fiches avec feuillet, enregistrement ou extrait du jury", () => {
  const sujet = "https://banque.example/feuillet.pdf";
  const enregistrement = "https://banque.example/entretien.MP3?session=2024";
  const rapport = "https://banque.example/rapport.pdf#page=3";
  const jury = { url: rapport, libelle: "Rapport du jury" };
  const son = { url: enregistrement, libelle: "Enregistrement (MP3)" };
  const sujetAudio = { url: enregistrement, libelle: "Sujet audio (MP3)" };

  const champs = entete.map((colonne) => (colonne === "sujet" ? sujet : ""));
  const tableau = [
    [...entete, "enregistrement", "rapport"].join("\t"),
    [...champs, enregistrement, rapport].join("\t"),
  ].join("\n");
  const [ligne] = lireEpreuves(tableau);
  assert.deepEqual(sourcesEpreuve(ligne!), [{ url: sujet, libelle: "Sujet" }, son, jury]);
  assert.deepEqual(sourcesEpreuve({ sujet: "", enregistrement, rapport }), [son, jury]);
  assert.deepEqual(sourcesEpreuve({ sujet: enregistrement, enregistrement }), [sujetAudio]);
  assert.deepEqual(sourcesEpreuve({ sujet: enregistrement }), [sujetAudio]);
  assert.deepEqual(sourcesEpreuve({ sujet: "", rapport }), [jury]);
  assert.deepEqual(sourcesEpreuve({ sujet: "", enregistrement: "http://banque.example/audio.mp3" }), []);
});

test("la notice d’admission peut être la seule source ou accompagner le sujet et le rapport", () => {
  const notice = "https://banque.example/notice.pdf#page=10";
  const sujet = "https://banque.example/sujet.pdf";
  const rapport = "https://banque.example/rapport.pdf";
  const tableau = [
    [...entete, "notice"].join("\t"),
    [...entete.map(() => ""), notice].join("\t"),
  ].join("\n");
  const [ligne] = lireEpreuves(tableau);
  const lien = { url: notice, libelle: "Notice d’admission" };
  assert.deepEqual(sourcesEpreuve(ligne!), [lien]);
  assert.deepEqual(sourcesEpreuve({ sujet, rapport, notice }), [
    { url: sujet, libelle: "Sujet" }, { url: rapport, libelle: "Rapport du jury" }, lien,
  ]);
  assert.deepEqual(sourcesEpreuve({ sujet: "", notice: "http://banque.example/notice.pdf" }), []);
});

test("un groupe du bilan retient sa matière, sa banque et la modalité demandées", () => {
  const valeurs = ["exemple", "2024", "écrit", "ENS", "Mathématiques", "Complet",
    "Édition vérifiée", "", "Rédaction", "GPT-6.2 Astra", "Ultra", "", "", "", ""];
  const [maths] = lireEpreuves(entete.join("\t") + "\n" + valeurs.join("\t"));
  const groupe = groupeDemande({ matiere: " Mathématiques ", banque: "ENS", modalite: "écrit", page: "2" });
  assert.deepEqual(groupe, { matiere: "Mathématiques", banque: "ENS", modalite: "écrit" });
  assert.ok(duGroupe(maths!, groupe));
  assert.ok(!duGroupe({ ...maths!, matière: "Mathématiques + Informatique" }, groupe));
  assert.ok(!duGroupe({ ...maths!, "concours ou banque": "X-ENS" }, groupe));
  assert.ok(!duGroupe({ ...maths!, modalité: "oral" }, groupe));
  assert.ok(duGroupe(maths!, groupeDemande({ matiere: ["a", "b"], banque: " " })));
});

test("une année désigne la session du concours, y compris quand la révision a eu lieu plus tard", () => {
  const valeurs = ["ens_mp_maths-a_2025", "2025", "écrit", "ENS", "Mathématiques", "Partiel",
    "Édition vérifiée", "", "Révision", "GPT-6.2 Astra", "Ultra", "", "", "", ""];
  const [ancienne] = lireEpreuves(entete.join("\t") + "\n" + valeurs.join("\t"));
  const copie = { ...ancienne!, "historique éditorial": "Rédaction · Claude Opus 5.5 · 2026-11-25" };
  const recente = { ...copie, identifiant: "ens_mp_maths-a_2026", session: "2026" };
  const voisine = { ...recente, identifiant: "x-ens_mp_maths-a_2026" };
  const lignes = [copie, recente, voisine];
  assert.deepEqual(chercherEpreuves(lignes, "partiel écrit 2026"), [recente, voisine]);
  assert.deepEqual(chercherEpreuves(lignes, "ENS_MP_MATHS-A_2026"), [recente]);
  assert.deepEqual(chercherEpreuves(lignes, "Claude 2025"), [copie]);
});
