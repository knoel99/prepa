# X MP — Informatique (option) 2001 · Revue du corrigé

## Périmètre

Rédaction originale à partir de l'intégralité du texte de la composition, de la page 41 à la page 47. Les deux versions traitent les douze questions et leurs sous-questions dans l'ordre du sujet. La relecture porte sur les preuves, les conventions de programmation et la cohérence des deux versions. [Énoncé en texte](../../../../sources/annales/x_mp_informatique-option_2001/sujet.txt)

## Limites de l'extraction

| Passage | Limite | Éléments utilisés |
|---|---|---|
| Préambule et Q4 | Les liaisons du dessin sont dégradées par des caractères de contrôle. | Les deux flots, le premier reste nul $f_2(x_3)=0$ et les nombres d'additions sont donnés dans le texte. L'ordre de calcul est celui de Q2. |
| Exemples de la partie II et Q7a | Les traits des polygones et les arcs du dessin déroulé ont disparu de l'extraction. | Les treize segments, dont les cinq cordes, donnent exactement l'arbre de la triangulation de l'octogone. Les raisons invoquées pour les deux contre-exemples figurent dans le texte. |

## Relecture des solutions

| Questions | Point vérifié |
|---|---|
| Q1–Q2 | Le curseur avance d'une case à chaque feuille. Les deux liaisons `let` imposent l'ordre gauche puis droite. L'exception interrompt tous les calculs en attente dès la première somme nulle, y compris si elle survient à la racine. |
| Q3–Q4 | Les trois valeurs non nulles admettent chacune deux couples de fils. La contraction du premier nœud testé conserve l'ordre des tests et donne deux antécédents lorsque le premier test réussit. La somme des probabilités de seuil comptabilise aussi les flots compatibles. Le cas d'une feuille donne une moyenne nulle. |
| Q5–Q6 | Le double comptage distingue les cordes intérieures et les côtés. Les inégalités strictes autorisent une extrémité commune. Le test du cardinal précède celui des paires, ce qui donne la borne demandée même pour une entrée plus longue que $n-3$. |
| Q7–Q8 | Le segment $(1,8)$ se découpe au sommet $6$ dans les données transcrites. Les feuilles restituent les côtés consécutifs. La racine restitue le côté $(1,n)$. L'accumulateur de Q8 ajoute chaque segment une fois. |
| Q9–Q10 | Le produit vide et l'union avec un ensemble vide sont couverts. Le rang dans un bloc est calculé après soustraction des tailles précédentes. Le tableau global `na` est supposé alloué par l'énoncé et les effectifs doivent être représentables en Caml Light. |
| Q11–Q12 | Le rang de Q11 encode exactement les $n-1$ choix de l'arbre, dans l'ordre préfixe. En Q12, le compteur couvre les trois valeurs de la racine et toutes les suites de choix. Le cas du compteur vide est couvert. L'existence admise d'un flot commun garantit un succès avant l'épuisement de la recherche. |

Les programmes Caml Light ont été vérifiés par relecture. Un recoupement combinatoire indépendant a comparé les dénombrements, le nombre d'additions et les flots générés sur 323 175 couples arbre-flot, jusqu'à sept feuilles. Il a vérifié 196 conversions arbre–triangulation jusqu'à l'octogone, les rangs de 6 918 arbres jusqu'à dix feuilles et la présence d'un flot commun pour 1 991 paires d'arbres jusqu'à six feuilles. Le compteur binaire a été vérifié jusqu'à neuf bits, tableau vide compris.

## Contrôle de forme

Les deux versions portent les en-têtes demandés, les sections « Présentation du sujet » et « Bilan », et douze titres de question suivis chacun de « Solution ». Le guidé ajoute des indications avant chaque solution et des rappels de cours. Il compte 33 395 octets, contre 19 757 pour le brut, soit 1,69 fois sa taille. Les vérifications couvrent les délimiteurs mathématiques, la séparation des relations en bloc, les blocs de code et l'absence de caractères de contrôle parasites.
