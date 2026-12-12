# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord jour 1, jour 1 2024 · Revue

## Périmètre

Les cinq pages de l’épreuve 24-MATJ1AN1 ont été lues dans `sujet.txt`. Les deux versions ont été rédigées à partir de l’énoncé et relues dans l’ordre des questions. Les pages 3 et 4 de `sujet.pdf` ont servi à contrôler le QCM et le graphique.

## Précisions sur le sujet et l’extraction

| Emplacement | Observation | Traitement |
| --- | --- | --- |
| Exercice 1, partie B, Q4 | Le début de la partie B pose l’indépendance des tirages. | Le calcul du seuil du ticket d’or applique ce même modèle aux $N$ tirages. L’hypothèse est explicitée dans les deux versions. |
| Exercice 2, page 3 | Le texte et le PDF annoncent cinq questions indépendantes. La page contient quatre items, numérotés de 1 à 4. | Les deux corrigés traitent ces quatre items. |
| Exercice 3, partie A, page 4 | Le graphique de la courbe et de sa tangente est absent de l’extraction texte. Les coordonnées de $A$ et $B$ sont lisibles. | Le calcul de pente et l’équation de tangente utilisent ces coordonnées. Le PDF permet de vérifier la lecture de la convexité et du passage de la courbe à travers la tangente en $A$. La partie B établit la convexité sur les intervalles entiers par le signe de $f''$. |

## Vérifications de fond

- **Exercice 1.** Les probabilités ont été recalculées avec des fractions exactes. On obtient $0{,}428$ pour une épée et $14/107$ pour la rareté conditionnellement à l’obtention d’une épée. Les probabilités d’obtenir au moins deux puis au moins trois objets rares valent environ $0{,}630641$ et $0{,}351253$. Pour le ticket d’or, les probabilités à 41 et 42 tirages se situent de part et d’autre de $0{,}95$.
- **Exercice 2.** Les réponses vérifiées sont **c, d, b, a**. En particulier, à la question 3, les paramètres qui font coïncider les ordonnées et les cotes donnent les abscisses $-11$ et $28$. Les deux droites ont des directions distinctes.
- **Exercice 3.** Le calcul de $f'(1)$ donne la pente 3. Le signe de $f''$ change en 1, où $f'$ atteint son minimum. Les valeurs de $f$ aux deux bornes d’arrondi $1{,}325$ et $1{,}335$ sont de signes opposés. Une dichotomie de contrôle situe le zéro vers $1{,}327864$.
- **Exercice 4.** Les deux relations issues des intégrations par parties et la formule de $I_n$ concordent avec une intégration numérique à plusieurs rangs. La ligne de boucle a été exécutée dans le script du sujet et dans le script du guide. Les deux essais renvoient 4. Le terme $I_3$ vaut environ $0{,}10000807$, ce qui confirme que le seuil strict est franchi au rang suivant.

## Contrôles de forme

Chaque version comporte 22 questions numérotées et 30 réponses en comptant les sous-questions lettrées. Les 40 indications du guide précèdent les solutions correspondantes. Le guide mesure 2,63 fois la taille du brut en caractères. Les délimiteurs mathématiques sont appariés, les relations sont présentées une par ligne et les formules ont été vérifiées avec KaTeX.
