import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import {
  etapesProduction,
  hrefPrompt,
  libelleModePrompt,
  modePrompt,
  texteDocuments,
  urlAbsolueDocument,
  type DocumentPrompt,
} from "./promptPublic.ts";

const DOCS: DocumentPrompt[] = [
  { type: "sujet", libelle: "Sujet officiel (PDF)", url: "/api/catalog/documents/annales/a/sujet.pdf", note: "" },
  { type: "rapport", libelle: "Rapport du jury", url: null, note: "Pas de rapport publié." },
  { type: "programme", libelle: "Programme officiel MP", url: "https://prepas.org/p.pdf", note: "" },
];

describe("onglet Prompt", () => {
  it("adresse l'onglet et la bascule Brut | Guidé comme l'onglet Corrigé IA", () => {
    assert.equal(hrefPrompt("x_mp_maths-a_2026"), "/epreuves/x_mp_maths-a_2026?doc=prompt");
    assert.equal(hrefPrompt("s", "guide"), "/epreuves/s?doc=prompt&mode=guide");
    assert.equal(modePrompt(undefined), "brut");
    assert.equal(modePrompt("guide"), "guide");
    assert.equal(modePrompt("autre"), "brut");
    assert.equal(libelleModePrompt("guide"), "Prompt guidé");
  });

  it("rend une liste de documents copiable, avec des adresses absolues", () => {
    assert.equal(
      urlAbsolueDocument("/api/x.pdf", "https://exemple.fr/"),
      "https://exemple.fr/api/x.pdf",
    );
    assert.equal(urlAbsolueDocument("https://a/b.pdf", "https://exemple.fr"), "https://a/b.pdf");
    assert.equal(
      texteDocuments(DOCS, "https://exemple.fr"),
      [
        "- Sujet officiel (PDF) : https://exemple.fr/api/catalog/documents/annales/a/sujet.pdf",
        "- Rapport du jury : Pas de rapport publié.",
        "- Programme officiel MP : https://prepas.org/p.pdf",
      ].join("\n"),
    );
  });

  it("garde l'avertissement d'une pièce liée à la copie (annales avec corrigé officiel)", () => {
    const annales: DocumentPrompt = {
      type: "rapport",
      libelle: "Annales officielles (PDF : sujet, corrigé officiel, rapport du jury)",
      url: "https://www.ecricome.org/a.pdf",
      note: "Attention : ce PDF contient le corrigé officiel. Ne le joignez pas tel quel.",
    };
    assert.equal(
      texteDocuments([annales], "https://exemple.fr"),
      "- Annales officielles (PDF : sujet, corrigé officiel, rapport du jury) : " +
        "https://www.ecricome.org/a.pdf (Attention : ce PDF contient le corrigé officiel. " +
        "Ne le joignez pas tel quel.)",
    );
  });

  it("sépare les étapes numérotées des notes", () => {
    const { etapes, notes } = etapesProduction(["1. Copie IA.", "2. Relecture.", "Note finale."]);
    assert.deepEqual(etapes, ["Copie IA.", "Relecture."]);
    assert.deepEqual(notes, ["Note finale."]);
  });

  it("place l'onglet entre Corrigé IA et Discussions, seulement avec un sujet, sans script inline", () => {
    const onglets = readFileSync(new URL("../components/EpreuveTabs.tsx", import.meta.url), "utf8");
    const prompt = onglets.indexOf("href={hrefPrompt(slug)}");
    const discussions = onglets.indexOf("href={hrefDiscussions(slug)}");
    assert.ok(prompt > 0 && prompt < discussions);
    assert.match(onglets, /\{dispo\.sujet \? \(\s*<Link\s+href=\{hrefPrompt\(slug\)\}/);
    const composant = readFileSync(new URL("../components/PromptPublic.tsx", import.meta.url), "utf8");
    assert.doesNotMatch(composant, /dangerouslySetInnerHTML|<script/);
    assert.doesNotMatch(composant, /"use client"/);
    assert.match(composant, /<CopierBouton/);
  });
});
