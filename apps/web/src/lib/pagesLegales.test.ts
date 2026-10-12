import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { describe, it } from "node:test";
import { fileURLToPath } from "node:url";

import { HREF_RETRACTATION, LIENS_LEGAUX, PLACEHOLDER_KIM } from "./pagesLegales.ts";

const ici = dirname(fileURLToPath(import.meta.url));

function source(relatif: string): string {
  return readFileSync(join(ici, relatif), "utf8");
}

describe("pages légales", () => {
  it("liste les trois liens dans l'ordre", () => {
    assert.deepEqual(
      LIENS_LEGAUX.map((lien) => lien.href),
      ["/mentions-legales", "/confidentialite", "/cgv"],
    );
  });

  it("pointe la rétractation", () => {
    assert.equal(HREF_RETRACTATION, "/cgv#droit-de-retractation");
  });

  it("garde le placeholder de Kim", () => {
    assert.equal(PLACEHOLDER_KIM, "[À COMPLÉTER PAR KIM]");
  });

  it("place le pied dans le flux, sous le contenu", () => {
    const layout = source("../app/layout.tsx");
    assert.match(layout, /<main [^>]*className="coque__contenu">[\s\S]*<PiedDePage \/>\s*<\/main>/);
  });

  it("ne fige pas le pied dans une rangée de la coque", () => {
    const css = source("../app/globals.css");
    assert.equal(/grid-area:\s*pied/.test(css), false);
    assert.match(css, /\.coque__pied\s*\{[^}]*margin-top:\s*auto/);
    const contenu = css.match(/\.coque__contenu\s*\{[^}]*\}/);
    assert.ok(contenu);
    assert.match(contenu[0], /min-width:\s*0/);
    assert.match(contenu[0], /overflow-y:\s*auto/);
  });

  it("décrit le droit de rétractation", () => {
    const cgv = source("../app/cgv/page.tsx");
    assert.match(cgv, /Droit de rétractation/);
    assert.match(cgv, /id=\{ANCRE_RETRACTATION\}/);
    assert.match(cgv, /href=\{`#\$\{ANCRE_RETRACTATION\}`\}/);
    assert.match(cgv, /14/);
  });

  it("laisse le contact à compléter sans nommer l'hébergeur", () => {
    const page = source("../app/confidentialite/page.tsx");
    assert.match(page, /PLACEHOLDER_KIM/);
    assert.equal(page.includes("Render"), false);
    assert.equal(page.includes("deux ans"), false);
    assert.equal(page.includes("Data Privacy Framework"), false);
  });

  it("publie les liens légaux dans le plan du site", () => {
    const sitemap = source("../app/sitemap.ts");
    assert.match(sitemap, /LIENS_LEGAUX/);
  });
});
