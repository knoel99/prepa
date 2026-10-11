import assert from "node:assert/strict";
import { describe, it } from "node:test";

import {
  HREF_INSCRIPTION_TARIFS,
  IDS_FORFAIT,
  formaterPrix,
  pageTarifs,
  texteQuotaFenetre,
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
    ...page.cartes.flatMap((ligne) => [
      ligne.nom,
      ligne.ligne,
      ligne.prix,
      ligne.periode ?? "",
      ligne.engagement ?? "",
      ligne.quota ?? "",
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
});

describe("quota d'une fenêtre", () => {
  it("écrit le nombre de demandes, la fenêtre et la semaine", () => {
    assert.equal(
      texteQuotaFenetre(2, 5, 7),
      "2 demandes IA par fenêtre de 5 h et 7 par semaine",
    );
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
      ["Gratuit", "Pro", "Max x5", "Max x20"],
    );
    assert.equal(page.phrase, "Le catalogue, les sujets et les corrigés sont les mêmes pour tous.");
    assert.equal(page.cartes.filter((ligne) => ligne.misEnAvant).map((ligne) => ligne.id).join(), "max5");
  });

  it("affiche les prix, les quotas et le suivi décidés pour chaque forfait", () => {
    assert.equal(carte("gratuit").prix, "0 €");
    assert.equal(carte("gratuit").periode, null);
    assert.equal(carte("gratuit").engagement, null);
    assert.equal(carte("gratuit").ligne, "3 demandes IA par jour, sans suivi");
    assert.deepEqual(carte("gratuit").points, ["Catalogue", "Sujets", "Corrigés", "Entraînement"]);
    assert.deepEqual(carte("gratuit").action, {
      type: "lien",
      href: "/compte/inscription?ensuite=/tarifs",
      libelle: "S'inscrire",
    });

    assert.equal(carte("pro").prix, "4,99 €");
    assert.equal(carte("pro").periode, "/mois");
    assert.equal(carte("pro").engagement, "Sans engagement");
    assert.equal(carte("pro").ligne, "10 demandes IA par fenêtre de 5 h et 60 par semaine, sans suivi");
    assert.deepEqual(carte("pro").points, ["Dépôt de copies"]);
    assert.equal(carte("pro").action.type, "attente");

    assert.equal(carte("max5").prix, "24,99 €");
    assert.equal(carte("max5").ligne, "5 fois Pro, avec le suivi");
    assert.equal(carte("max5").quota, "50 demandes IA par fenêtre de 5 h et 300 par semaine");
    assert.deepEqual(carte("max5").points, ["Dépôt et suivi des copies"]);

    assert.equal(carte("max20").prix, "99,99 €");
    assert.equal(carte("max20").ligne, "20 fois Pro, avec le suivi");
    assert.equal(carte("max20").quota, "200 demandes IA par fenêtre de 5 h et 1200 par semaine");
    assert.equal(carte("max20").misEnAvant, false);
    assert.equal(carte("pro").action.libelle, "Bientôt disponible");
    assert.equal(carte("max20").action.libelle, "Bientôt disponible");
  });

  it("n'annonce ni une IA sans limite, ni un modèle nommé, ni une filière", () => {
    const texte = visible();
    assert.equal(/illimit/i.test(texte), false);
    assert.equal(/\b(haiku|opus|sonnet|claude|gpt)\b/i.test(texte), false);
    assert.equal(/sp[eé]|filière|niveau/i.test(texte), false);
    assert.equal(texte.includes("next="), false);
    assert.equal(texte.includes("max5"), false);
    assert.equal(texte.includes("max20"), false);
    assert.equal(HREF_INSCRIPTION_TARIFS, "/compte/inscription?ensuite=/tarifs");
  });
});
