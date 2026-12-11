# Revue du corrigé — Bac technologique STL — 23-TL3BME1 2023

## Périmètre

Relecture des deux versions (brut et guidé) rédigées directement à partir du sujet de Biochimie, Biologie et Biotechnologies « Valorisation de déchets agricoles par un microorganisme génétiquement modifié ». Le fichier local `sujet.txt` a été lu en entier (présentation, énoncés des 17 questions, légendes et texte des six documents). Le `sujet.pdf` du même dossier a servi à contrôler les éléments graphiques (cartes de plasmides, étapes du clonage, réaction du X-gal, courbes de croissance, schéma métabolique). La relecture porte sur l'exactitude biologique des réponses et leur fidélité au dossier.

## Limites du texte extrait et vérification dans le PDF

| Document et questions | Éléments manquants ou dégradés dans `sujet.txt` | Lecture retenue et méthode de résolution |
| --- | --- | --- |
| Document 1, Q1–Q2 | Les cartes des plasmides (positions des gènes, flèches) sont des images ; seule la légende est en texte. | Le PDF confirme les gènes de chaque carte : pECKA porte `ori`, `KmR`, `lacZ`, `rep` (+ site BamHI) ; pECKB porte en plus `ilvC`, `ilvN`, `ilvB` (insert au BamHI, dans `lacZ`). Tailles lisibles : 5 347 pb et 11 100 pb → insert 5 753 pb. |
| Document 2, Q3–Q5 | Le schéma des étapes du clonage (ouverture, ligation, transformation) est une image. | Le PDF montre l'enchaînement « Ouverture / Enzyme 1 » puis « Ligation / Enzyme 2 », et la mention « C. glutamicum sensible à la kanamycine ; β gal⁻ ». D'où enzyme 1 = restriction, enzyme 2 = ligase, et la mortalité des non transformées sous kanamycine. |
| Document 3, Q6 | Les formules développées du X-gal, du galactose et de l'indigo sont des images. | La légende textuelle suffit : X-gal (incolore) + H₂O → galactose (incolore) + 5,5'-dibromo-4,4'-dichloro-indigo (coloration bleue) sous l'action de la β-galactosidase. |
| Document 4, Q8–Q12 | Les deux graphiques (ln D = f(t) et production de L-valine pour chaque souche) sont des images. Valeurs numériques non extraites. | Lectures graphiques signalées dans les deux corrigés. Phase exponentielle GM lue entre t ≈ 5 h (ln D ≈ 0,7) et t ≈ 10 h (ln D ≈ 3,0) → µexpo ≈ 0,46 h⁻¹, G ≈ 1,5 h. Production maximale : GM ≈ 30, non GM ≈ 5 g·L⁻¹·h⁻¹. Ordres de grandeur destinés à porter la méthode et la conclusion, non des valeurs officielles. |
| Document 5, Q13–Q15 | Le schéma métabolique (voies A et B, coenzymes, carbones) est une image. | Le PDF détaille chaque étape. Voie B : glucose (6C) → 2 pyruvate, net 2 ATP, 2 NADH,H⁺. Voie A : xylose (5C) → xylulose-5-P scindé en acétyl-P (2C) + G3-P (3C), 1 pyruvate, net 1 ATP, 2 NADH,H⁺. La mention « la souche GM ne peut pas réaliser la réaction 1 » (glucose → glucose-6-P) est en texte. |
| Document 6, Q17 | Texte intégral présent dans l'extraction (trois encadrés). | Aucun manque. La démarche danger → situation exposante → événement déclencheur → atteinte et les trois risques des plantes GM sont repris sans ajout extérieur. |

## Points de fond contrôlés

- **Q1–Q2.** Gènes communs (`ori`, `KmR`, `lacZ`, `rep`) et insert (`ilvC`, `ilvN`, `ilvB`) conformes aux cartes. Le calcul de l'insert par simple différence de tailles est justifié : l'insert est ajouté au vecteur ouvert sans excision, donc 11 100 − 5 347 = 5 753 pb.
- **Q3–Q4.** Enzyme 1 = enzyme de restriction (BamHI), enzyme 2 = ADN ligase. L'inactivation de `lacZ` est bien expliquée par la position du site BamHI à l'intérieur de `lacZ` (inactivation insertionnelle), cohérente avec les deux segments `lacZ` visibles de part et d'autre de l'insert sur la carte de pECKB.
- **Q5–Q7.** Logique de la double sélection vérifiée : kanamycine (survie des transformées porteuses de `KmR`) puis X-gal (bleu si `lacZ` fonctionnel, blanc si inactivé). Les colonies GM recherchées sont blanches et résistantes. Pas de confusion entre les deux marqueurs.
- **Q8–Q10.** La méthode (pente de ln D en phase exponentielle, puis G = ln 2/µexpo) est exacte et indépendante de la lecture. La conclusion de Q10 (modification sans effet notable sur la croissance, G_GM ≈ G_non GM) est cohérente avec l'allure voisine des deux courbes ; elle est présentée comme tributaire de la lecture du graphique.
- **Q11–Q12.** Production associée à la croissance (phase exponentielle). L'argumentation C4 de Q12 est bien chiffrée (rapport des débits ≈ 6) et conditionnée à la croissance comparable établie en Q10.
- **Q13–Q14.** Bilans contrôlés étape par étape : ATP net et NADH,H⁺ corrects pour chaque voie, conservation du carbone respectée (xylose 5C → 3C + 2C). Le rendement de la voie A, 1 + 2 × 3 = 7 ATP par mole de xylose, découle du bilan net de Q13 (ATP net = 1, non 2) : point de vigilance signalé par un encadré « Piège » dans le guidé.
- **Q15–Q16.** L'intérêt de la souche GM (blocage de la réaction 1 → usage exclusif du xylose des déchets végétaux) et le tableau comparatif ne reprennent que des caractéristiques effectivement établies dans les trois parties.
- **Q17.** Synthèse fidèle au document 6 : les trois risques des plantes GM et la démarche en quatre termes y figurent ; aucune donnée ni référence extérieure n'a été ajoutée.

## Choix de rédaction

L'épreuve est traitée au gabarit à questions (17 questions, de Q1 à Q17), la question de synthèse C5 (Q17) étant rédigée comme une solution de question, structurée en étapes de la démarche d'analyse des risques. Le tableau-bilan de Q16 est intégré en Markdown. Aucune figure n'a été reconstruite : les documents images ont été exploités par leurs légendes, leurs relations et leur lecture directe dans le PDF, et les seules grandeurs non certaines (µexpo, G, productions du document 4) sont explicitement présentées comme des lectures graphiques, dans les deux corrigés et ci-dessus.

**Erreurs majeures : 0. Erreurs mineures : 0. Questions non traitées : 0 (17/17).**
