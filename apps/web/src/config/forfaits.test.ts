import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  HREF_CONNEXION_TARIFS,
  HREF_INSCRIPTION_TARIFS,
  IDS_FORFAIT,
  decisionTarif,
  formaterPrix,
  nomForfait,
  normaliserForfait,
  pageTarifs,
  prixMinimumPayant,
  quotasNonAffiches,
  reponseMoyensPaiement,
  type CarteTarif,
} from "./forfaits.ts";

function carte(id: CarteTarif["id"]): CarteTarif {
  const trouvee = pageTarifs().cartes.find((ligne) => ligne.id === id);
  if (!trouvee) throw new Error(id);
  return trouvee;
}

function visible(): string {
  const page = pageTarifs();
  const morceaux = [
    page.titre,
    page.description,
    page.phrase,
    page.note,
    ...page.cartes.flatMap((ligne) => [
      ligne.nom,
      ligne.ligne,
      ligne.prix,
      ligne.periode ?? "",
      ligne.engagement ?? "",
      ...ligne.points,
      ligne.action.libelle,
      ligne.action.type === "lien" ? ligne.action.href : "",
    ]),
    ...page.questions.flatMap((question) => [
      question.question,
      question.reponse,
      question.lien?.libelle ?? "",
      question.lien?.href ?? "",
    ]),
  ];
  return morceaux.join("\n");
}

describe("affichage d'un prix", () => {
  it("sépare les euros et les centimes", () => {
    assert.equal(formaterPrix(0), "0 €");
    assert.equal(formaterPrix(100), "1 €");
    assert.equal(formaterPrix(1), "0,01 €");
    assert.equal(formaterPrix(1234), "12,34 €");
  });

  it("donne le prix payant le plus bas, pour l'accueil", () => {
    assert.equal(prixMinimumPayant(), "4,99 €");
    const payants = pageTarifs().cartes.filter((carte) => carte.periode !== null);
    assert.ok(payants.some((carte) => carte.prix === prixMinimumPayant()));
  });
});

describe("page des forfaits", () => {
  it("publie la grille dans l'ordre, avec des noms distincts des identifiants", () => {
    const page = pageTarifs();
    assert.deepEqual(
      page.cartes.map((ligne) => ligne.id),
      [...IDS_FORFAIT],
    );
    assert.deepEqual(
      page.cartes.map((ligne) => ligne.nom),
      ["Gratuit", "Pro", "Max", "Ultra"],
    );
    assert.equal(page.phrase, "Le catalogue, les sujets et les corrigés sont les mêmes pour tous.");
    assert.equal(
      page.note,
      "Les limites d'usage se réinitialisent régulièrement et peuvent varier.",
    );
    assert.equal(page.cartes.filter((ligne) => ligne.misEnAvant).map((ligne) => ligne.id).join(), "max");
  });

  it("affiche les prix et un usage vague, sans les quotas chiffrés", () => {
    assert.equal(carte("gratuit").prix, "0 €");
    assert.equal(carte("gratuit").periode, null);
    assert.equal(carte("gratuit").engagement, null);
    assert.equal(carte("gratuit").ligne, "Usage limité de l'IA");
    assert.deepEqual(carte("gratuit").points, ["Sujets et rapports de jury", "Corrigés IA", "Entraînement"]);
    assert.deepEqual(carte("gratuit").action, {
      type: "lien",
      href: "/compte/inscription?ensuite=/tarifs",
      libelle: "S'inscrire",
    });

    assert.equal(carte("pro").prix, "4,99 €");
    assert.equal(carte("pro").periode, "/mois");
    assert.equal(carte("pro").engagement, "Sans engagement");
    assert.equal(carte("pro").ligne, "Plus d'usage de l'IA que Gratuit");
    assert.deepEqual(carte("pro").points, ["Dépôt de copies"]);
    assert.equal(carte("pro").action.type, "attente");

    assert.equal(carte("max").prix, "24,99 €");
    assert.equal(carte("max").ligne, "5 fois plus d'usage que Pro");
    assert.deepEqual(carte("max").points, [
      "Dépôt et suivi des copies",
      "Corrections de copies par des enseignants incluses",
    ]);

    assert.equal(carte("ultra").prix, "99,99 €");
    assert.equal(carte("ultra").ligne, "20 fois plus d'usage que Pro");
    assert.deepEqual(carte("ultra").points, [
      "Dépôt et suivi des copies",
      "Corrections de copies par des enseignants incluses",
    ]);
    assert.equal(carte("ultra").misEnAvant, false);
    assert.equal(carte("pro").action.libelle, "Bientôt disponible");
    assert.equal(carte("ultra").action.libelle, "Bientôt disponible");
  });

  it("ne montre pas les quotas chiffrés ni la rémunération des corrections", () => {
    const texte = visible();
    const chiffres = [
      quotasNonAffiches.gratuit.demandesJour,
      quotasNonAffiches.pro.fenetre,
      quotasNonAffiches.pro.semaine,
      quotasNonAffiches.max.fenetre,
      quotasNonAffiches.max.semaine,
      quotasNonAffiches.ultra.fenetre,
      quotasNonAffiches.ultra.semaine,
    ];
    for (const nombre of chiffres) {
      assert.equal(texte.includes(String(nombre)), false);
    }
    assert.equal(texte.includes("par jour"), false);
    assert.equal(texte.includes("par fenêtre"), false);
    assert.equal(texte.includes("par semaine"), false);
    assert.equal(/rémunér|part du forfait/i.test(texte), false);
  });

  it("n'annonce ni une IA sans limite, ni un modèle nommé, ni une filière", () => {
    const texte = visible();
    assert.equal(/illimit/i.test(texte), false);
    assert.equal(/\b(haiku|opus|sonnet|claude|gpt)\b/i.test(texte), false);
    assert.equal(/sp[eé]|filière|niveau/i.test(texte), false);
    assert.equal(texte.includes("next="), false);
    assert.equal(texte.includes("max"), false);
    assert.equal(texte.includes("ultra"), false);
    assert.equal(HREF_INSCRIPTION_TARIFS, "/compte/inscription?ensuite=/tarifs");
  });
});

describe("boutons de paiement", () => {
  it("reste désactivé tant que Stripe n'est pas ouvert", () => {
    const ferme = { paiementOuvert: false, forfaitCompte: null };
    assert.deepEqual(decisionTarif("pro", ferme), carte("pro").action);
    assert.deepEqual(decisionTarif("max", ferme), { type: "attente", libelle: "Bientôt disponible" });
    assert.deepEqual(decisionTarif("ultra", { paiementOuvert: false, forfaitCompte: "pro" }), {
      type: "attente",
      libelle: "Bientôt disponible",
    });
    assert.deepEqual(decisionTarif("gratuit", { paiementOuvert: true, forfaitCompte: null }), {
      type: "lien",
      href: HREF_INSCRIPTION_TARIFS,
      libelle: "S'inscrire",
    });
    assert.equal(reponseMoyensPaiement(false), "Le paiement n'est pas encore ouvert.");
  });

  it("ouvre l'abonnement, la connexion ou le portail selon le compte", () => {
    assert.deepEqual(decisionTarif("pro", { paiementOuvert: true, forfaitCompte: null }), {
      type: "lien",
      href: HREF_CONNEXION_TARIFS,
      libelle: "S'abonner",
    });
    assert.equal(HREF_CONNEXION_TARIFS, "/compte/connexion?ensuite=/tarifs");
    assert.deepEqual(decisionTarif("max", { paiementOuvert: true, forfaitCompte: "gratuit" }), {
      type: "abonnement",
      forfait: "max",
      libelle: "S'abonner",
    });
    assert.deepEqual(decisionTarif("pro", { paiementOuvert: true, forfaitCompte: "pro" }), {
      type: "actuel",
      libelle: "Forfait actuel",
    });
    assert.deepEqual(decisionTarif("ultra", { paiementOuvert: true, forfaitCompte: "pro" }), {
      type: "portail",
      libelle: "Changer de forfait",
    });
    assert.equal(reponseMoyensPaiement(true), "Carte bancaire, en abonnement mensuel sans engagement.");
    assert.equal(nomForfait("ultra"), "Ultra");
    assert.equal(nomForfait("inconnu"), "Gratuit");
    assert.equal(nomForfait("max5"), "Max");
    assert.equal(nomForfait("max20"), "Ultra");
    assert.equal(normaliserForfait("max5"), "max");
    assert.equal(normaliserForfait("max20"), "ultra");
    assert.equal(normaliserForfait("ultra"), "ultra");
    assert.equal(normaliserForfait("inconnu"), null);
    assert.equal(normaliserForfait(undefined), null);
  });
});
