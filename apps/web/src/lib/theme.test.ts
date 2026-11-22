import assert from "node:assert/strict";
import { test } from "node:test";

import {
  attributTheme,
  CHOIX_THEME,
  COULEUR_FOND_CLAIR,
  COULEUR_FOND_SOMBRE,
  couleursTheme,
  lireChoixTheme,
  schemaCouleurs,
  SCRIPT_THEME,
} from "./theme.ts";

test("sans choix mémorisé, le thème est Système", () => {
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

test("le script d'en-tête pose le même data-theme que le sélecteur, et rien sinon", () => {
  for (const choix of CHOIX_THEME) {
    const racine = { dataset: {} as Record<string, string> };
    const localStorage = { getItem: () => choix };
    new Function("document", "localStorage", SCRIPT_THEME)({ documentElement: racine }, localStorage);
    assert.equal(racine.dataset.theme, attributTheme(choix), choix);
  }
  // Stockage inaccessible : pas d'erreur, pas d'attribut.
  const racine = { dataset: {} as Record<string, string> };
  const refuse = {
    getItem: () => {
      throw new Error("SecurityError");
    },
  };
  new Function("document", "localStorage", SCRIPT_THEME)({ documentElement: racine }, refuse);
  assert.equal(racine.dataset.theme, undefined);
});
