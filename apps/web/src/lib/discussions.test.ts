import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  CORPS_MAX,
  TITRE_MAX,
  ancreQuestionValide,
  dateCourte,
  erreurCorps,
  erreurSaisieFil,
  hrefAncreCopie,
  hrefBlocCopie,
  hrefDiscussions,
  libelleAuteur,
  libelleNbFils,
  libelleNbMessages,
  lireAncreQuestion,
  lireIdFil,
  messageErreurApi,
  nbFils,
  slugValide,
} from "./discussions.ts";

describe("adresse des discussions", () => {
  it("ouvre l'onglet ou un fil", () => {
    assert.equal(hrefDiscussions("ccinp_mp_maths-1_2024"), "/epreuves/ccinp_mp_maths-1_2024?doc=discussions");
    assert.equal(
      hrefDiscussions("ccinp_mp_maths-1_2024", 12),
      "/epreuves/ccinp_mp_maths-1_2024?doc=discussions&thread=12",
    );
    assert.equal(hrefDiscussions("a", null), "/epreuves/a?doc=discussions");
    assert.equal(
      hrefDiscussions("ccinp_mpi_maths-1_2026", null, "exercice-i-requêtes-sql-question-1"),
      "/epreuves/ccinp_mpi_maths-1_2026?doc=discussions&ancre_question=exercice-i-requ%C3%AAtes-sql-question-1",
    );
    assert.equal(
      hrefAncreCopie("ccinp_mpi_maths-1_2026", "exercice-i-requêtes-sql"),
      "/epreuves/ccinp_mpi_maths-1_2026?doc=copie#exercice-i-requ%C3%AAtes-sql",
    );
    assert.equal(
      hrefBlocCopie("x-ens_mp_maths-a_2022", "l13-17"),
      "/epreuves/x-ens_mp_maths-a_2022?doc=copie#l13-17",
    );
  });

  it("n'accepte qu'un id de titre", () => {
    assert.equal(ancreQuestionValide("exercice-i-requêtes-sql-question-1"), true);
    assert.equal(ancreQuestionValide("partie-a-question-1-2"), true);
    assert.equal(ancreQuestionValide(""), false);
    assert.equal(ancreQuestionValide("Pas un slug"), false);
    assert.equal(ancreQuestionValide("a--b"), false);
    assert.equal(lireAncreQuestion("  partie-a-question-1  "), "partie-a-question-1");
    assert.equal(lireAncreQuestion("Question 1"), null);
  });

  it("ne garde qu'un identifiant entier positif", () => {
    assert.equal(lireIdFil("12"), 12);
    assert.equal(lireIdFil(["7", "8"]), 7);
    for (const mauvais of [undefined, null, "", "0", "-3", "1.5", "12abc", "abc", "99999999999999999"]) {
      assert.equal(lireIdFil(mauvais), null, String(mauvais));
    }
  });

  it("refuse un slug qui sortirait du chemin", () => {
    assert.ok(slugValide("x-ens_mp_maths-a_2022"));
    assert.ok(!slugValide("../auth"));
    assert.ok(!slugValide("a/b"));
    assert.ok(!slugValide(""));
  });
});

describe("libellés", () => {
  it("nomme l'auteur sans pseudonyme", () => {
    assert.equal(libelleAuteur(4, 4), "Vous");
    assert.equal(libelleAuteur(4, 5), "Membre n° 4");
    assert.equal(libelleAuteur(4, null), "Membre n° 4");
    assert.equal(libelleAuteur(null, 4), "Compte supprimé");
  });

  it("accorde les nombres", () => {
    assert.equal(libelleNbFils(1), "1 fil");
    assert.equal(libelleNbFils(3), "3 fils");
    assert.equal(libelleNbMessages(1), "1 message");
    assert.equal(libelleNbMessages(0), "0 messages");
  });

  it("lit le compteur d'une épreuve", () => {
    assert.equal(nbFils({ a: 2 }, "a"), 2);
    assert.equal(nbFils({ a: 2 }, "b"), 0);
    assert.equal(nbFils({ a: "2" }, "a"), 0);
    assert.equal(nbFils(null, "a"), 0);
  });

  it("date en heure de Paris", () => {
    assert.match(dateCourte("2026-10-05T08:13:41Z"), /5 oct\. 2026.*10:13/);
    assert.equal(dateCourte("pas une date"), "");
  });
});

describe("saisie", () => {
  it("valide titre et message comme l'API", () => {
    assert.equal(erreurSaisieFil({ titre: "  ab ", corps: "x" }), "Titre trop court.");
    assert.match(erreurSaisieFil({ titre: "a".repeat(TITRE_MAX + 1), corps: "x" }) ?? "", /trop long/);
    assert.equal(erreurSaisieFil({ titre: "Question 3", corps: "   " }), "Le message est vide.");
    assert.equal(erreurSaisieFil({ titre: "Question 3", corps: "Pourquoi ?" }), null);
    assert.equal(
      erreurSaisieFil({ titre: "Question 3", corps: "Pourquoi ?", ancreQuestion: "Pas un slug" }),
      "Ancre de question invalide.",
    );
    assert.equal(
      erreurSaisieFil({ titre: "Question 3", corps: "Pourquoi ?", ancreQuestion: "question-1-a" }),
      null,
    );
    assert.equal(
      erreurSaisieFil({ titre: "Question 3", corps: "Pourquoi ?", blocs: "l12 l13-17" }),
      null,
    );
    assert.equal(
      erreurSaisieFil({ titre: "Question 3", corps: "Pourquoi ?", blocs: "l12 bloc" }),
      "Identifiant de bloc invalide.",
    );
    assert.match(erreurCorps("a".repeat(CORPS_MAX + 1)) ?? "", /trop long/);
  });

  it("lit l'erreur renvoyée par DRF", () => {
    assert.equal(messageErreurApi({ detail: "Réservé." }, "repli"), "Réservé.");
    assert.equal(messageErreurApi({ titre: ["Titre trop court."] }, "repli"), "Titre trop court.");
    assert.equal(messageErreurApi(null, "repli"), "repli");
  });
});
