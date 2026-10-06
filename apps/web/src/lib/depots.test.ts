import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  dateDepot,
  erreurSaisieDepot,
  formatNote,
  hrefNouveauDepot,
  libelleStatut,
  retourDepotSur,
} from "./depots.ts";

const FICHIER = { size: 120, name: "copie.md" };
const LONG = "x".repeat(40);

describe("dépôts", () => {
  it("nomme les états", () => {
    assert.equal(libelleStatut("en_file"), "En file d'attente");
    assert.equal(libelleStatut("en_cours"), "Notation en cours");
    assert.equal(libelleStatut("note"), "Notée");
    assert.equal(libelleStatut("echec"), "Échec de la notation");
    assert.equal(libelleStatut("autre"), "État inconnu");
  });

  it("n'accepte qu'un retour interne", () => {
    assert.equal(retourDepotSur("/compte/depots"), "/compte/depots");
    assert.equal(retourDepotSur("/compte/depots/12"), "/compte/depots/12");
    assert.equal(
      retourDepotSur("/compte/depots/nouveau?epreuve=x-ens_mp_maths-a_2022"),
      "/compte/depots/nouveau?epreuve=x-ens_mp_maths-a_2022",
    );
    assert.equal(retourDepotSur("/compte/depots/nouveau?epreuve=../admin"), "/compte/depots");
    assert.equal(retourDepotSur("https://exemple.test"), "/compte/depots");
    assert.equal(retourDepotSur("/compte/export"), "/compte/depots");
  });

  it("prépare l'adresse de dépôt", () => {
    assert.equal(hrefNouveauDepot(), "/compte/depots/nouveau");
    assert.equal(
      hrefNouveauDepot("x-ens_mp_maths-a_2022"),
      "/compte/depots/nouveau?epreuve=x-ens_mp_maths-a_2022",
    );
    assert.equal(hrefNouveauDepot("pas un slug"), "/compte/depots/nouveau");
  });

  it("refuse une saisie incomplète", () => {
    assert.equal(
      erreurSaisieDepot({ slug: "", contenu: LONG, fichier: null }),
      "Indiquez l'épreuve du catalogue (son identifiant).",
    );
    assert.equal(
      erreurSaisieDepot({ slug: "x-ens_mp_maths-a_2022", contenu: "court", fichier: null }),
      "La copie doit contenir au moins 40 caractères.",
    );
    assert.equal(
      erreurSaisieDepot({ slug: "x-ens_mp_maths-a_2022", contenu: "", fichier: null }),
      "Collez la copie ou joignez un fichier Markdown ou PDF.",
    );
    assert.equal(
      erreurSaisieDepot({ slug: "x-ens_mp_maths-a_2022", contenu: LONG, fichier: FICHIER }),
      "Envoyez le texte ou un fichier, pas les deux.",
    );
    assert.equal(
      erreurSaisieDepot({
        slug: "x-ens_mp_maths-a_2022",
        contenu: "",
        fichier: { size: 10, name: "copie.docx" },
      }),
      "Joignez un Markdown (.md, .txt) ou un PDF.",
    );
    assert.equal(
      erreurSaisieDepot({ slug: "x-ens_mp_maths-a_2022", contenu: "", fichier: FICHIER }),
      null,
    );
    assert.equal(
      erreurSaisieDepot({ slug: "x-ens_mp_maths-a_2022", contenu: LONG, fichier: null }),
      null,
    );
  });

  it("affiche une note ou un tiret", () => {
    assert.equal(formatNote(12.4), "12,4");
    assert.equal(formatNote(null), "—");
    assert.match(dateDepot("2026-10-06T14:00:00Z"), /2026/);
    assert.equal(dateDepot("pas-une-date"), "pas-une-date");
  });
});
