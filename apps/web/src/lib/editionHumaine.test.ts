import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { CONTENU_MAX, contenuDesBlocs, erreurModification } from "./editionHumaine.ts";

const MARKDOWN = ["# Titre", "", "Soit $x$.", "", "Suite."].join("\n");

describe("contenu des blocs choisis", () => {
  const reperes = [
    { id: "l1", ligne: 1 },
    { id: "l3", ligne: 3 },
    { id: "l5", ligne: 5 },
  ];

  it("reprend les lignes d'origine, dans l'ordre des ids", () => {
    assert.equal(contenuDesBlocs(MARKDOWN, reperes, ["l3"]), "Soit $x$.");
    assert.equal(contenuDesBlocs(MARKDOWN, reperes, ["l5", "l1"]), "Suite.\n# Titre");
    assert.equal(contenuDesBlocs(MARKDOWN, reperes, ["l3", "l5"]), "Soit $x$.\nSuite.");
  });

  it("garde les lignes internes d'un bloc sur plusieurs lignes", () => {
    assert.equal(
      contenuDesBlocs(MARKDOWN, [{ id: "l3-5", ligne: 3, ligneFin: 5 }], ["l3-5"]),
      "Soit $x$.\n\nSuite.",
    );
  });

  it("ignore un id absent ou une ligne illisible", () => {
    assert.equal(contenuDesBlocs(MARKDOWN, reperes, []), "");
    assert.equal(contenuDesBlocs(MARKDOWN, reperes, ["l99"]), "");
    assert.equal(contenuDesBlocs(MARKDOWN, [{ id: "l3", ligne: 0 }], ["l3"]), "");
    assert.equal(
      contenuDesBlocs(MARKDOWN, [{ id: "l3", ligne: 3, ligneFin: 1 }], ["l3"]),
      "Soit $x$.",
    );
  });
});

describe("saisie d'une modification", () => {
  it("accepte un texte différent des blocs valides", () => {
    assert.equal(erreurModification({ blocs: "l12 l15", contenu: "  neuf  ", origine: "ancien" }), null);
    assert.equal(erreurModification({ blocs: "l12", contenu: "neuf" }), null);
  });

  it("refuse une sélection vide, un id faux, un texte vide ou inchangé", () => {
    assert.equal(erreurModification({ blocs: "", contenu: "x" }), "Sélectionnez au moins un bloc.");
    assert.equal(erreurModification({ blocs: "   ", contenu: "x" }), "Sélectionnez au moins un bloc.");
    assert.equal(erreurModification({ blocs: "l0", contenu: "x" }), "Identifiant de bloc invalide.");
    assert.equal(erreurModification({ blocs: "l12", contenu: "   " }), "Le contenu est vide.");
    assert.equal(
      erreurModification({ blocs: "l12", contenu: "  même  ", origine: "même" }),
      "Le contenu n'a pas changé.",
    );
    const trop = erreurModification({ blocs: "l12", contenu: "x".repeat(CONTENU_MAX + 1) });
    assert.equal(trop, `Contenu trop long (${CONTENU_MAX} caractères au plus).`);
  });
});
