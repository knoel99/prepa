import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";

import {
  attributTheme,
  choixDepuisCookies,
  cookieTheme,
  COULEUR_FOND_CLAIR,
  COULEUR_FOND_SOMBRE,
  couleursTheme,
  lireChoixTheme,
  schemaCouleurs,
} from "./theme.ts";

test("sans cookie, le choix initial est Système", () => {
  assert.equal(lireChoixTheme(undefined), "systeme");
  assert.equal(lireChoixTheme(null), "systeme");
  assert.equal(lireChoixTheme(""), "systeme");
});

test("les trois valeurs connues sont lues, casse et espaces tolérés", () => {
  assert.equal(lireChoixTheme("clair"), "clair");
  assert.equal(lireChoixTheme(" Sombre "), "sombre");
  assert.equal(lireChoixTheme("systeme"), "systeme");
});

test("une valeur inconnue ou forgée retombe sur Système", () => {
  for (const brut of ["dark", "light", "noir", "sombre;x", "<script>", "__proto__", "toString"]) {
    assert.equal(lireChoixTheme(brut), "systeme", brut);
  }
});

test("data-theme : posé seulement pour un choix forcé", () => {
  assert.equal(attributTheme("clair"), "light");
  assert.equal(attributTheme("sombre"), "dark");
  assert.equal(attributTheme("systeme"), undefined);
});

test("color-scheme suit le choix", () => {
  assert.equal(schemaCouleurs("clair"), "light");
  assert.equal(schemaCouleurs("sombre"), "dark");
  assert.equal(schemaCouleurs("systeme"), "light dark");
});

test("theme-color : une couleur forcée, deux avec media en mode Système", () => {
  assert.deepEqual(couleursTheme("sombre"), [{ color: COULEUR_FOND_SOMBRE }]);
  assert.deepEqual(couleursTheme("clair"), [{ color: COULEUR_FOND_CLAIR }]);
  const systeme = couleursTheme("systeme");
  assert.equal(systeme.length, 2);
  assert.ok(systeme.every((c) => c.media?.startsWith("(prefers-color-scheme")));
});

test("le cookie écrit est relu à l'identique", () => {
  for (const choix of ["systeme", "clair", "sombre"] as const) {
    const ligne = cookieTheme(choix, true);
    assert.match(ligne, /Path=\/; Max-Age=\d+; SameSite=Lax; Secure$/);
    const paire = ligne.split(";")[0];
    assert.equal(choixDepuisCookies(`a=1; ${paire}; b=2`), choix);
  }
  assert.doesNotMatch(cookieTheme("clair", false), /Secure/);
});

test("lecture d'un en-tête Cookie : absent, autre nom, préfixe proche", () => {
  assert.equal(choixDepuisCookies(undefined), "systeme");
  assert.equal(choixDepuisCookies("bellecopie_session=abc"), "systeme");
  assert.equal(choixDepuisCookies("themes=sombre; montheme=clair"), "systeme");
  assert.equal(choixDepuisCookies("theme=sombre"), "sombre");
});

/* Les jetons sombres sont écrits deux fois dans globals.css (choix forcé et
   préférence système) : ce test garde les deux blocs identiques. */
function bloc(css: string, debut: string): string {
  const i = css.indexOf(debut);
  assert.ok(i >= 0, `bloc introuvable : ${debut}`);
  const ouvre = css.indexOf("{", i + debut.length - 1);
  let profondeur = 0;
  for (let j = ouvre; j < css.length; j++) {
    if (css[j] === "{") profondeur++;
    if (css[j] === "}" && --profondeur === 0) return css.slice(ouvre + 1, j);
  }
  throw new Error("bloc non refermé");
}

function declarations(corps: string): string[] {
  return corps
    .replace(/\/\*[\s\S]*?\*\//g, "")
    .split(";")
    .map((d) => d.trim().replace(/\s+/g, " "))
    .filter(Boolean);
}

test("globals.css : jetons sombres identiques en mode forcé et en mode Système", () => {
  const css = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");
  const force = declarations(bloc(css, ':root[data-theme="dark"] {'));
  const media = bloc(css, "@media (prefers-color-scheme: dark) {");
  const systeme = declarations(bloc(media, ':root:not([data-theme="light"]) {'));
  assert.ok(force.length > 20);
  assert.deepEqual(systeme, force);
  assert.ok(force.includes(`--color-fond: ${COULEUR_FOND_SOMBRE}`));
});
