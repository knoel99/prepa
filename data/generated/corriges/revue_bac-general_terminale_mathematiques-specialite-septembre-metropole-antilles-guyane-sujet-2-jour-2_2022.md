# Revue du corrigé — Bac général Terminale, spécialité mathématiques, septembre 2022

## Périmètre

Relecture interne des deux corrigés du sujet 2, jour 2, Métropole et Antilles-Guyane, référencé `22 – MATJ2ME3`. Le fichier `sujet.txt` a été lu sur ses six pages. Les corrigés traitent les quatre exercices et rappellent la consigne d’en choisir trois à l’examen. Les 39 questions et sous-questions sont dans l’ordre du sujet, avec leurs repères d’origine sous les titres Q1 à Q39.

## Limites de l’extraction texte

- **Exercice 1, question 1 (Q1).** La disposition de l’arbre est dégradée dans le texte. Les branches et leurs poids se déduisent des événements et des probabilités conditionnelles donnés. L’arbre a été reconstruit en texte à partir de ces données.
- **Exercice 2, question 3 (Q13).** L’extraction place des fragments de code près des choix de réponse. Le cadre visible à la page 3 du PDF local fixe le programme à commenter, avec `return (u, v)` après la boucle. Le code donné dans le guidé suit ce cadre.
- **Exercice 2, questions 4 et 5 (Q14 et Q15).** L’extraction conserve les axes et les étiquettes sous une forme fragmentaire, et le tracé de $\mathcal C'$ est illisible dans le texte. À la page 4 du PDF local, on lit que $f'$ croît sur $[-4\,;0]$, ce qui établit la réponse b à la question 4. Pour la question 5, la pente de la tangente se calcule exactement à partir des coordonnées de $B$ et $C$ et de la tangence donnée dans le texte. Elle vaut $-5$.

## Vérifications mathématiques

- **Probabilités.** Les quatre poids de la loi de $X$ totalisent 1 et donnent une espérance de 39,70 euros. La probabilité conditionnelle vaut exactement $21/29$ avant l’arrondi à $0{,}72$. Le recalcul de la queue binomiale inclut le rang 15 et donne $0{,}858$ au millième. La probabilité de vingt succès vaut $0{,}095$ au millième.
- **QCM.** Les réponses vérifiées sont **b, c, d, b, d, b**. Les premiers termes des deux suites couplées ont été recalculés et les dix tours du programme contrôlés. Dans la proposition b de la question 2, la puissance précède le signe moins dans $-2^2$.
- **Logarithme et suites.** La limite en zéro est prise par valeurs positives. L’encadrement par récurrence établit la croissance et la majoration de la suite avant le passage à la limite. Le signe de la dérivée de $f_k$ donne un maximum global pour tout paramètre réel.
- **Géométrie.** Les produits scalaires, les coordonnées des deux intersections et les longueurs ont été recalculés. Le plan de base est $\mathcal P$ et le membre gauche de son équation vaut constamment $-7$ sur $d$, ce qui confirme la hauteur commune des tétraèdres. Le guidé explicite aussi leur volume commun, $7/6$.

## Contrôle de forme

Les deux corrigés comportent une présentation, 39 solutions et un bilan. Le guidé donne au moins une indication avant chaque solution et sa longueur est d’environ 2,3 fois celle du brut. Les délimiteurs, les relations dans les blocs et la syntaxe des formules ont été contrôlés localement, avec un rendu KaTeX des expressions.
