import assert from "node:assert/strict";
import http from "node:http";
import { Readable } from "node:stream";
import { describe, it } from "node:test";

import { lireInstantaneHttp } from "../lib/api.ts";
import { lireFixtureDemo } from "../lib/fixturesDemo.ts";
import {
  comparerFr,
  comparerFrBaseNum,
  fmtDateCompleteUtc,
  fmtDateCourteUtc,
  fmtDateLongueUtc,
  fmtDateParisCourt,
  fmtDateParisLong,
  fmtDollarsFr,
  fmtEurosFr,
  fmtListeFr,
  fmtNombreFr,
  fmtPourcentFr,
} from "../lib/formatFr.ts";
import { lireInstantaneStream } from "./compactInstantane.ts";
import { rendreTexteServeur } from "./markdownServeur.ts";
import { evaluerRedirection } from "./routage.ts";

describe("parseur Markdown serveur léger", () => {
  it("ancre h2/h3/h4, convertit h1 en .document__titre et neutralise le HTML brut", () => {
    const html = rendreTexteServeur(
      "# Titre\n\n## Partie I\n\n### Question 1\n\nTexte avec <script>alert(1)</script> et [lien](javascript:alert(1)) et [sûr](https://sujet-corriges.ai).",
    );
    assert.match(html, /<p class="document__titre" dir="auto">Titre<\/p>/);
    assert.match(html, /<h2 [^>]*id="partie-i"[^>]*>Partie I<\/h2>/);
    assert.match(html, /<h3 [^>]*id="partie-i-question-1"[^>]*><a href="#partie-i-question-1" class="ancre-titre">Question 1<\/a><\/h3>/);
    assert.doesNotMatch(html, /<script>/);
    assert.match(html, /&lt;script&gt;/);
    assert.match(html, /href=""/);
    assert.match(html, /href="https:\/\/sujet-corriges\.ai"/);
  });

  it("rend le corrigé guidé de démonstration avec tableau, figures, formules LaTeX et replis <details>", () => {
    const md = lireFixtureDemo("corrige-guide_demo_mp_maths-a_2024.md");
    const html = rendreTexteServeur(md, { guide: true });
    assert.match(html, /class="language-math/);
    assert.doesNotMatch(html, /class="katex"/);
    assert.match(html, /<details class="alerte alerte--indication repliable"/);
    assert.match(html, /<details class="solution repliable"><summary class="solution__resume">Voir la solution<\/summary>/);
    assert.match(html, /<aside class="alerte alerte--(methode|piege|jury)"/);
    assert.match(html, /<table><thead><tr><th[^>]*>Rôle<\/th>/);
    assert.match(html, /voir le diff/);
    assert.match(html, /<figure class="figure-corrige">/);
  });

  it("marque une formule inline longue seule sur sa ligne pour le découpage client", () => {
    const longue = "$a_1 + a_2 + a_3 = b_1 + b_2 + b_3 = c_1 + c_2 + c_3 + d_1$";
    const html = rendreTexteServeur(longue);
    assert.match(html, /class="language-math math-inline" data-seule="1"/);
  });
});

describe("décodeur streaming compact de l'instantané", () => {
  it("décode un flux fragmenté en fiches compactes conformes à FicheInstantane", async () => {
    const payload = JSON.stringify({
      version: 1,
      genere_le: "2027-01-01T12:00:00Z",
      fiches: [
        {
          slug: "x-ens_mp_maths-a_2026",
          concours: "X-ENS",
          filiere: "MP",
          filiere_libelle: "MP",
          matiere: "maths-a",
          matiere_libelle: "Maths A",
          disciplines: ["Mathématiques"],
          annee: 2026,
          ajoute_le: "2026-12-01T08:00:00+00:00",
          sujet: true,
          apercu_sujet: false,
          apercu_corrige: true,
          rapport: true,
          corrige_brut: true,
          corrige_guide: true,
          corrige_relu: true,
          copie_ia: false,
        },
        {
          slug: "x-ens_mp_maths-b_2026",
          concours: "X-ENS",
          filiere: "MP",
          filiere_libelle: "MP",
          matiere: "maths-b",
          matiere_libelle: "Maths B",
          disciplines: ["Mathématiques"],
          annee: 2026,
          sujet: true,
          rapport: false,
          corrige_brut: false,
          corrige_guide: false,
          copie_ia: true,
        },
      ],
    });
    // Découpe volontaire en tout petits morceaux de 17 octets pour éprouver les frontières UTF-8 / JSON.
    const morceaux: Buffer[] = [];
    const buf = Buffer.from(payload, "utf8");
    for (let i = 0; i < buf.length; i += 17) morceaux.push(buf.subarray(i, i + 17));
    const fiches = await lireInstantaneStream(Readable.from(morceaux));
    assert.ok(fiches);
    assert.equal(fiches.length, 2);
    assert.equal(fiches[0]!.slug, "x-ens_mp_maths-a_2026");
    assert.equal(fiches[0]!.corrige_relu, true);
    assert.equal(fiches[0]!.apercu_corrige, true);
    assert.equal(fiches[0]!.copie_ia, false);
    assert.equal(fiches[1]!.copie_ia, true);
    assert.equal(fiches[1]!.corrige_brut, false);
    // Chaînes et tableaux de disciplines internés : mêmes références.
    assert.strictEqual(fiches[0]!.disciplines, fiches[1]!.disciplines);
  });
});

describe("routage et redirections serveur", () => {
  it("redirige les anciens domaines en 301 hors /api, /healthz et /_next/", () => {
    assert.deepEqual(evaluerRedirection("labellecopie.fr", "/epreuves", "?q=maths"), {
      status: 301,
      location: "https://sujet-corriges.ai/epreuves?q=maths",
    });
    assert.equal(evaluerRedirection("labellecopie.fr", "/healthz", ""), null);
    assert.equal(evaluerRedirection("labellecopie.fr", "/_next/static/app.js", ""), null);
  });

  it("applique les redirections 308 (retraits, ancien accueil, slugs renommés, slash final)", () => {
    assert.deepEqual(evaluerRedirection("sujet-corriges.ai", "/tarifs", ""), { status: 308, location: "/soutenir" });
    assert.deepEqual(evaluerRedirection("sujet-corriges.ai", "/compte/depots/1", ""), { status: 308, location: "/contribuer" });
    assert.deepEqual(evaluerRedirection("sujet-corriges.ai", "/", "?q=maths&annee=2024"), {
      status: 308,
      location: "/epreuves?q=maths&annee=2024",
    });
    assert.equal(evaluerRedirection("sujet-corriges.ai", "/", "?utm_source=x"), null);
    assert.deepEqual(evaluerRedirection("sujet-corriges.ai", "/epreuves/hec_ecg_esh_2025", ""), {
      status: 308,
      location: "/epreuves/bce_ecg_esh-essec-hec_2025",
    });
    assert.deepEqual(evaluerRedirection("sujet-corriges.ai", "/methode/", ""), { status: 308, location: "/methode" });
  });
});

describe("formatage et tri français sans ICU", () => {
  it("formate nombres, devises, pourcentages, dates UTC et Europe/Paris", () => {
    assert.equal(fmtNombreFr(1234567), "1\u202f234\u202f567");
    assert.equal(fmtNombreFr(12.3, 2), "12,3");
    assert.equal(fmtEurosFr(1234.5), "1\u202f234,50\u00a0€");
    assert.equal(fmtDollarsFr(25.3), "25,30\u00a0$US");
    assert.equal(fmtPourcentFr(0.846), "85\u00a0%");
    assert.equal(fmtDateCourteUtc(new Date("2026-12-15T00:00:00Z")), "15 déc.");
    assert.equal(fmtDateLongueUtc(new Date("2026-12-15T00:00:00Z")), "15 décembre 2026");
    assert.equal(fmtDateCompleteUtc(new Date("2026-12-15T00:00:00Z")), "mardi 15 décembre 2026");
    // Été (UTC+2) et hiver (UTC+1) à Paris
    assert.equal(fmtDateParisLong(new Date("2026-07-05T14:05:00Z")), "5 juillet 2026 à 16:05");
    assert.equal(fmtDateParisCourt(new Date("2026-07-05T14:05:00Z")), "05/07/2026 16:05");
    assert.equal(fmtDateParisCourt(new Date("2026-01-15T14:05:00Z")), "15/01/2026 15:05");
    assert.equal(fmtListeFr(["X-ENS", "Mines-Ponts", "CCINP"]), "X-ENS, Mines-Ponts et CCINP");
    assert.equal(fmtListeFr(["X-ENS", "CCINP"]), "X-ENS et CCINP");
  });

  it("trie en français et numériquement sans Intl.Collator", () => {
    assert.deepEqual(["Maths 10", "Maths 2", "Maths 1"].sort(comparerFrBaseNum), ["Maths 1", "Maths 2", "Maths 10"]);
    assert.deepEqual(["Écoles", "ecole", "Œuvre", "oeuvre", "École"].sort(comparerFr), [
      "ecole",
      "École",
      "Écoles",
      "oeuvre",
      "Œuvre",
    ]);
  });
});

describe("revalidation ETag / 304 de l'instantané", () => {
  it("envoie If-None-Match et renvoie inchange=true sur 304 puis recharge sur nouvel ETag", async () => {
    let etag = '"v1-hash"';
    let appels = 0;
    const srv = http.createServer((req, res) => {
      appels += 1;
      if (req.headers["if-none-match"] === etag) {
        res.writeHead(304, { ETag: etag });
        res.end();
        return;
      }
      res.writeHead(200, { "Content-Type": "application/json", ETag: etag });
      res.end(
        JSON.stringify({
          version: 1,
          genere_le: "2027-01-01T12:00:00Z",
          fiches: [
            {
              slug: `fiche_${appels}`,
              concours: "X-ENS",
              filiere: "mp",
              filiere_libelle: "MP",
              matiere: "maths",
              matiere_libelle: "Maths",
              annee: 2026,
              sujet: true,
              rapport: false,
              corrige_brut: true,
              corrige_guide: false,
              copie_ia: false,
            },
          ],
        }),
      );
    });
    await new Promise<void>((r) => srv.listen(0, "127.0.0.1", () => r()));
    const addr = srv.address();
    const port = typeof addr === "object" && addr ? addr.port : 0;
    const prevOrigin = process.env.API_ORIGIN;
    process.env.API_ORIGIN = `http://127.0.0.1:${port}`;
    try {
      const r1 = await lireInstantaneHttp(null);
      assert.equal(r1.inchange, false);
      assert.equal(r1.etag, '"v1-hash"');
      assert.equal(r1.fiches?.length, 1);

      const r2 = await lireInstantaneHttp(r1.etag);
      assert.equal(r2.inchange, true);
      assert.equal(r2.status, 304);

      etag = '"v2-hash"';
      const r3 = await lireInstantaneHttp(r1.etag);
      assert.equal(r3.inchange, false);
      assert.equal(r3.etag, '"v2-hash"');
      assert.equal(r3.fiches?.[0]?.slug, "fiche_3");
    } finally {
      if (prevOrigin === undefined) delete process.env.API_ORIGIN;
      else process.env.API_ORIGIN = prevOrigin;
      await new Promise<void>((r) => srv.close(() => r()));
    }
  });
});

describe("graphiques temporels Grafana (/statistiques)", () => {
  it("rend les courbes SVG, la limite, les événements et échappe </script> dans le JSON embarqué", async () => {
    const { rendreSerieTemporelle } = await import("./composants.ts");
    const html = rendreSerieTemporelle({
      titre: "Mémoire RAM (Mo) </script><script>alert(1)</script>",
      groupe: "front",
      unite: "Mo",
      plafond: 512,
      decimales: 1,
      extrait: {
        points: [
          { t: "2027-01-01T18:00:00Z", tsMs: Date.parse("2027-01-01T18:00:00Z"), ram_mo: 210.5, rss_mo: 170.2 },
          { t: "2027-01-01T18:05:00Z", tsMs: Date.parse("2027-01-01T18:05:00Z"), ram_mo: 248.3, rss_mo: 195.8 },
        ],
        evenements: [{ t: "2027-01-01T18:02:00Z", tsMs: Date.parse("2027-01-01T18:02:00Z"), type: "oom" }],
        debutMs: Date.parse("2027-01-01T18:00:00Z"),
        finMs: Date.parse("2027-01-01T18:05:00Z"),
        pasMs: 300_000,
        pasLibelle: "5 min",
      },
      series: [
        { libelle: "Working set", couleur: "var(--serie-1)", valeur: (p) => p.ram_mo },
        { libelle: "RSS </script>", couleur: "var(--serie-3)", aire: false, valeur: (p) => p.rss_mo },
      ],
    });
    assert.match(html, /data-grafana-panneau/);
    assert.match(html, /<polyline /);
    assert.match(html, /<polygon /);
    assert.match(html, /OOM \(mémoire saturée\)/);
    assert.match(html, /Limite : 512 Mo/);
    assert.doesNotMatch(html, /<script>alert/);
    assert.match(html, /\\u003c\/script\\u003e/);
  });
});

describe("parseur Markdown serveur — gros document (~200 Ko) et cas limites inline", () => {
  it("rend un document de ~200 Ko avec liens, échappements et fins de ligne sans dérive", () => {
    const bloc = [
      "## Partie histoire — <non-balise> & « guillemets »",
      "",
      "Paragraphe dense avec *italique*, **gras**, `code`, $\\int_0^1 x^2\\,dx$, un lien https://sujet-corriges.ai/epreuves et deux espaces  ",
      "suivis d'un retour à la ligne, puis   plusieurs espaces sans saut et un \\*astérisque\\* échappé.",
      "",
      "| A | B |",
      "|---|---|",
      "| x \\| y | $a < b$ |",
      "",
    ].join("\n");
    const gros = Array.from({ length: 650 }, () => bloc).join("\n");
    assert.ok(gros.length > 180_000);
    const html = rendreTexteServeur(gros, { guide: false });
    assert.match(html, /&lt;non-balise&gt; &amp; « guillemets »/);
    assert.match(html, /<a href="https:\/\/sujet-corriges\.ai\/epreuves">https:\/\/sujet-corriges\.ai\/epreuves<\/a>/);
    assert.match(html, /espaces<br>suivis/);
    assert.match(html, /puis {3}plusieurs espaces/);
    assert.match(html, /<td>x \| y<\/td>/);
    assert.match(html, /<td><code class="language-math math-inline">a &lt; b<\/code><\/td>/);
  });
});
