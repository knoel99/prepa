import assert from "node:assert/strict";
import fc from "fast-check";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import {
  GRIS_ERREUR,
  SEUIL_CALCUL_LONG,
  ancre,
  decouperCalculsLongs,
  htmlCopie,
  normaliserMaths,
  reparerConversion,
  reparerFormule,
  urlSure,
} from "./htmlCopie.ts";

describe("contrôle des URL de la copie", () => {
  it("garde les liens relatifs, les ancres et les protocoles sûrs", () => {
    for (const url of ["/epreuves/x", "#question-1", "figures/a.svg", "https://ex.fr/a?b=c:d", "mailto:a@b.fr", "a/b:c", "?q=x:y"]) {
      assert.equal(urlSure(url), url);
    }
  });

  it("vide tout autre protocole, quelle qu'en soit la casse", () => {
    for (const url of ["javascript:alert(1)", "JavaScript:alert(1)", "data:text/html,x", "vbscript:x", "file:///etc"]) {
      assert.equal(urlSure(url), "");
    }
  });
});

describe("html d'une copie", () => {
  it("laisse chaque paragraphe et titre choisir son sens dans une copie bilingue", () => {
    const html = htmlCopie("## Présentation\n\nUne phrase française.\n\n**عنوان عربي**\n\n٢٠٢٦، في هذه الصورة طفلة.");
    assert.match(html, /<h2[^>]* dir="auto"[^>]*>Présentation/);
    assert.match(html, /<p[^>]* dir="auto"[^>]*>Une phrase française/);
    assert.match(html, /<p[^>]* dir="auto"[^>]*><strong[^>]*>عنوان عربي/);
    assert.match(html, /<p[^>]* dir="auto"[^>]*>٢٠٢٦، في هذه الصورة طفلة/);
  });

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

});

describe("rendu standard du Markdown", () => {
  it("un paragraphe sur plusieurs lignes source reste un seul paragraphe", () => {
    const html = htmlCopie(["## Question 1.a", "", "Soit $x$ un scalaire. La suite", "continue ici.", ""].join("\n"));
    assert.match(html, /<h2\b[^>]*\bid="question-1-a"/);
    assert.equal((html.match(/<p\b/g) ?? []).length, 1);
    assert.match(html, /La suite\ncontinue ici\./);
    assert.equal(html.includes("data-bloc"), false);
  });

  it("formules sur plusieurs lignes, align et calcul long : KaTeX intact", () => {
    for (const md of [
      ["Avant.", "$$", "a = b", "$$", "Après."].join("\n"),
      ["On a", "\\begin{align}", "a &= b \\\\", "&= c", "\\end{align}", "(fin)"].join("\n"),
      "$\\Delta_r S^{\\circ} = S_m^{\\circ}(CaO) + S_m^{\\circ}(CO_2) - S_m^{\\circ}(CaCO_3) = 38,1 + 213,7 - 92,9 = +158,9$",
    ]) {
      const html = htmlCopie(md);
      assert.equal(html.includes("katex-error"), false, md);
      assert.match(html, /class="katex-display"/, md);
    }
  });

  it("le HTML brut reste du texte", () => {
    const html = htmlCopie(["```", "x".repeat(80), "```", "", "<table><tr><td>a</td></tr></table>"].join("\n"));
    assert.match(html, /<pre>/);
    assert.equal(html.includes("<table"), false);
  });

  it("le corrigé de la démo : ancres h2, KaTeX intact", () => {
    const md = readFileSync(
      new URL("../../../api/catalog/fixtures/demo/copie_demo_mp_maths-a_2024_corrige.md", import.meta.url),
      "utf8",
    );
    const html = htmlCopie(md);
    assert.equal(html.includes("katex-error"), false);
    assert.match(html, /class="katex-display"/);
    assert.match(html, /<h2\b[^>]*\bid="question-1"/);
    assert.match(html, /<h2\b[^>]*\bid="question-2a"/);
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

});

describe("un seul h1 par page", () => {
  it("le titre `#` du document devient un paragraphe de titre", () => {
    const html = htmlCopie("# Corrigé de l'épreuve\n\n## Partie I\n\nTexte.");
    assert.equal(html.includes("<h1"), false);
    assert.match(html, /<p class="document__titre"[^>]*>Corrigé de l'épreuve<\/p>/);
    assert.match(html, /<h2 [^>]*id="partie-i"/);
  });
});

describe("propriétés (fast-check) : tout Markdown, pas seulement les exemples", () => {
  // Fragments qu'une IA ou une contribution peut écrire.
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
      fc.property(markdown, fc.boolean(), (md, guide) => {
        const html = htmlCopie(md, { guide });
        assert.doesNotMatch(html, /<(script|iframe|style|object|embed)\b/i);
        assert.doesNotMatch(html, /<[^>]+\son[a-z]+\s*=/i);
        // Dans une vraie balise (le « < » du HTML brut est échappé en texte).
        assert.doesNotMatch(html, /<[^>]*\b(href|src)\s*=\s*"\s*(javascript|data|vbscript):/i);
      }),
      { numRuns: 400 },
    );
  });
});

describe("rendu servi par le serveur (rendreTexte)", () => {
  it("garde texte, titres ancrés et replis, formules en LaTeX, sans KaTeX", async () => {
    const { rendreTexte } = await import("./htmlCopie.ts");
    const md = "## Partie I\n\n### Question 1\n\nOn pose $x^2 + 1$.\n\n> [!INDICATION]\n> Penser à $\\sum_k k$.\n";
    const { html, sommaire } = rendreTexte(md, { guide: true });
    assert.match(html, /On pose/);
    assert.match(html, /language-math/);
    assert.match(html, /x\^2 \+ 1/);
    assert.doesNotMatch(html, /class="katex"/);
    assert.match(html, /<details/);
    assert.deepEqual(sommaire.map((e) => e.niveau), [2, 3]);
  });

  it("n'appelle jamais katex.renderToString", async () => {
    const { default: katex } = await import("katex");
    const { rendreTexte } = await import("./htmlCopie.ts");
    const original = katex.renderToString;
    let appels = 0;
    katex.renderToString = (() => {
      appels += 1;
      throw new Error("KaTeX ne doit pas tourner dans rendreTexte");
    }) as typeof katex.renderToString;
    try {
      const md = [
        "$a + b + c + d + e + f = g + h + i + j + k + l = m + n + o + p + q + r$",
        "",
        "Champ $E\\vec_{r}$ et $\\left(a$ puis $\\text{10 €}$ et $c /= 0$.",
      ].join("\n");
      const { html } = rendreTexte(md);
      // passe() et rehype-katex avalent les exceptions : le compteur prouve l'absence d'appel.
      assert.equal(appels, 0);
      assert.doesNotMatch(html, /class="katex(?:-error)?"/);
      assert.match(html, /\\neq/);
    } finally {
      katex.renderToString = original;
    }
  });
});

it("tableau des modèles en tête de corrigé rendu en <table>, lien compris", () => {
  const md =
    "# T\n\n| Rôle | Modèle | Modifications |\n|:--|:--|:--|\n" +
    "| Révision | GPT-6.2 Sol | [voir le diff](https://github.com/x/y/commit/abc) |\n\nEnviron ~3 cm et ~4 cm.\n";
  const html = htmlCopie(md);
  assert.match(html, /<table>/);
  assert.match(html, /<a href="https:\/\/github.com\/x\/y\/commit\/abc">voir le diff<\/a>/);
  assert.doesNotMatch(html, /<del>/);
});

it("alignement des colonnes (`---:`, `:---:`) transmis aux cellules", () => {
  const html = htmlCopie("| a | b | c |\n|---|---:|:---:|\n| x | 1 | 2 |\n");
  assert.match(html, /<td align="right">1<\/td>/);
  assert.match(html, /<td align="center">2<\/td>/);
});
