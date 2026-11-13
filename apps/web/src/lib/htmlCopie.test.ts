import assert from "node:assert/strict";
import fc from "fast-check";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import { carteLignes } from "./blocsCopie.ts";
import {
  GRIS_ERREUR,
  SEUIL_CALCUL_LONG,
  ancre,
  decouperCalculsLongs,
  htmlCopie,
  normaliserMaths,
  reparerConversion,
  reparerFormule,
} from "./htmlCopie.ts";

describe("html d'une copie", () => {
  it("ancre, MathML, et aucun nœud hast dans le HTML", () => {
    const html = htmlCopie(
      [
        "## Question 1.a",
        "",
        "Soit $E$ un espace.",
        "",
        "$$",
        "\\langle u, v \\rangle",
        "$$",
        "",
        "<script>alert(1)</script>",
        "",
        "[lien](javascript:alert(1))",
        "",
        "> une remarque",
        "",
        "---",
      ].join("\n"),
    );

    assert.match(html, /<h2\b[^>]*\bid="question-1-a"/);
    assert.equal(ancre("Question 1.a"), "question-1-a");
    assert.match(html, /<math\b/);
    assert.match(html, /class="katex"/);
    assert.match(html, /class="katex-mathml"/);
    assert.equal(html.includes("node="), false);
    assert.equal(html.includes("<script"), false);
    assert.match(html, /alert\(1\)/);
    assert.match(html, /href=""/);
    assert.match(html, /<blockquote\b/);
    assert.match(html, /<hr\b/);
  });

  it("la page n'appelle le dessin que dans le navigateur", () => {
    const source = readFileSync(new URL("../components/CopieViewer.tsx", import.meta.url), "utf8");
    const effet = source.indexOf("useEffect");
    assert.match(source, /["']use client["']/);
    assert.ok(effet > 0);
    assert.equal(source.slice(0, effet).includes("htmlCopie("), false);
    assert.match(source, /import\("@\/lib\/htmlCopie"\)/);
    assert.equal(source.includes("__html: htmlCopie"), false);
  });

  it("au téléphone, la copie reste à la largeur de l'écran", () => {
    const css = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");
    const regle = (selecteur: string): string => {
      const debut = css.indexOf(`\n${selecteur} {`);
      assert.ok(debut >= 0, `règle absente : ${selecteur}`);
      return css.slice(debut, css.indexOf("}", debut));
    };

    const prose = regle(".copie-prose");
    assert.match(prose, /overflow-wrap: anywhere;/);
    assert.match(prose, /word-break: break-word;/);
    assert.match(prose, /min-width: 0;/);
    for (const selecteur of [".copie-prose pre", ".copie-prose .katex-display", ".copie-prose table"]) {
      assert.match(regle(selecteur), /overflow-x: auto;/);
      assert.match(regle(selecteur), /max-width: 100%;/);
    }
    assert.match(regle(".copie-prose .katex-display"), /overflow-y: hidden;/);
    assert.match(regle(".copie-prose .katex-display"), /margin-block: 1\.5rem;/);
    assert.match(regle(".copie-prose"), /line-height: 1\.75;/);
    assert.match(regle(".copie-prose table"), /display: block;/);

    const viewer = readFileSync(new URL("../components/CopieViewer.tsx", import.meta.url), "utf8");
    assert.match(viewer, /className="copie-prose min-w-0 max-w-full /);
    const layout = readFileSync(new URL("../app/layout.tsx", import.meta.url), "utf8");
    assert.match(layout, /<main [^>]*className="coque__contenu"/);
    assert.match(regle(".coque__contenu"), /min-width: 0;/);

    const html = htmlCopie(["```", "x".repeat(200), "```", "", "$$", "a+b", "$$"].join("\n"));
    assert.match(html, /<pre>/);
    assert.match(html, /class="katex-display"/);

    // Formule en ligne trop large : elle défile dans son cadre.
    const enLigne = regle(".copie-prose .katex");
    for (const decl of [
      /display: inline-block;/,
      /max-width: 100%;/,
      /overflow-x: auto;/,
      /overflow-y: hidden;/,
      /vertical-align: middle;/,
      /padding-block: 0\.5em;/,
      /margin-block: -0\.5em;/,
      /scrollbar-width: none;/,
    ]) {
      assert.match(enLigne, decl);
    }
    assert.match(css, /\.copie-prose \.katex::-webkit-scrollbar \{[\s\S]*?display: none;/);
    const centree = regle(".copie-prose .katex-display > .katex");
    assert.match(centree, /display: block;/);
    assert.match(centree, /overflow: visible;/);
    assert.match(centree, /text-align: center;/);
    const display = regle(".copie-prose .katex-display");
    assert.match(display, /font-size: 0\.92em;/);
    assert.match(display, /scrollbar-width: none;/);
    assert.match(css, /\.copie-prose \.katex-display::-webkit-scrollbar \{[\s\S]*?display: none;/);
    const pre = regle(".copie-prose pre");
    assert.match(pre, /scrollbar-width: none;/);
    assert.match(css, /\.copie-prose pre::-webkit-scrollbar \{[\s\S]*?display: none;/);
    const erreur = regle(".copie-prose .katex-error");
    assert.match(erreur, /color: var\(--color-gris\) !important;/);
    assert.match(erreur, /background: transparent;/);
  });
});

describe("classes KaTeX préfixées", () => {
  it("le HTML du pipeline porte katex-base et katex-strut, jamais la classe nue base", () => {
    const html = htmlCopie(
      [
        "Fraction $\\frac{a}{b}$, racine $\\sqrt{x}$, vecteur $\\vec{v}$.",
        "",
        "$$",
        "\\begin{pmatrix} 1 & 2 \\\\ 3 & 4 \\end{pmatrix}",
        "$$",
        "",
        "$$",
        "\\begin{aligned}",
        "\\vec{u} &= \\frac{\\sqrt{2}}{2} \\\\",
        "&= \\sqrt{\\frac{1}{2}}",
        "\\end{aligned}",
        "$$",
      ].join("\n"),
    );
    const jetons = [...html.matchAll(/class="([^"]*)"/g)].flatMap((m) => m[1]!.split(/\s+/));
    assert.equal(html.includes("katex-error"), false);
    assert.ok(jetons.includes("katex-base"));
    assert.ok(jetons.includes("katex-strut"));
    assert.equal(jetons.includes("base"), false);
    assert.equal(jetons.includes("strut"), false);
    assert.equal(/class="base"/.test(html), false);
  });
});

describe("formules KaTeX lisibles", () => {
  it("une formule illisible reste en source grise, sans rouge ni exception", () => {
    const html = htmlCopie("Avant $\\frac{a$ après, et $\\inconnue x$.");
    assert.equal(GRIS_ERREUR, "#6b6b6b");
    assert.match(html, /class="katex-error"[^>]*style="color:#6b6b6b"/);
    assert.match(html, /style="color:#6b6b6b;?">\\inconnue/);
    assert.equal(html.includes("#b93a2b"), false);
    assert.match(html, /Avant /);
    assert.match(html, /après/);
  });

  it("macros : \\C, \\Q, \\abs, \\norm, et celles relevées dans les copies", () => {
    const html = htmlCopie(
      "$\\R \\N \\Z \\C \\Q$, $\\abs{x}$, $\\norm{u}$, $x \\mapstochar-\\rightarrow x^2$, $\\lambdabar_C$, $\\pi^\\*$",
    );
    assert.equal(html.includes("katex-error"), false);
    assert.equal(html.includes("color:#6b6b6b"), false);
    assert.match(html, /mathbb/);
    assert.match(html, /∥/);
  });

  it("\\( \\) et \\[ \\] deviennent des formules, le code et \\\\[2pt] restent", () => {
    const md = [
      "Soit \\(x^2\\) un carré.",
      "",
      "\\[",
      "E = mc^2",
      "\\]",
      "",
      "`\\(code\\)` et $\\begin{pmatrix}a\\\\[2pt]b\\end{pmatrix}$",
      "",
      "```",
      "\\(brut\\)",
      "```",
    ].join("\n");
    const norme = normaliserMaths(md);
    assert.match(norme, /Soit \$x\^2\$ un carré\./);
    assert.match(norme, /^\$\$\nE = mc\^2\n\$\$$/m);
    assert.match(norme, /`\\\(code\\\)`/);
    assert.match(norme, /a\\\\\[2pt\]b/);
    assert.match(norme, /```\n\\\(brut\\\)\n```/);

    const html = htmlCopie(md);
    assert.equal(html.includes("katex-error"), false);
    assert.equal((html.match(/class="katex-display"/g) ?? []).length, 1);
    assert.match(html, /<code>\\\(code\\\)<\/code>/);
  });

  it("$$ … $$ dans un paragraphe s'affiche centré (\\tag compris)", () => {
    const html = htmlCopie("Or\n$$a = b \\tag{1}$$\nDonc $$c = d$$ ici.");
    assert.equal((html.match(/class="katex-display"/g) ?? []).length, 2);
    assert.equal(html.includes("katex-error"), false);
    assert.match(html, /Or/);
    assert.match(html, /ici\./);

    const seule = htmlCopie("$$x = 1$$");
    assert.match(seule, /^<div><span class="katex-display">/);
  });

  it("$$ ouvert en début de ligne et fermé plus bas n'avale plus la suite", () => {
    const md = ["Or", "$$a", "= b.$$", "Le reste $\\alpha$ suit.", "$$c = d.$$"].join("\n");
    const html = htmlCopie(md);
    assert.equal(html.includes("katex-error"), false);
    assert.equal((html.match(/class="katex-display"/g) ?? []).length, 2);
    assert.match(html, /Le reste /);
  });

  it("\\begin{align} hors formule est rendu en bloc", () => {
    const html = htmlCopie(["On a", "\\begin{align}", "a &= b \\\\", "&= c", "\\end{align}", "(fin)"].join("\n"));
    assert.equal(html.includes("katex-error"), false);
    assert.match(html, /class="katex-display"/);
    assert.match(html, /\(fin\)/);
  });

  it("réparations sûres seulement quand KaTeX refuse la formule", () => {
    assert.equal(reparerFormule("B\\vec"), "{\\vec{B}}");
    assert.equal(reparerFormule("u\\hat_{r}"), "{\\hat{u}}_{r}");
    assert.equal(reparerFormule("\\nu\\tilde"), "{\\tilde{\\nu}}");
    assert.equal(reparerFormule("x_{\\ddot} = 1"), "x_{\\ddot{}} = 1");
    assert.equal(reparerFormule("\\left[0, 1"), "[0, 1");
    assert.equal(reparerFormule("a\\right)"), "a)");
    assert.equal(reparerFormule("x_"), "x_{}");
    assert.equal(reparerFormule("\\right\\}\\left\\{N + 1"), "\\}\\{N + 1");
    // Formule valide : on n'y touche pas.
    assert.equal(reparerFormule("\\vec{u}\\cdot\\left(\\hat{v}\\right)"), null);
    // Rien de sûr : la source reste (en gris).
    assert.equal(reparerFormule("\\dot \\dot"), null);

    const html = htmlCopie("Champ $E\\vec_{r}$ et $\\left(a$ puis $b\\right)$.");
    assert.equal(html.includes("katex-error"), false);
  });
});

describe("calculs longs découpés au rendu", () => {
  it("une chaîne d'égalités seule sur sa ligne passe en aligned", () => {
    const md =
      "$\\Delta_r S^{\\circ} = S_m^{\\circ}(CaO) + S_m^{\\circ}(CO_2) - S_m^{\\circ}(CaCO_3) = 38,1 + 213,7 - 92,9 = +158,9$";
    assert.ok(md.length - 2 >= SEUIL_CALCUL_LONG);
    const norme = decouperCalculsLongs(md);
    assert.match(norme, /\\begin\{aligned\}/);
    assert.match(norme, /\\Delta_r S\^\{\\circ\} &= S_m/);
    assert.match(norme, /&= 38,1 \+ 213/);
    assert.match(norme, /&= \+158,9/);
    const html = htmlCopie(md);
    assert.equal(html.includes("katex-error"), false);
    assert.match(html, /class="katex-display"/);
  });

  it("ne coupe pas P(X = x_i) ni les définitions séparées par des virgules", () => {
    const proba =
      "$q_{i,j} = u_i v_j = \\frac{\\alpha_i}{S} \\times \\beta_j S = \\alpha_i\\beta_j = P(X = x_i)P(Y = y_j)$";
    const norme = decouperCalculsLongs(proba);
    assert.match(norme, /&= P\(X = x_i\)P\(Y = y_j\)/);
    assert.equal(norme.includes("&= x_i"), false);

    const defs =
      "$v = \\frac{v_{max} [S]}{K_M + [S]} , K_M = \\frac{k_{-1} + k_{cat}}{k_{+1}}, v_{max} = k_{cat} [E]_{tot}$";
    const d = decouperCalculsLongs(defs);
    assert.equal(d.includes("aligned"), false);
    assert.match(d, /^\$\$\n/);
  });

  it("laisse intactes les formules courtes, en phrase, et le code", () => {
    assert.equal(decouperCalculsLongs("$a = b = c$"), "$a = b = c$");
    const phrase = "Or $A = B = C = D = E = F = G = H = I$ ici.";
    assert.equal(decouperCalculsLongs(phrase), phrase);
    const code = ["```", "$a = b = c = d = e = f = g = h = i = j = k = l$", "```"].join("\n");
    assert.equal(decouperCalculsLongs(code), code);
    assert.equal(decouperCalculsLongs("`x == y == z == w == v == u == t == s`"), "`x == y == z == w == v == u == t == s`");
  });

  it("une longue formule seule sans chaîne d'égalités passe seulement en bloc", () => {
    const md =
      "$\\int_0^{2\\pi} \\sqrt{a^2\\cos^2\\theta + b^2\\sin^2\\theta}\\,d\\theta \\leqslant 2\\pi \\max(a,b)$";
    assert.ok(md.length - 2 >= SEUIL_CALCUL_LONG);
    const norme = decouperCalculsLongs(md);
    assert.equal(norme.includes("aligned"), false);
    assert.match(norme, /^\$\$\n/);
    assert.equal(htmlCopie(md).includes("katex-error"), false);
  });

  it("tsi maths-2 : chaîne sous l'ancien seuil 72 passe en aligned (∘, bigl, virgule finale)", () => {
    const md =
      "$(u \\circ v)(P) = u\\bigl(P(X - 1)\\bigr) = P\\bigl((X + 1) - 1\\bigr) = P,$";
    assert.ok(md.length - 2 < 72);
    assert.ok(md.length - 2 >= SEUIL_CALCUL_LONG);
    const norme = decouperCalculsLongs(md);
    assert.match(norme, /\\begin\{aligned\}/);
    assert.match(norme, /\(u \\circ v\)\(P\) &= u\\bigl/);
    assert.match(norme, /&= P\\bigl/);
    assert.match(norme, /&= P,/);
    assert.equal(htmlCopie(md).includes("katex-error"), false);
    assert.match(htmlCopie(md), /class="katex-display"/);
  });

  it("chimie : chaîne qui commence par = (suite de calcul) passe en aligned", () => {
    const md =
      "$= 66 \\times 342 - (52 - 92) \\times 180 = 2,98 \\times 10^{4} > 0$";
    assert.ok(md.length - 2 >= SEUIL_CALCUL_LONG);
    const norme = decouperCalculsLongs(md);
    assert.match(norme, /\\begin\{aligned\}/);
    assert.match(norme, /^\$\$\n\\begin\{aligned\}\n&= 66 \\times 342/);
    assert.match(norme, /&= 2,98 \\times 10\^\{4\} > 0/);
    assert.equal(htmlCopie(md).includes("katex-error"), false);
  });

  it("inégalité \\leq comptée comme relation ; définitions à virgules restent hors aligned", () => {
    const ineq =
      "$a_{n+2} \\leq (n + 1)n!(n + 2) = (n + 1)!(n + 2) = (n + 2)!.$";
    assert.ok(ineq.length - 2 >= SEUIL_CALCUL_LONG);
    const n = decouperCalculsLongs(ineq);
    assert.match(n, /\\begin\{aligned\}/);
    assert.match(n, /a_\{n\+2\} &\\leq /);
    assert.match(n, /&= \(n \+ 1\)!/);
    assert.equal(htmlCopie(ineq).includes("katex-error"), false);

    const du =
      "$(DU)S (DU)^{-1} = (DU)(LU)U^{-1}D^{-1} = D U LD$";
    assert.ok(du.length - 2 >= SEUIL_CALCUL_LONG);
    assert.match(decouperCalculsLongs(du), /\\begin\{aligned\}/);

    // exclusions #107 : promo bloc seulement
    const defs =
      "$(1) = CO_{2,(aq)},H_{2}O ; (2) = HCO_{3}^{-} ; (3) = CO_{3}^{2-}$";
    const d = decouperCalculsLongs(defs);
    assert.equal(d.includes("aligned"), false);
    assert.match(d, /^\$\$\n/);
  });
});

describe("symboles décomposés par la conversion PDF", () => {
  it("-_{n}-_{\\rightarrow}-_{\\infty}\\rightarrow redevient \\xrightarrow[n\\to\\infty]{}", () => {
    // x_mp_maths-b_2026 (opus), Q4 et Q16 : « ──→ » avec « n → ∞ » dessous.
    assert.equal(
      reparerConversion("P(Z_{n} < y) -_{n}-_{\\rightarrow}-_{\\infty}\\rightarrow I(1)"),
      "P(Z_{n} < y) \\xrightarrow[n\\to \\infty]{} I(1)",
    );
    assert.equal(reparerConversion("f(x) -_{x}-_{\\rightarrow}--_{0}\\rightarrow 0"), "f(x) \\xrightarrow[x\\to 0]{} 0");
    assert.equal(reparerConversion("I -_{\\eta}-_{\\rightarrow}-\\rightarrow_{0} 0."), "I \\xrightarrow[\\eta\\to 0]{} 0.");
    assert.equal(
      reparerConversion("q^{k^{\\prime}} -_{k}-_{\\prime\\rightarrow}--_{\\infty}\\rightarrow 0"),
      "q^{k^{\\prime}} \\xrightarrow[k'\\to \\infty]{} 0",
    );
  });

  it("limite à ±∞ ou d'un côté : n → +∞, s → 1⁺", () => {
    assert.equal(
      reparerConversion("u_{n} -_{n}-_{\\rightarrow}--_{+}-_{\\infty}\\rightarrow 0"),
      "u_{n} \\xrightarrow[n\\to + \\infty]{} 0",
    );
    assert.equal(
      reparerConversion("\\zeta(s) -_{s}-_{\\rightarrow}-_{1}-\\rightarrow_{+} \\frac{1}{s-1}"),
      "\\zeta(s) \\xrightarrow[s\\to 1^{+}]{} \\frac{1}{s-1}",
    );
    assert.equal(reparerConversion("-_{t}-_{\\rightarrow}-_{-}-_{\\infty}\\rightarrow x"), "\\xrightarrow[t\\to - \\infty]{} x");
  });

  it("ne touche ni une flèche ordinaire, ni un indice isolé, ni une étiquette inconnue", () => {
    for (const tex of [
      "a - b \\rightarrow c",
      "x_{n} -_{n} y",
      "u_{n} \\rightarrow_{n} 0",
      "-_{n}-_{\\rightarrow}",
      // Étiquette (« Gen1 ») et non limite : on ne devine pas.
      "-_{C}-_{\\rightarrow}-_{G}-_{e}-_{n}-_{1}\\rightarrow",
    ]) {
      assert.equal(reparerConversion(tex), tex);
    }
  });

  it("au rendu : plus de tirets indicés, et la chaîne se coupe à la flèche", () => {
    const md =
      "$Var(S_{n}(f_{k})) = E(S_{n}(f_{k})^{2}) - E(S_{n}(f_{k}))^{2} -_{n}-_{\\rightarrow}-_{\\infty}\\rightarrow \\Sigma(f_{k})^{2} - \\Sigma(f_{k})^{2} = 0.$";
    const norme = decouperCalculsLongs(md);
    assert.match(norme, /\\begin\{aligned\}/);
    assert.match(norme, /^&\\xrightarrow\[n\\to \\infty\]\{\} \\Sigma/m);
    assert.match(norme, /^&= 0\.$/m);
    const html = htmlCopie(md);
    assert.equal(html.includes("katex-error"), false);
    assert.match(html, /\\xrightarrow\[n\\to \\infty\]\{\}/);
    assert.equal(html.includes("-_{n}-_"), false);

    const enPhrase = htmlCopie("on a $u_{n} -_{n}-_{\\rightarrow}-_{\\infty}\\rightarrow 0$ donc");
    assert.match(enPhrase, /\\xrightarrow\[n\\to \\infty\]\{\} 0/);
    assert.equal(enPhrase.includes("katex-display"), false);
  });

  it("\\in/ devient \\notin et /= devient \\neq, dans les formules seulement", () => {
    assert.equal(reparerConversion("\\theta \\in/ \\{0,\\pi\\}"), "\\theta \\notin \\{0,\\pi\\}");
    assert.equal(reparerConversion("\\sum_{i/=j} p_{j}/=0"), "\\sum_{i\\neq j} p_{j}\\neq 0");
    assert.equal(reparerConversion("/="), "\\neq ");
    // `\\pi/2`, `a/b`, `a //= b` : intacts.
    for (const tex of ["\\pi/2", "\\frac{a}{b}/c", "a //= b", "x \\in [0,1]"]) {
      assert.equal(reparerConversion(tex), tex);
    }
    const html = htmlCopie("Si $c /= 0$ et $t \\in/ \\mathbb{Z}$ :\n\n```python\nx /= 2\n```\n\n`y /= 3`");
    assert.equal(html.includes("katex-error"), false);
    assert.match(html, /c \\neq 0/);
    assert.match(html, /t \\notin/);
    assert.match(html, /x \/= 2/);
    assert.match(html, /y \/= 3/);
  });

  it("deux termes empilés entre \\bigl( \\bigr) redeviennent une pile", () => {
    // Catalan : C_m = binom(2m, m), écrit `\\bigl(_{m}^{2m}\\bigr)` par la conversion.
    assert.equal(
      reparerConversion("C_{m} = \\frac{1}{m+1}\\bigl(_{m}^{2m}\\bigr)"),
      "C_{m} = \\frac{1}{m+1}\\genfrac(){0pt}{}{2m}{m}",
    );
    assert.equal(reparerConversion("\\Bigl(^{n} _{k}\\Bigr)"), "\\genfrac(){0pt}{}{n}{k}");
    // Contenu entrelacé (`2nj++11`) ou terme en trop : intacts.
    for (const tex of ["\\bigl(2nj++11\\bigr)", "\\bigl(_{k}^{2k}\\prime^{\\prime}\\bigr)", "\\bigl(_{a}^{b}\\Bigr)", "f\\bigl(x_{i}^{2}\\bigr)"]) {
      assert.equal(reparerConversion(tex), tex);
    }
    assert.equal(htmlCopie("$\\bigl(_{m}^{n-m}\\bigr)$").includes("katex-error"), false);
  });
});

function titres(html: string): { tag: string; id: string }[] {
  return [...html.matchAll(/<(h[234])\b([^>]*)>/g)].map((m) => ({
    tag: m[1]!,
    id: /id="([^"]*)"/.exec(m[2] ?? "")?.[1] ?? "",
  }));
}

describe("ancres de titre, indépendantes du viewport", () => {
  it("laisse les id de h2 tels quels et ancre h3/h4 sur le parent", () => {
    const md = [
      "## Exercice I — Requêtes SQL",
      "",
      "### Question 1",
      "",
      "#### a",
      "",
      "#### a",
      "",
      "### Question 1",
      "",
      "## Exercice I — Requêtes SQL",
      "",
      "### Question 1",
      "",
      "## Question 1.a",
      "",
      "## I.1 — Mesures du champ de pesanteur de la planète",
      "",
      "#### Question 1.a",
      "",
      "### Question 2",
    ].join("\n");

    const html = htmlCopie(md);
    assert.deepEqual(titres(html), [
      { tag: "h2", id: "exercice-i-requêtes-sql" },
      { tag: "h3", id: "exercice-i-requêtes-sql-question-1" },
      { tag: "h4", id: "exercice-i-requêtes-sql-question-1-a" },
      { tag: "h4", id: "exercice-i-requêtes-sql-question-1-a-2" },
      { tag: "h3", id: "exercice-i-requêtes-sql-question-1-2" },
      { tag: "h2", id: "exercice-i-requêtes-sql" },
      { tag: "h3", id: "exercice-i-requêtes-sql-question-1-3" },
      { tag: "h2", id: "question-1-a" },
      { tag: "h2", id: "i-1-mesures-du-champ-de-pesanteur-de-la-planète" },
      { tag: "h4", id: "i-1-mesures-du-champ-de-pesanteur-de-la-planète-question-1-a" },
      { tag: "h3", id: "i-1-mesures-du-champ-de-pesanteur-de-la-planète-question-2" },
    ]);

    const question = "exercice-i-requêtes-sql-question-1";
    assert.match(html, new RegExp(`<h3\\b[^>]*\\bid="${question}"`));
    assert.match(html, new RegExp(`<a\\b[^>]*href="#${encodeURIComponent(question)}"[^>]*class="ancre-titre"`));
    assert.equal(html.includes("ancre-commentaire"), false);
    // Le h2 n'est pas enveloppé : seul son id changeait déjà, et il ne change pas.
    assert.match(html, /<h2\b[^>]*\bid="question-1-a"[^>]*>Question 1\.a<\/h2>/);
  });

  it("corrigé guidé dont la numérotation repart à 1 par exercice : ancres distinctes", () => {
    const md = [
      "## Exercice 1 — Suites",
      "",
      "### Question 1",
      "",
      "> [!INDICATION]",
      "> Une piste.",
      "",
      "#### Solution",
      "",
      "Réponse.",
      "",
      "## Exercice 2 — Séries",
      "",
      "### Question 1",
      "",
      "#### Solution",
      "",
      "Autre réponse.",
    ].join("\n");
    const ids = titres(htmlCopie(md, { guide: true })).map((t) => t.id);
    assert.deepEqual(ids, [
      "exercice-1-suites",
      "exercice-1-suites-question-1",
      "exercice-1-suites-question-1-solution",
      "exercice-2-séries",
      "exercice-2-séries-question-1",
      "exercice-2-séries-question-1-solution",
    ]);
    assert.equal(new Set(ids).size, ids.length);
  });

  it("propose de commenter le titre quand l'épreuve est connue", () => {
    const html = htmlCopie("## Question 1.a\n\n### Suite\n", { slug: "ccinp_mpi_maths-1_2026" });
    assert.match(html, /<h2\b[^>]*\bid="question-1-a"/);
    assert.match(
      html,
      /class="ancre-commentaire"/,
    );
    assert.match(html, /href="\/epreuves\/ccinp_mpi_maths-1_2026\?doc=discussions(?:&amp;|&#x26;)ancre_question=question-1-a"/);
    assert.match(html, /<h3\b[^>]*\bid="question-1-a-suite"/);
    assert.equal(htmlCopie("## Question 1.a\n", { slug: "../auth" }).includes("ancre-commentaire"), false);
  });

  it("ne choisit ni le niveau ni l'id selon la largeur", () => {
    const source = readFileSync(new URL("./htmlCopie.ts", import.meta.url), "utf8");
    const blocs = readFileSync(new URL("./blocsCopie.ts", import.meta.url), "utf8");
    const css = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");
    assert.equal(/\b(matchMedia|innerWidth|innerHeight|visualViewport)\b/.test(source + blocs), false);
    assert.match(source, /tag === "h2"/);
    assert.match(source, /noeud\.properties\.id = ancre\(toText\(noeud\)\)/);
    assert.match(css, /text-size-adjust:\s*100%/);
    assert.match(css, /\.copie-prose h2 \{[^}]*font-size:\s*1\.25rem/);
    assert.match(css, /\.copie-prose h3 \{[^}]*font-size:\s*1\.125rem/);
    assert.match(css, /\.copie-prose h4 \{[^}]*font-size:\s*1\.0625rem/);
    assert.doesNotMatch(css, /@media[^{]*\{[^}]*copie-prose h[234]/);
  });
});

type Bloc = { tag: string; id: string; ligne: number; fin: number; ancre: string };

function blocsDe(html: string): Bloc[] {
  return [...html.matchAll(/<(p|h[1-6]|li|div|pre|hr|blockquote|table|tr)\b([^>]*)>/g)].flatMap((m) => {
    const attrs = m[2] ?? "";
    const id = /data-bloc="([^"]*)"/.exec(attrs)?.[1];
    if (!id) return [];
    const ligne = Number(/data-ligne="(\d+)"/.exec(attrs)?.[1] ?? "0");
    const fin = Number(/data-ligne-fin="(\d+)"/.exec(attrs)?.[1] ?? ligne);
    const ancreId = /data-ancre="([^"]*)"/.exec(attrs)?.[1] ?? "";
    return [{ tag: m[1]!, id, ligne, fin, ancre: ancreId }];
  });
}

/** Chaque ligne non vide est couverte par un seul bloc ; les vides, par aucun. */
function assertCouverture(md: string, html: string) {
  const blocs = blocsDe(html);
  assert.equal(new Set(blocs.map((b) => b.id)).size, blocs.length);
  const lignes = md.split("\n");
  for (let i = 0; i < lignes.length; i++) {
    const n = i + 1;
    const couverts = blocs.filter((b) => b.ligne <= n && n <= b.fin);
    assert.equal(couverts.length, lignes[i]!.trim() ? 1 : 0, `ligne ${n} : ${JSON.stringify(lignes[i])}`);
  }
}

describe("blocs : une ligne Markdown = un bloc", () => {
  it("sans l'option, le HTML ne porte pas de data-bloc", () => {
    const html = htmlCopie("## Question 1\n\nUne phrase.");
    assert.equal(html.includes("data-bloc"), false);
    assert.equal(html.includes("bloc-suite"), false);
  });

  it("découpe un paragraphe, et laisse l'id de titre inchangé", () => {
    const md = ["## Question 1.a", "", "Soit $x$ un scalaire. La suite", "continue ici.", ""].join("\n");
    const html = htmlCopie(md, { blocs: true, slug: "ccinp_mpi_maths-1_2026" });
    assertCouverture(md, html);
    assert.deepEqual(
      blocsDe(html).map((b) => ({ tag: b.tag, id: b.id, ancre: b.ancre })),
      [
        { tag: "h2", id: "l1", ancre: "question-1-a" },
        { tag: "p", id: "l3", ancre: "" },
        { tag: "p", id: "l4", ancre: "" },
      ],
    );
    assert.match(html, /<h2\b[^>]*\bid="question-1-a"/);
    assert.match(html, /data-ancre="question-1-a"/);
    assert.match(html, /class="ancre-commentaire"/);
    assert.match(html, /<p\b[^>]*class="[^"]*\bbloc-suite\b[^"]*"[^>]*>continue ici\./);
    assert.match(html, /class="katex"/);
  });

  it("une formule sur plusieurs lignes reste un seul bloc KaTeX", () => {
    const md = ["Avant.", "$$", "a = b", "$$", "Après."].join("\n");
    const html = htmlCopie(md, { blocs: true });
    assertCouverture(md, html);
    assert.equal(html.includes("katex-error"), false);
    const formule = blocsDe(html).find((b) => b.id === "l2-4");
    assert.ok(formule);
    assert.equal(formule.tag, "div");
    assert.match(html, /class="katex-display"/);
    assert.equal((html.match(/data-bloc="/g) ?? []).length, 3);
  });

  it("un calcul long promu en aligned reste la ligne d'origine", () => {
    const formule =
      "$\\Delta_r S^{\\circ} = S_m^{\\circ}(CaO) + S_m^{\\circ}(CO_2) - S_m^{\\circ}(CaCO_3) = 38,1 + 213,7 - 92,9 = +158,9$";
    const md = ["Avant.", formule, "", "Après."].join("\n");
    const html = htmlCopie(md, { blocs: true });
    assertCouverture(md, html);
    assert.equal(html.includes("katex-error"), false);
    assert.match(html, /class="katex-display"/);
    assert.deepEqual(
      blocsDe(html).map((b) => b.id),
      ["l1", "l2", "l4"],
    );
  });

  it("aligne \\begin{align} sur les lignes d'origine, pas sur les $$ ajoutés", () => {
    const md = ["On a", "\\begin{align}", "a &= b \\\\", "&= c", "\\end{align}", "(fin)"].join("\n");
    const normalise = decouperCalculsLongs(normaliserMaths(md));
    assert.deepEqual(carteLignes(md, normalise), [1, 2, 2, 3, 4, 5, 5, 6]);
    const html = htmlCopie(md, { blocs: true });
    assertCouverture(md, html);
    assert.equal(html.includes("katex-error"), false);
    assert.deepEqual(
      blocsDe(html).map((b) => b.id),
      ["l1", "l2-5", "l6"],
    );
  });

  it("une puce coupée sur deux lignes fait deux blocs, une seule pastille", () => {
    const md = ["- si $u = 0$, alors", "  $Gx = 0$ ;", "- fini."].join("\n");
    const html = htmlCopie(md, { blocs: true });
    assertCouverture(md, html);
    assert.equal((html.match(/<li\b/g) ?? []).length, 2);
    assert.equal(html.includes("<li") && html.includes("data-bloc"), true);
    const blocs = blocsDe(html);
    assert.equal(blocs.filter((b) => b.tag === "li").length, 0);
    assert.deepEqual(
      blocs.map((b) => b.id),
      ["l1", "l2", "l3"],
    );
    assert.match(html, /bloc-suite/);
    assert.equal(html.includes("katex-error"), false);
  });

  it("un bloc de code est un seul bloc, et le HTML brut reste une ligne de texte", () => {
    const md = ["```", "x".repeat(80), "```", "", "<table><tr><td>a</td></tr></table>"].join("\n");
    const html = htmlCopie(md, { blocs: true });
    assertCouverture(md, html);
    assert.match(html, /<pre\b[^>]*data-bloc="l1-3"/);
    assert.match(html, /data-ligne="1"/);
    assert.match(html, /data-ligne-fin="3"/);
    // Pas de <table> vivant : le HTML brut redevient du texte, sur son bloc.
    assert.equal(html.includes("<table"), false);
    assert.match(html, /data-bloc="l5"[^>]*>[^<]*table/);
  });

  it("la démo couvre chaque ligne, ancres h2 comprises, KaTeX intact", () => {
    const md = readFileSync(
      new URL("../../../api/catalog/fixtures/demo/copie_demo_mp_maths-a_2024_corrige.md", import.meta.url),
      "utf8",
    );
    const html = htmlCopie(md, { blocs: true, slug: "x_mp_maths-a_2024" });
    assertCouverture(md, html);
    assert.equal(html.includes("katex-error"), false);
    assert.match(html, /class="katex-display"/);
    assert.match(html, /<h2\b[^>]*\bid="question-1"/);
    assert.match(html, /data-ancre="question-1"/);
    assert.match(html, /<h2\b[^>]*\bid="question-2a"/);
    const css = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");
    assert.match(css, /\.copie-prose \.bloc \{[^}]*min-width: 0;/);
    assert.match(css, /\.copie-prose \.bloc \{[^}]*max-width: 100%;/);
    assert.match(css, /\.copie-prose \.bloc-suite \{[^}]*margin-top: 0;/);
  });
});

describe("ponctuation collée aux formules en ligne", () => {
  const colles = (html: string): string[] =>
    [...html.matchAll(/<span class="math-colle">([\s\S]*?)<\/span>(?= |<\/p>|$)/g)].map((m) => m[1]!);
  const sansKatex = (fragment: string): string =>
    fragment.replace(/<span class="katex">[\s\S]*<\/span>/, "K");

  it("« ici ($\\|y\\|=0$) : » : parenthèses et deux-points dans un seul span", () => {
    const html = htmlCopie("sert ici ($\\|y\\|=0$) : donc");
    assert.equal(colles(html).length, 1);
    assert.equal(sansKatex(colles(html)[0]!), "(K)\u00a0:");
    assert.match(html, /sert ici <span class="math-colle">\(<span class="katex">/);
    assert.match(html, /\)\u00a0:<\/span> donc<\/p>/);
  });

  it("« $Gx=0$ ; si » : l'espace avant le point-virgule devient insécable", () => {
    const html = htmlCopie("$Gx=0$ ; si");
    assert.equal(colles(html).length, 1);
    assert.equal(sansKatex(colles(html)[0]!), "K\u00a0;");
    assert.match(html, /\u00a0;<\/span> si<\/p>/);
    assert.equal(html.includes(" ;"), false);
  });

  it("guillemets, virgule, point : chaque formule garde sa ponctuation", () => {
    const html = htmlCopie("a $x$, $y$ et « $z$ ».");
    assert.deepEqual(colles(html).map(sansKatex), ["K,", "«\u00a0K\u00a0»."]);
    // La formule sans ponctuation voisine n'est pas enveloppée.
    assert.match(html, /,<\/span> <span class="katex">/);
  });

  it("aucune formule centrée n'est enveloppée", () => {
    const html = htmlCopie(["Avant :", "", "$$", "a = b", "$$", "", "Puis $$c = d$$.", ""].join("\n"));
    assert.match(html, /class="katex-display"/);
    assert.equal(html.includes("math-colle"), false);
  });

  it("la règle CSS empêche la coupure sans faire déborder la formule", () => {
    const css = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");
    assert.match(css, /\n\.copie-prose \.math-colle \{\n  white-space: nowrap;\n\}/);
    assert.match(
      css,
      /\n\.copie-prose \.math-colle > \.katex \{\n  max-width: calc\(100% - 1\.5em\);\n  white-space: normal;\n\}/,
    );
  });
});

describe("un seul h1 par page", () => {
  it("le titre `#` du document devient un paragraphe de titre", () => {
    const html = htmlCopie("# Corrigé de l'épreuve\n\n## Partie I\n\nTexte.");
    assert.equal(html.includes("<h1"), false);
    assert.match(html, /<p class="document__titre">Corrigé de l'épreuve<\/p>/);
    assert.match(html, /<h2 [^>]*id="partie-i"/);
  });
});

describe("propriétés (fast-check) : tout Markdown, pas seulement les exemples", () => {
  // Fragments qu'une IA ou un « Modifier » communautaire peut écrire.
  const fragment = fc.constantFrom(
    "texte",
    "$x$",
    "$$a+b$$",
    "**gras**",
    "<script>alert(1)</script>",
    "<img src=x onerror=alert(1)>",
    '<a href="javascript:alert(1)">a</a>',
    "[l](javascript:alert(1))",
    "[l](data:text/html;base64,PHNjcmlwdD4=)",
    "![i](javascript:alert(1))",
    "<iframe src=//x></iframe>",
    '<svg onload="alert(1)"></svg>',
    "<style>*{}</style>",
    "\\href{javascript:alert(1)}{x}",
    "$\\href{javascript:alert(1)}{x}$",
    "## Titre",
    "- item",
    "> cite",
    "\n",
    "\n\n",
  );
  const markdown = fc.array(fragment, { maxLength: 12 }).map((m) => m.join(" "));

  it("le HTML rendu n'exécute jamais de script", () => {
    fc.assert(
      fc.property(markdown, fc.boolean(), (md, blocs) => {
        const html = htmlCopie(md, { blocs, slug: "x_mp_maths-a_2024" });
        assert.doesNotMatch(html, /<(script|iframe|style|object|embed)\b/i);
        assert.doesNotMatch(html, /<[^>]+\son[a-z]+\s*=/i);
        // Dans une vraie balise (le « < » du HTML brut est échappé en texte).
        assert.doesNotMatch(html, /<[^>]*\b(href|src)\s*=\s*"\s*(javascript|data|vbscript):/i);
      }),
      { numRuns: 400 },
    );
  });

  const ligneMd = fc.constantFrom(
    "## Question 1",
    "### Question 2a",
    "Soit $x$ un réel.",
    "La suite continue",
    "- un item",
    "1. premier",
    "$$",
    "a = b",
    "",
    "",
  );

  it("avec blocs, chaque ligne non vide est couverte par exactement un bloc", () => {
    fc.assert(
      fc.property(fc.array(ligneMd, { maxLength: 14 }), (lignes) => {
        // Un $$ ouvert se referme : on ne génère que des formules centrées complètes.
        const md = lignes.filter((l) => l !== "$$").join("\n");
        assertCouverture(md, htmlCopie(md, { blocs: true, slug: "x_mp_maths-a_2024" }));
      }),
      { numRuns: 300 },
    );
  });
});
