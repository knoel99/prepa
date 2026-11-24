import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { cheminsCatalogue, etatReferencable, hrefFiltres, lireFiltres } from "./filtres.ts";
import { texteLlms } from "./llms.ts";
import { hrefMarkdown, markdownFiche, type SourceMarkdown } from "./markdownFiche.ts";
import type { FicheInstantane } from "./recherche.ts";
import type { EpreuveDetail } from "./types.ts";

const FICHE: FicheInstantane = {
  slug: "ccinp_mp_maths-1_2025",
  concours: "CCINP",
  filiere: "MP",
  filiere_libelle: "MP",
  matiere: "maths-1",
  matiere_libelle: "Maths 1",
  annee: 2025,
  sujet: true,
  rapport: true,
  corrige_brut: true,
  corrige_guide: true,
  copie_ia: false,
};

describe("pages de catalogue indexables", () => {
  it("ne garde que banque, filière et session pour l'adresse canonique", () => {
    const etat = lireFiltres({ concours: "CCINP", filiere: "MP", annee: "2025", q: "suites", sort: "anciennes", matiere: "maths-1" });
    const canon = hrefFiltres(etatReferencable(etat));
    assert.match(canon, /concours=CCINP/);
    assert.match(canon, /filiere=MP/);
    assert.match(canon, /annee=2025/);
    assert.doesNotMatch(canon, /q=|sort=|matiere=/);
  });

  it("donne à une banque sa catégorie, comme le fil d'Ariane, et lâche les choix multiples", () => {
    const seul = hrefFiltres(etatReferencable(lireFiltres({ concours: "CCINP" })));
    assert.match(seul, /famille=/);
    const deux = etatReferencable(lireFiltres({ concours: "CCINP", annee: ["2024", "2025"] }));
    assert.deepEqual(deux.annees, []);
  });

  it("liste banque, banque × filière et banque × filière × session une seule fois", () => {
    const chemins = cheminsCatalogue([FICHE, { ...FICHE, slug: "autre", matiere: "maths-2" }]);
    assert.equal(chemins.length, 3);
    assert.ok(chemins.some((c) => c.includes("annee=2025")));
  });
});

describe("llms.txt", () => {
  it("présente le Markdown des fiches, le serveur MCP et les concours avec leurs effectifs", () => {
    const texte = texteLlms([FICHE]);
    assert.match(texte, /^# /);
    assert.match(texte, /\/epreuves\/\{slug\}\.md/);
    assert.match(texte, /https:\/\/sujet-corriges\.ai\/mcp/);
    assert.match(texte, /\[CCINP\]\(https:\/\/sujet-corriges\.ai\/epreuves\?[^)]*concours=CCINP[^)]*\): 1 épreuve — \[MP\]/);
  });

  it("reste lisible sans catalogue", () => {
    assert.doesNotMatch(texteLlms(null), /## Concours/);
  });
});

describe("version Markdown d'une fiche", () => {
  const detail = {
    slug: FICHE.slug,
    concours: "CCINP",
    filiere_libelle: "MP",
    matiere_libelle: "Maths 1",
    annee: 2025,
    sujet_url: "https://banque.example/sujet.pdf",
    rapport_url: null,
    has_sujet_markdown: true,
    has_rapport_markdown: false,
    copies: [
      { nature: "corrige_brut", a_texte: true, avec_rapport_jury: true },
      { nature: "corrige_guide", a_texte: true, avec_rapport_jury: true },
    ],
  } as unknown as EpreuveDetail;
  const lus: string[] = [];
  const source: SourceMarkdown = {
    async detail() {
      return detail;
    },
    async texte(_slug, adresse) {
      lus.push(adresse.sorte === "mode" ? adresse.mode : adresse.sorte === "fichier" ? adresse.role : "variante");
      return adresse.sorte === "mode" ? `# Corrigé ${adresse.mode}\n\n## Question 1\n\n$x^2$` : "# Sujet\n\nÉnoncé.";
    },
  };

  it("réunit identité, liens officiels, sujet et corrigé, titres décalés d'un niveau", async () => {
    const md = await markdownFiche(source, FICHE.slug);
    assert.match(md, /^# CCINP MP Maths 1 2025\n/);
    assert.match(md, /Sujet officiel \(PDF de la banque\) : https:\/\/banque\.example\/sujet\.pdf/);
    assert.match(md, /## Corrigé brut\n\n## Corrigé brut\n\n### Question 1/);
    assert.match(md, /rédigé par IA/);
    assert.match(md, /Corrigé guidé : https:\/\/sujet-corriges\.ai\/epreuves\/ccinp_mp_maths-1_2025\.md\?mode=guide/);
    assert.ok(!lus.includes("rapport"), "pas de rapport en Markdown : pas de lecture");
  });

  it("sert le corrigé guidé sur demande", async () => {
    const md = await markdownFiche(source, FICHE.slug, "guide");
    assert.match(md, /## Corrigé guidé/);
    assert.equal(hrefMarkdown("s"), "/epreuves/s.md");
  });
});
