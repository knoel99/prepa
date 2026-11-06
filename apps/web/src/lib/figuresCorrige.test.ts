import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { htmlCopie } from "./htmlCopie.ts";

const URL_FIG = "/figures/corriges/centrale-supelec_mp-mpi_maths-1_2026/q12-circuit-rlc.svg";

describe("figures des corrigés", () => {
  it("une image seule dans son paragraphe devient <figure> avec légende et lien", () => {
    const html = htmlCopie(`Texte.\n\n![Figure 1 — Circuit RLC](${URL_FIG})\n\nSuite.`);
    assert.match(html, /<figure class="figure-corrige">/);
    assert.match(html, /<div class="figure-corrige__carte"><img [^>]*src="\/figures\/corriges\/[^"]+\.svg"/);
    assert.match(html, /<img [^>]*alt="Figure 1 — Circuit RLC"/);
    assert.match(html, /loading="lazy"/);
    assert.match(html, /decoding="async"/);
    assert.match(html, /<figcaption class="figure-corrige__legende"><span[^>]*>Figure 1 — Circuit RLC<\/span>/);
    assert.match(html, new RegExp(`<a href="${URL_FIG}" target="_blank" rel="noopener"[^>]*>Ouvrir en grand</a>`));
    // Pas de <p> autour de la figure.
    assert.equal(/<p[^>]*>\s*<figure/.test(html), false);
  });

  it("une image dans une phrase reste en ligne", () => {
    const html = htmlCopie(`Voir ![schéma](${URL_FIG}) ci-contre.`);
    assert.equal(html.includes("<figure"), false);
    assert.match(html, /<p[^>]*>Voir <img/);
  });

  it("sans alt : pas de texte de légende, le lien reste", () => {
    const html = htmlCopie(`![](${URL_FIG})`);
    assert.match(html, /<figure/);
    assert.equal(html.includes("figure-corrige__texte"), false);
    assert.match(html, /Ouvrir la figure en grand/);
  });

  it("une figure dans une solution repliée reste dans le <details>", () => {
    const md = [
      "### Question 12",
      "",
      "> [!INDICATION]",
      "> Penser au régime permanent.",
      "",
      "#### Solution",
      "",
      "On trace le circuit.",
      "",
      `![Figure 1 — Circuit](${URL_FIG})`,
      "",
      "> [!PIEGE]",
      "> Le sens des courants.",
    ].join("\n");
    const html = htmlCopie(md, { guide: true });
    const solution = html.match(/<details class="solution repliable">[\s\S]*?<\/details>/)?.[0] ?? "";
    assert.match(solution, /<figure class="figure-corrige">/);
    assert.match(html, /<\/details>\s*<aside class="alerte alerte--piege"/);
    assert.match(html, /<details class="alerte alerte--indication repliable"/);
  });

  it("une figure dans une indication repliée y reste", () => {
    const md = ["### Question 1", "", "> [!INDICATION]", "> Regarder le schéma.", ">", `> ![Figure 2](${URL_FIG})`].join("\n");
    const html = htmlCopie(md, { guide: true });
    const indication = html.match(/<details class="alerte alerte--indication[\s\S]*?<\/details>/)?.[0] ?? "";
    assert.match(indication, /<figure class="figure-corrige">/);
  });

  it("un chemin relatif n'est pas réécrit par le front (réécriture faite à l'ingestion)", () => {
    const html = htmlCopie("![Figure 1](figures/ccinp_mp_physique_2026/q1-schema.svg)");
    // Documenté : le navigateur le résout sous /epreuves/…, donc image cassée.
    assert.match(html, /<img [^>]*src="figures\/ccinp_mp_physique_2026\/q1-schema\.svg"/);
  });

  it("data: et javascript: sont vidés : pas de figure autour d'une image vide", () => {
    const html = htmlCopie("![a](data:image/svg+xml;base64,PHN2Zz4=)\n\n![b](javascript:alert(1))");
    assert.equal(html.includes("<figure"), false);
    assert.equal(html.includes("data:image"), false);
    assert.equal(html.includes("javascript:"), false);
  });

  it("le HTML brut (<svg>, <img>) reste neutralisé en texte", () => {
    const html = htmlCopie(
      '<svg onload="alert(1)"><script>alert(2)</script></svg>\n\n<img src="/x.svg" onerror="alert(3)">',
    );
    assert.equal(/<svg\b/.test(html), false);
    assert.equal(/<img\b/.test(html), false);
    assert.equal(html.includes("<script"), false);
    assert.equal(html.includes("<figure"), false);
    assert.match(html, /&#x3C;svg/);
  });

  it("mode blocs : la figure garde data-bloc et la classe bloc", () => {
    const html = htmlCopie(`Texte.\n\n![F](${URL_FIG})`, { blocs: true });
    assert.match(html, /<figure class="figure-corrige bloc" data-ligne="3" data-bloc="l3">/);
  });
});

describe("route des figures : validation", () => {
  it("accepte le contrat, refuse le reste", async () => {
    const { figureValide, cheminApiFigure } = await import("./figures.ts");
    assert.equal(figureValide("centrale-supelec_mp-mpi_maths-1_2026", "q12-circuit-rlc.svg"), "q12-circuit-rlc");
    assert.equal(figureValide("banque-pt_pt_physique-b---chimie_2026", "q1.svg"), "q1");
    for (const [slug, fichier] of [
      ["a..b", "a.svg"],
      ["a-", "a.svg"],
      ["A_b", "a.svg"],
      ["ok_2026", "Q1.svg"],
      ["ok_2026", "q_1.svg"],
      ["ok_2026", "q1.png"],
      ["ok_2026", "q1"],
      ["ok_2026", "..svg"],
      ["ok_2026", "%2e%2e.svg"],
    ]) {
      assert.equal(figureValide(slug!, fichier!), null, `${slug}/${fichier}`);
    }
    assert.equal(cheminApiFigure("s_1", "a"), "/api/catalog/figures/corriges/s_1/a.svg");
  });
});
