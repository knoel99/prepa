# Bac général Terminale — Mathématiques (spécialité) (octobre) — Nouvelle-Calédonie sujet 2, jour 2 2022 · Revue

## Périmètre

La relecture porte sur les deux corrigés de l’épreuve `22-MATJ2NC1`. Les six pages de `sujet.txt` ont été lues, puis le PDF du dépôt a servi à vérifier la figure et les notations dégradées par l’extraction. Les quatre exercices représentent 20 questions numérotées et 35 réponses en comptant séparément les sous-questions lettrées. Le candidat en choisissait trois parmi les quatre exercices le jour de l’épreuve.

## Vérifications

| Repère | Vérification |
| --- | --- |
| Exercice 1, Q1 | Les deux chemins de réussite ont pour probabilités $0{,}15$ et $0{,}2625$. Leur somme vaut $0{,}4125$. La conditionnelle demandée est $7/11$, arrondie à $0{,}64$. |
| Exercice 1, Q2 et Q3 | Quatre échecs correspondent à six réussites. Les deux calculs incluent cette borne et donnent environ $0{,}973976$ et $0{,}094934$. L’arrondi direct donne $0{,}97$ et $0{,}09$. Pour le seuil de $0{,}99$, dix tirs donnent environ $0{,}98654$ et onze tirs environ $0{,}99125$. |
| Exercice 2, Q1 à Q4 | La dérivée $\ln x$ et la dérivée seconde $1/x$ donnent respectivement le minimum en $1$ et la stricte convexité. Les valeurs de $f$ en $4{,}3$ et $4{,}4$ encadrent le zéro par changement de signe. |
| Exercice 2, Q5 | Le signe est encore négatif en $4{,}31$ et devient positif en $4{,}32$. L’exécution locale de `seuil(0.01)` donne le flottant `4.319999999999999`, soit $4{,}32$ au centième. Le résultat fournit une borne par excès de la racine. |
| Exercice 3, Q1 à Q5 | Le pavé a un volume de $96$ et la pyramide de $16$ en unités de volume. Les deux produits scalaires avec le vecteur normal sont nuls. La droite de l’antenne et la trajectoire se coupent à la cote $6$, au-dessus des cotes $5$ et $5{,}5$ du segment. |
| Exercice 4 | Les lettres obtenues dans l’ordre sont **d, a, b, b, b, b, d**. L’expression de $a_n$ vérifie le terme initial et la récurrence. Pour le dernier item, l’expression d se dérive en la fonction demandée. |

## Limites de l’extraction

- **Exercice 1, Q1 b.** La barre de complément est mal restituée dans `sujet.txt`. Le PDF, page 2, confirme qu’elle porte sur $D$ seul. L’événement est l’intersection de $\overline D$ et de $R$.
- **Exercice 3, Q1 à Q5.** Le dessin de la maison est absent de l’extraction et les flèches des vecteurs y sont dégradées. La page 4 du PDF confirme les arêtes verticales $[AE]$, $[BF]$ et $[CG]$. L’arête $[DH]$ donne la direction du troisième axe. Les coordonnées se déduisent des déplacements depuis $D$ selon les axes du repère. La hauteur de la pyramide et la position du point de rencontre proviennent des cotes données et des équations.
- **Exercice 4, Q2 à Q7.** L’ordre des fractions et des exposants a été vérifié dans le PDF, pages 5 et 6. Le $+2$ dans la définition de $w_n$ est extérieur à l’exponentielle. Dans la dernière question, le $+1$ appartient à l’exposant.

## Précision sur le dernier item du QCM

L’énoncé introduit une primitive $F$ sans fixer sa constante. La réponse d est l’unique expression proposée qui définit une primitive de $f$. Les deux corrigés rappellent que les primitives sur $\mathbb R$ forment la famille $F_0+C$. La fonction $F_0$ est celle de la réponse d et $C$ désigne une constante réelle.
