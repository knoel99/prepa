import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";

import fc from "fast-check";

import {
  ATTRIBUT_BARRE_SELECTION,
  SELECTION_VIDE,
  effacerDepuisDocument,
  gestePointeur,
  ignorerClicPourTexte,
  messageSelection,
  modificateurBascule,
  preparerGesteModifie,
  reduireSelection,
} from "./selectionBlocs.ts";

const ORDRE = ["l1", "l2", "l3", "l4", "l5", "l8-10"];

describe("sélection de blocs", () => {
  it("un clic remplace, un second clic sur le même bloc ne change rien", () => {
    const une = reduireSelection(SELECTION_VIDE, ORDRE, gestePointeur("l2", { shift: false, toggle: false }));
    assert.deepEqual(une, { ids: ["l2"], ancre: "l2", actif: "l2" });
    assert.equal(reduireSelection(une, ORDRE, { type: "remplacer", id: "l2" }), une);
  });

  it("cmd-clic bascule et remet les ids dans l'ordre du document", () => {
    const a = reduireSelection(SELECTION_VIDE, ORDRE, { type: "remplacer", id: "l4" });
    const b = reduireSelection(a, ORDRE, { type: "basculer", id: "l1" });
    const c = reduireSelection(b, ORDRE, { type: "basculer", id: "l3" });
    assert.deepEqual(c.ids, ["l1", "l3", "l4"]);
    assert.equal(c.ancre, "l3");
    const retire = reduireSelection(c, ORDRE, { type: "basculer", id: "l1" });
    assert.deepEqual(retire.ids, ["l3", "l4"]);
    assert.equal(retire.ancre, "l1");
    assert.deepEqual(a.ids, ["l4"]);
  });

  it("maj-clic prend la plage, garde l'ancre, et se relit à l'envers", () => {
    const a = reduireSelection(SELECTION_VIDE, ORDRE, { type: "remplacer", id: "l2" });
    const b = reduireSelection(a, ORDRE, { type: "plage", id: "l5" });
    assert.deepEqual(b.ids, ["l2", "l3", "l4", "l5"]);
    assert.equal(b.ancre, "l2");
    assert.equal(b.actif, "l5");
    const c = reduireSelection(b, ORDRE, { type: "plage", id: "l1" });
    assert.deepEqual(c.ids, ["l1", "l2"]);
    assert.equal(c.ancre, "l2");
  });

  it("maj-clic sans ancre ne sélectionne que le bloc", () => {
    const b = reduireSelection(SELECTION_VIDE, ORDRE, { type: "plage", id: "l4" });
    assert.deepEqual(b.ids, ["l4"]);
    assert.equal(b.ancre, "l4");
  });

  it("cmd+maj ajoute la plage sans retirer le reste", () => {
    let e = reduireSelection(SELECTION_VIDE, ORDRE, { type: "remplacer", id: "l1" });
    e = reduireSelection(e, ORDRE, { type: "basculer", id: "l5" });
    e = reduireSelection(e, ORDRE, { type: "plage-ajouter", id: "l3" });
    assert.deepEqual(e.ids, ["l1", "l3", "l4", "l5"]);
    assert.equal(e.ancre, "l5");
  });

  it("les flèches déplacent, maj+flèche étend, le bout de liste ne bouge plus", () => {
    const a = reduireSelection(SELECTION_VIDE, ORDRE, {
      type: "deplacer",
      sens: 1,
      etendre: false,
      depuis: null,
    });
    assert.deepEqual(a.ids, ["l1"]);
    const b = reduireSelection(a, ORDRE, { type: "deplacer", sens: 1, etendre: false, depuis: "l1" });
    assert.deepEqual(b.ids, ["l2"]);
    const c = reduireSelection(b, ORDRE, { type: "deplacer", sens: 1, etendre: true, depuis: "l2" });
    assert.deepEqual(c.ids, ["l2", "l3"]);
    assert.equal(c.ancre, "l2");
    const haut = reduireSelection(SELECTION_VIDE, ORDRE, {
      type: "deplacer",
      sens: -1,
      etendre: false,
      depuis: null,
    });
    assert.deepEqual(haut.ids, ["l8-10"]);
    const bout = reduireSelection(haut, ORDRE, { type: "deplacer", sens: 1, etendre: false, depuis: "l8-10" });
    assert.equal(bout, haut);
  });

  it("tout sélectionne dans l'ordre, un id inconnu et Échap laissent un état stable", () => {
    const a = reduireSelection(SELECTION_VIDE, ORDRE, { type: "remplacer", id: "l3" });
    const tout = reduireSelection(a, ORDRE, { type: "tout" });
    assert.deepEqual(tout.ids, ORDRE);
    assert.equal(tout.actif, "l3");
    assert.equal(reduireSelection(tout, ORDRE, { type: "remplacer", id: "l99" }), tout);
    assert.equal(reduireSelection(tout, ORDRE, { type: "vider" }), SELECTION_VIDE);
    assert.equal(reduireSelection(SELECTION_VIDE, ORDRE, { type: "vider" }), SELECTION_VIDE);
  });

  it("le surlignage de texte laisse passer maj et cmd, et bloque le clic nu", () => {
    assert.equal(ignorerClicPourTexte({ shift: false, toggle: false }, true), true);
    assert.equal(ignorerClicPourTexte({ shift: true, toggle: false }, true), false);
    assert.equal(ignorerClicPourTexte({ shift: false, toggle: true }, true), false);
    assert.equal(ignorerClicPourTexte({ shift: true, toggle: true }, true), false);
    assert.equal(ignorerClicPourTexte({ shift: false, toggle: false }, false), false);
  });

  it("glisser en majuscule prend la plage jusqu'au bloc relâché", () => {
    const vide = preparerGesteModifie(SELECTION_VIDE, ORDRE, "l2", "l5", { shift: true, toggle: false });
    assert.deepEqual(vide.ids, ["l2", "l3", "l4", "l5"]);
    assert.equal(vide.ancre, "l2");
    assert.equal(vide.actif, "l5");

    const ancre = reduireSelection(SELECTION_VIDE, ORDRE, { type: "remplacer", id: "l1" });
    const suite = preparerGesteModifie(ancre, ORDRE, "l3", "l5", { shift: true, toggle: false });
    assert.deepEqual(suite.ids, ["l1", "l2", "l3", "l4", "l5"]);
    assert.equal(suite.ancre, "l1");

    const meme = preparerGesteModifie(SELECTION_VIDE, ORDRE, "l4", "l4", { shift: true, toggle: false });
    assert.deepEqual(meme.ids, ["l4"]);

    const ajoute = preparerGesteModifie(ancre, ORDRE, "l1", "l4", { shift: false, toggle: true });
    assert.deepEqual(ajoute.ids, ["l1", "l4"]);
    assert.equal(ajoute.ancre, "l4");
  });

  it("les gestes du pointeur et la plateforme", () => {
    assert.deepEqual(gestePointeur("l2", { shift: false, toggle: false }), { type: "remplacer", id: "l2" });
    assert.deepEqual(gestePointeur("l2", { shift: true, toggle: false }), { type: "plage", id: "l2" });
    assert.deepEqual(gestePointeur("l2", { shift: false, toggle: true }), { type: "basculer", id: "l2" });
    assert.deepEqual(gestePointeur("l2", { shift: true, toggle: true }), { type: "plage-ajouter", id: "l2" });
    assert.equal(modificateurBascule({ metaKey: true, ctrlKey: false }, true), true);
    assert.equal(modificateurBascule({ metaKey: false, ctrlKey: true }, true), false);
    assert.equal(modificateurBascule({ metaKey: false, ctrlKey: true }, false), true);
    assert.equal(modificateurBascule({ metaKey: false, ctrlKey: false }, false), false);
  });

  it("l'annonce nomme les lignes, et se tait au-delà de huit blocs", () => {
    assert.equal(messageSelection([]), "Sélection effacée");
    assert.equal(messageSelection(["l12"]), "1 bloc sélectionné, ligne 12");
    assert.equal(messageSelection(["l13-17", "l20"]), "2 blocs sélectionnés, lignes 13 à 17, ligne 20");
    assert.equal(messageSelection(["a", "b", "c", "d", "e", "f", "g", "h", "i"]), "9 blocs sélectionnés");
  });

  it("le viewer branche la sélection sur une copie, et le bloc choisi ne s'élargit pas", () => {
    const source = readFileSync(new URL("../components/CopieViewer.tsx", import.meta.url), "utf8");
    assert.match(source, /brancherSelectionBlocs\(article/);
    assert.match(source, /if \(!article \|\| !html \|\| !slug\) return/);
    assert.match(source, /className="copie-prose min-w-0 max-w-full /);

    const css = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");
    const debut = css.indexOf('.copie-prose [data-bloc][data-selectionne="true"]');
    assert.ok(debut >= 0);
    const regle = css.slice(debut, css.indexOf("}", debut));
    assert.match(regle, /background:\s*var\(--color-sanguine-doux\);/);
    assert.match(regle, /box-shadow:\s*inset 3px 0 0 var\(--color-sanguine\);/);
    assert.match(css, /--color-sanguine-doux:\s*#f3eaea;/);
    assert.match(css, /--color-sanguine:\s*#6b2d2d;/);
    assert.equal(/margin|padding|width/.test(regle), false);
    assert.match(css, /@media \(hover: hover\) \{\s*\n\s*\.copie-prose \[data-bloc\]:hover/);
  });
  it("un clic ou Échap hors de la copie et de la barre efface la sélection", () => {
    const article = { nom: "article" } as unknown as EventTarget;
    const barre = { hasAttribute: (nom: string) => nom === ATTRIBUT_BARRE_SELECTION } as unknown as EventTarget;
    const ailleurs = { hasAttribute: () => false } as unknown as EventTarget;
    const doc = {} as EventTarget;
    // Marge, en-tête, sommaire : la barre se ferme.
    assert.equal(effacerDepuisDocument([ailleurs, doc], article, { selection: 2 }), true);
    // Dans la copie : l'article gère lui-même le clic.
    assert.equal(effacerDepuisDocument([ailleurs, article, doc], article, { selection: 2 }), false);
    // Dans la barre (bouton retiré entre-temps par React : le chemin est figé à l'envoi).
    assert.equal(effacerDepuisDocument([ailleurs, barre, doc], article, { selection: 2 }), false);
    // Rien de choisi, clic secondaire ou modifié : rien à faire.
    assert.equal(effacerDepuisDocument([ailleurs], article, { selection: 0 }), false);
    assert.equal(effacerDepuisDocument([ailleurs], article, { selection: 1, bouton: 2 }), false);
    assert.equal(effacerDepuisDocument([ailleurs], article, { selection: 1, modifie: true }), false);
  });

  it("la barre a un bouton Fermer, écoute Échap et branche le vidage", () => {
    const barre = readFileSync(new URL("../components/QuestionBlocs.tsx", import.meta.url), "utf8");
    assert.match(barre, /className="question-bloc__fermer"/);
    assert.match(barre, /aria-label="Fermer et désélectionner"/);
    assert.match(barre, /\[ATTRIBUT_BARRE_SELECTION\]/);
    assert.match(barre, /new CustomEvent\(EVENEMENT_VIDER_SELECTION\)/);
    assert.match(barre, /onKeyDown=\{surTouche\}/);
    const source = readFileSync(new URL("./selectionBlocs.ts", import.meta.url), "utf8");
    assert.match(source, /article\.addEventListener\(EVENEMENT_VIDER_SELECTION/);
    assert.match(source, /document\.addEventListener\("click", surClicDocument\)/);
    assert.match(source, /document\.removeEventListener\("click", surClicDocument\)/);
  });
});

describe("propriétés (fast-check) : sélection de blocs", () => {
  const ORDRE_P = ["l1", "l2", "l3-4", "l5", "l7", "l9-12"];
  const id = fc.constantFrom(...ORDRE_P, "l99");
  const geste = fc.oneof(
    id.map((i) => ({ type: "remplacer" as const, id: i })),
    id.map((i) => ({ type: "basculer" as const, id: i })),
    id.map((i) => ({ type: "plage" as const, id: i })),
    id.map((i) => ({ type: "plage-ajouter" as const, id: i })),
    fc.record({
      type: fc.constant("deplacer" as const),
      sens: fc.constantFrom(-1 as const, 1 as const),
      etendre: fc.boolean(),
      depuis: fc.option(id, { nil: null }),
    }),
    fc.constant({ type: "tout" as const }),
    fc.constant({ type: "vider" as const }),
  );

  it("les ids restent des blocs du document, dans son ordre, sans doublon", () => {
    fc.assert(
      fc.property(fc.array(geste, { maxLength: 30 }), (gestes) => {
        let etat = SELECTION_VIDE;
        for (const g of gestes) {
          etat = reduireSelection(etat, ORDRE_P, g);
          const positions = etat.ids.map((i) => ORDRE_P.indexOf(i));
          assert.ok(positions.every((p) => p >= 0), "id hors du document");
          assert.ok(positions.every((p, k) => k === 0 || p > positions[k - 1]!), "ordre du document");
        }
      }),
    );
  });

  it("basculer deux fois le même bloc rend la même sélection", () => {
    fc.assert(
      fc.property(fc.array(geste, { maxLength: 15 }), fc.constantFrom(...ORDRE_P), (gestes, cible) => {
        const etat = gestes.reduce((e, g) => reduireSelection(e, ORDRE_P, g), SELECTION_VIDE);
        const aller = reduireSelection(etat, ORDRE_P, { type: "basculer", id: cible });
        const retour = reduireSelection(aller, ORDRE_P, { type: "basculer", id: cible });
        assert.deepEqual(retour.ids, etat.ids);
      }),
    );
  });
});
