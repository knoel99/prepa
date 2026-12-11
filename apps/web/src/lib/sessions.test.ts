import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { DISCIPLINES } from "./recherche.ts";
import { COCHES_CORRIGE, emojiMatiere, etatCorrigeSession } from "./sessions.ts";

describe("icônes des matières en vue Sessions", () => {
  it("associe un emoji à chaque identifiant de discipline de l'instantané", () => {
    const emojis = DISCIPLINES.map(({ id }) => emojiMatiere({ disciplines: [id] }));
    assert.equal(new Set(emojis).size, DISCIPLINES.length);
    for (const emoji of emojis) assert.match(emoji, /\p{Extended_Pictographic}/u);
  });

  it("emploie la première discipline connue dans l'ordre publié", () => {
    assert.equal(emojiMatiere({ disciplines: ["inconnue", "chimie", "physique"] }), "🧪");
  });

  it("affiche l'emoji neutre si la discipline est absente ou inconnue", () => {
    for (const disciplines of [undefined, [], ["inconnue"]]) {
      assert.equal(emojiMatiere({ disciplines }), "📄");
    }
  });
});

describe("coches des tuiles Sessions", () => {
  it("met une coche avec un corrigé brut ou guidé, y compris pour un ancien instantané", () => {
    assert.equal(etatCorrigeSession({ corrige_brut: true, corrige_guide: false }), "disponible");
    assert.equal(etatCorrigeSession({ corrige_brut: false, corrige_guide: true, corrige_relu: false }), "disponible");
    assert.equal(COCHES_CORRIGE.disponible.symbole, "✓");
  });

  it("met deux coches quand un corrigé publié a été relu", () => {
    assert.equal(etatCorrigeSession({ corrige_brut: true, corrige_guide: false, corrige_relu: true }), "relu");
    assert.equal(etatCorrigeSession({ corrige_brut: false, corrige_guide: true, corrige_relu: true }), "relu");
    assert.equal(COCHES_CORRIGE.relu.symbole, "✓✓");
  });

  it("ne coche pas une copie seule ou une épreuve sans corrigé", () => {
    const copie = { corrige_brut: false, corrige_guide: false, copie_ia: true };
    assert.equal(etatCorrigeSession(copie), null);
    assert.equal(etatCorrigeSession({ corrige_brut: false, corrige_guide: false, corrige_relu: true }), null);
  });
});
