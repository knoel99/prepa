import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  ETIQUETTE,
  destinationApresCompte,
  erreurDemande,
  hrefPartie,
  libelleConcoursInedit,
  libelleMode,
  lireDetail,
  lirePageSujets,
  partieDemandee,
} from "./entrainement.ts";

const resume = {
  slug: "a".repeat(32),
  epreuve: "A",
  concours: "X-ENS",
  filiere: "MP",
  matiere: "Maths A",
  annee: 2026,
  theme: "réduction",
  mode: "hors-ligne",
  etiquette: ETIQUETTE,
  cree_le: "2026-10-06T16:00:00Z",
};

describe("demande de sujet", () => {
  it("accepte les épreuves et les sessions proposées", () => {
    assert.equal(erreurDemande("A", "2026", ""), null);
    assert.equal(erreurDemande("B", "2020", "séries"), null);
    assert.equal(erreurDemande("C", "2026", ""), "Choisissez Maths A ou Maths B.");
    assert.equal(erreurDemande("A", "2019", ""), "Choisissez une session de style proposée.");
    assert.match(erreurDemande("A", "2026", "x".repeat(201)) ?? "", /trop long/);
  });

  it("limite le retour aux pages prévues", () => {
    assert.equal(destinationApresCompte("/entrainement"), "/entrainement");
    assert.equal(destinationApresCompte(`/entrainement/${"ab".repeat(16)}`), `/entrainement/${"ab".repeat(16)}`);
    assert.equal(destinationApresCompte("/epreuves/demo_mp_maths-a_2024?doc=copie"), "/epreuves/demo_mp_maths-a_2024?doc=copie");
    assert.equal(destinationApresCompte("/epreuves/demo_mp_maths-a_2024?doc=sujet"), "/epreuves/demo_mp_maths-a_2024?doc=sujet");
    assert.equal(destinationApresCompte("/epreuves/demo_mp_maths-a_2024?doc=admin"), "/compte");
    assert.equal(destinationApresCompte("https://example.com"), "/compte");
    assert.equal(destinationApresCompte("/entrainement/../compte"), "/compte");
    assert.equal(destinationApresCompte("//entrainement"), "/compte");
    assert.equal(destinationApresCompte(""), "/compte");
    assert.equal(destinationApresCompte("/tarifs"), "/tarifs");
    assert.equal(destinationApresCompte("/tarifs/pro"), "/compte");
    assert.equal(destinationApresCompte("/tarifs?next=/admin"), "/compte");
  });
});

describe("libellés", () => {
  it("distingue l'exemple du moteur, et X de X-ENS", () => {
    assert.equal(libelleMode("moteur"), "Produit par le moteur");
    assert.equal(libelleMode("openrouter"), "Rédigé par un modèle");
    assert.equal(libelleMode("hors-ligne"), "Exemple hors-ligne");
    assert.equal(libelleConcoursInedit("X"), "X");
    assert.equal(libelleConcoursInedit("X-ENS"), "X-ENS");
    assert.equal(ETIQUETTE.includes("non officiel"), true);
  });

  it("n'ouvre la copie ou la notice que si le texte existe", () => {
    assert.equal(partieDemandee("copie", { copie: false, notice: true }), "sujet");
    assert.equal(partieDemandee("notice", { copie: true, notice: true }), "notice");
    assert.equal(hrefPartie("a".repeat(32), "sujet"), `/entrainement/${"a".repeat(32)}`);
    assert.equal(hrefPartie("a".repeat(32), "copie"), `/entrainement/${"a".repeat(32)}?partie=copie`);
  });
});

describe("réponse API", () => {
  it("lit la page et refuse une clé d'annale", () => {
    assert.equal(lirePageSujets({ results: [resume] })?.length, 1);
    assert.equal(lirePageSujets({ results: [{ ...resume, slug: "non" }] }), null);
    const detail = lireDetail({
      ...resume,
      contenu: "énoncé",
      copie: "",
      notice: "",
      cle_sujet: `inedits/${resume.slug}/sujet.md`,
    });
    assert.equal(detail?.cle_sujet.startsWith("inedits/"), true);
    assert.equal(
      lireDetail({ ...resume, contenu: "x", copie: "", notice: "", cle_sujet: "annales/x/sujet.md" }),
      null,
    );
  });
});
