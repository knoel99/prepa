# Bac général Terminale — Mathématiques (spécialité) — Asie jour 1, jour 1 2026 · Revue

## Périmètre de la relecture

Les deux versions ont été relues à partir des six pages de `sujet.txt`, code d’épreuve 26-MATJ1JA1. Le PDF associé dans le dépôt a servi à vérifier les éléments dont la disposition se perd à l’extraction. Les quatre exercices sont couverts, avec respectivement 9, 5, 10 et 9 réponses en comptant les sous-questions séparément.

## Limites du texte et traitement dans le corrigé

| Passage | Limite de l’extraction | Traitement retenu |
| --- | --- | --- |
| Exercice 1, Q2 | L’arbre de probabilités est absent du texte. | Les six branches sont données en tableau. Les quatre pointillés se complètent par $1-p_n$, $\frac15$, $\frac13$ et $\frac23$ en utilisant les données et les événements complémentaires. Le PDF confirme le placement des branches. |
| Exercice 2, Q1 | La barre du radical n’est pas visible dans la formule extraite. | Le PDF confirme que le radicand est $x^2-1$. La limite est calculée en factorisant $x^2$ sous la racine pour $x>1$. |
| Exercice 4, Q1b | Les flèches du tableau de variations ne figurent pas dans le texte. | Les flèches sont retrouvées à partir du signe de $g'$ et les trois valeurs sont recalculées. Le PDF confirme la décroissance de $0$ à $\pi$ et la croissance de $\pi$ à $2\pi$. |
| Exercice 4, Q3 | L’extraction juxtapose les numérateurs et les dénominateurs. | Le PDF confirme que les deux quotients sont $r/s$ et $\sin(r)/\sin(s)$. La preuve utilise la décroissance de $f$ et vérifie que le facteur de multiplication est positif. |

## Vérifications mathématiques

- **Exercice 1.** La récurrence donne $p_2=\frac{17}{30}$. L’écart à $\frac58$ est géométrique et son expression est compatible avec l’indice initial $1$. La fonction Python des deux versions renvoie $4$. Le calcul exact confirme que $p_3=\frac{269}{450}$ est sous le seuil et que $p_4=\frac{4133}{6750}$ le dépasse. La résolution porte sur les rangs où la suite est définie, à partir de $1$.
- **Exercice 2.** Les trois premiers verdicts sont vrais. L’évaluation de la primitive en $0$ fournit le terme à soustraire dans Q4. Le principe multiplicatif donne $3^{16}$ en Q5.
- **Exercice 3.** Les deux produits scalaires employés en Q1b sont nuls. Le produit de $\overrightarrow{AF}$ et $\overrightarrow{AG}$ vaut $18$. Les coordonnées de $P$ satisfont la représentation de $(AG)$ et l’équation de $(BCE)$. L’intersection finale est $(CE)$, car les plans distincts contiennent $C$ et le milieu de $[EC]$.
- **Exercice 4.** Les variations justifient l’existence et l’unicité de $\alpha$ sur $[\pi;2\pi]$. Le zéro de $g$ en $0$ figure dans son tableau de signes. Le domaine de $f$ commence à droite de $0$ et sa limite y vaut $1$.

## Vérifications de forme

Les deux corrigés reprennent la numérotation de chaque exercice et contiennent chacun 33 sections `#### Solution`. Le guide compte 37 indications placées avant les solutions, contient des rappels de cours et dépasse deux fois la taille du brut. Les blocs mathématiques et le code Python ont été vérifiés dans les deux versions.
