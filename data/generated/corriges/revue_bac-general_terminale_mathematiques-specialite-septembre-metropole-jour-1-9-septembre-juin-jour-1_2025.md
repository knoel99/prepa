# Bac général Terminale — Mathématiques (spécialité) (septembre) — Métropole jour 1 9 septembre juin, jour 1 2025 · Revue

## Périmètre

La revue porte sur les deux corrigés rédigés à partir des neuf pages de `sujet.txt`. Le PDF du même dossier a servi à vérifier les figures et les symboles dégradés à l’extraction. La première page date l’épreuve du mardi 9 septembre 2025 et porte le code 25-MATJ1ME3. L’en-tête des livrables reprend l’intitulé de catalogue demandé, y compris la mention « juin ».

| Exercice | Questions et sous-questions traitées dans chaque version |
| --- | --- |
| 1 | 5 en partie A et 7 en partie B |
| 2 | 2 en partie A et 9 en partie B |
| 3 | 6 en partie A, 5 en partie B et 1 en partie C |
| 4 | 4 affirmations justifiées |
| Total | 39 solutions |

La partie C de l’exercice 3 contient une seule question sans numéro dans le sujet. Elle porte le repère Q1 dans les deux corrigés.

## Limites de l’extraction texte

| Passage | Limite constatée et traitement |
| --- | --- |
| Exercice 1, p. 2–3 | Des primes et des exposants sont déformés. L’équation et la fonction s’accordent avec le facteur $\mathrm e^{-0{,}4t}$, et le PDF confirme l’exposant $-2{,}4$ au bout de six heures. |
| Exercice 2, p. 4 | Le schéma du cube manque et les flèches des vecteurs sont dégradées. Le PDF confirme la relation $\overrightarrow{BM}=\overrightarrow{AB}$. Les réponses sont déduites des propriétés du cube puis des coordonnées données par le repère. |
| Exercice 3, p. 6 | L’extraction omet la flèche du tableau de variations, la portée de la racine et le bloc Python de Q4. Le PDF confirme $\sqrt{3x-2}$ et la condition `while u >= a`. La croissance est démontrée par composition et la condition de sortie est justifiée à partir de la limite. |
| Exercice 3, p. 7 | Le numérateur et le dénominateur de la récurrence sont illisibles dans le texte. La lecture du PDF confirme $v_{n+1}=3-\frac{2}{v_n}$. |
| Exercice 4, p. 8 | Le dernier exposant de l’affirmation 3 est corrompu. Le PDF confirme l’expression $924\times0{,}2176^6$. |

Les éléments utiles à la résolution ont ainsi été confirmés localement. Le schéma du cube et le tableau de variations servent de repères qualitatifs.

## Vérification mathématique

- **Exercice 1.** Les variations démontrent l’unicité du franchissement du seuil. L’encadrement du temps entre $336{,}9$ et $336{,}96$ minutes donne l’arrondi à 5 h 37 min. Le modèle place l’hypoglycémie strictement après $\alpha$. L’intégration par parties et l’intégration de l’équation différentielle donnent la même moyenne, soit environ $1{,}10\ \mathrm{g}\cdot\mathrm{L}^{-1}$.
- **Exercice 2.** Les deux produits scalaires avec $\overrightarrow{FJ}$ et l’appartenance de $J$ au plan ont été vérifiés. Les hauteurs $FJ$ et $BM$ conduisent respectivement aux volumes $\frac23$ et $\frac13$, en unités de volume du repère.
- **Exercice 3.** Les franchissements stricts de $2{,}01$ ont été vérifiés aux rangs $6$ et $7$ pour $(v_n)$, puis $16$ et $17$ pour $(u_n)$. Le plus petit rang commun est $17$. En partie A, la condition $a>2$ correspond au calcul exact attendu. Avec les flottants du Python local, l’itération peut se stabiliser à `2.0000000000000004` et garder la boucle active pour ce seuil particulier. Les appels avec `2.000001` et `2.01` terminent.
- **Exercice 4.** Les 4 536 codes ont été retrouvés par dénombrement direct. Le calcul donne une probabilité conditionnelle de $\frac35$, une probabilité binomiale de $924\times0{,}2176^6$ et une espérance de 83 minutes. Les quatre verdicts sont confirmés dans l’ordre du sujet.

## Contrôles de forme

Les deux fichiers comportent les 39 titres de question, chacun suivi d’une solution. Le guidé contient 45 indications réparties avant les solutions, avec au moins une par question. Il mesure 31 629 caractères pour 15 411 dans le brut, soit 2,05 fois sa longueur. Le contrôle des délimiteurs, de l’encodage et des relations par ligne a été effectué sur les fichiers Markdown. Les 291 formules du brut et les 466 du guidé ont été rendues par KaTeX.
