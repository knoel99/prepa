import assert from "node:assert/strict";
import { readFileSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { describe, it } from "node:test";
import { fileURLToPath } from "node:url";

import {
  FICHIER_SUJET_EXEMPLE,
  HREF_CONNEXION_ENTRAINEMENT,
  HREF_INSCRIPTION_ENTRAINEMENT,
  PROMESSE_APERCU,
  SLUG_SUJET_EXEMPLE,
  apercuDepuis,
  apercuSujetExemple,
  lireSujetExemple,
} from "./apercuEntrainement.ts";
import { htmlCopie } from "./htmlCopie.ts";

function balisesLien(source: string): string[] {
  return [...source.matchAll(/<Link\b[^>]*>/g)].map((trouve) => trouve[0]);
}

function fichiersTsx(racine: string): string[] {
  const trouves: string[] = [];
  for (const entree of readdirSync(racine)) {
    if (entree === "node_modules" || entree === ".next") continue;
    const chemin = join(racine, entree);
    if (statSync(chemin).isDirectory()) trouves.push(...fichiersTsx(chemin));
    else if (entree.endsWith(".tsx")) trouves.push(chemin);
  }
  return trouves;
}

describe("aperçu anonyme", () => {
  const markdown = lireSujetExemple();
  const apercu = apercuSujetExemple();

  it("reprend un préfixe exact du sujet de démonstration, coupé avant la question 2", () => {
    assert.equal(markdown.startsWith(apercu.extrait.trimEnd()), true);
    assert.ok(apercu.extrait.length < markdown.length);
    assert.equal(apercu.extrait.includes("Question 2"), false);
    assert.match(apercu.extrait, /\*\*Question 1\.\*\*/);
    assert.match(apercu.extrait, /matrice de Gram/);
    const suite = markdown.slice(apercu.extrait.trimEnd().length).trimStart();
    assert.match(suite, /^\*\*Question 2a\.\*\*/);
    assert.equal(apercu.titre, "Épreuve de Mathématiques A — Démo MP 2024");
    assert.equal(apercu.slug, SLUG_SUJET_EXEMPLE);
    assert.equal(apercu.fichier, FICHIER_SUJET_EXEMPLE);
    assert.match(apercu.mention, /Épreuve de Mathématiques A — Démo MP 2024/);
    assert.match(apercu.mention, new RegExp(SLUG_SUJET_EXEMPLE));
  });

  it("rend l'extrait sans erreur KaTeX et sans second h1", () => {
    const html = htmlCopie(apercu.extrait);
    assert.equal(html.includes("katex-error"), false);
    assert.equal(html.includes("<h1"), false);
    assert.match(html, /Question 1/);
    assert.match(html, /class="katex/);
  });

  it("refuse un markdown qui n'est pas le sujet source", () => {
    assert.throws(() => apercuDepuis("# Titre\n\nSans question suivante.\n"), /question 2/);
  });

  it("promet l'inscription et revient sur /entrainement", () => {
    assert.equal(PROMESSE_APERCU.endsWith("."), true);
    assert.equal(PROMESSE_APERCU.includes("."), true);
    assert.equal(PROMESSE_APERCU.split(".").filter((phrase) => phrase.trim()).length, 1);
    assert.equal(HREF_INSCRIPTION_ENTRAINEMENT, "/compte/inscription?ensuite=/entrainement");
    assert.equal(HREF_CONNEXION_ENTRAINEMENT, "/compte/connexion?ensuite=/entrainement");
  });

  it("ne déclenche aucune lecture réseau dans le module d'aperçu", () => {
    const source = readFileSync(new URL("./apercuEntrainement.ts", import.meta.url), "utf8");
    assert.equal(source.includes("fetch("), false);
    assert.equal(source.includes("genererSujet"), false);
    assert.equal(source.includes("openrouter"), false);
    const composant = readFileSync(new URL("../app/entrainement/apercu.tsx", import.meta.url), "utf8");
    assert.equal(composant.includes("fetch("), false);
    assert.equal(composant.includes("chargerListe"), false);
    assert.equal(composant.includes("genererSujet"), false);
  });

  it("coupe le préchargement des liens qui portent ensuite", () => {
    const racine = fileURLToPath(new URL("../", import.meta.url));
    const porteurs = fichiersTsx(racine).flatMap((chemin) =>
      balisesLien(readFileSync(chemin, "utf8"))
        .filter((balise) => balise.includes("ensuite") || balise.includes("HREF_INSCRIPTION") || balise.includes("HREF_CONNEXION"))
        .map((balise) => ({ chemin, balise })),
    );
    assert.ok(porteurs.length >= 2);
    for (const { chemin, balise } of porteurs) {
      assert.match(balise, /prefetch=\{false\}/, chemin);
    }
    const page = readFileSync(new URL("../app/entrainement/page.tsx", import.meta.url), "utf8");
    assert.match(page, /session \? await chargerListe\(\) : null/);
    assert.match(page, /<ApercuAnonyme \/>/);
  });
});
