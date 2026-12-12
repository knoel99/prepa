# X PC — Deuxième composition de mathématiques 1999 · Revue du corrigé

## Sources et périmètre

Rédaction originale à partir de l’énoncé intégral dans `data/sources/annales/x_pc_deuxieme-composition-de-mathematiques_1999/sujet.txt`. La relecture mathématique couvre les dix questions et leurs sous-questions dans les deux versions. Le PDF du même dossier a servi à vérifier la typographie de Q5b.

L’extraction textuelle altère la position de certains symboles mathématiques et contient des caractères de contrôle. En Q5b, le PDF confirme que l’exposant de l’exponentielle est $(x/4)^2$. L’énoncé ne comporte ni figure ni annexe. Les données nécessaires aux démonstrations sont lisibles.

## Vérifications mathématiques

| Questions | Point contrôlé | Résultat de la vérification |
| --- | --- | --- |
| Q1–Q2 | Noyau et interpolation | La base du noyau comporte $n$ éléments et reste valable pour $n=0$, avec la convention de la famille vide. L’interpolation aux nœuds distincts justifie l’existence des poids. Tester la formule sur chaque polynôme d’interpolation prouve leur unicité. |
| Q3–Q4 | Parité, degré d’exactitude et erreur | L’exactitude au degré $n+1$ utilise l’annulation du monôme impair supplémentaire lorsque $n$ est pair. La majoration de Taylor-Lagrange conserve les valeurs absolues des poids. La borne de Q4b utilise bien la dérivée d’ordre $n+2$. |
| Q5 | Poids et majoration chiffrée | Les poids ont été vérifiés sur les monômes jusqu’au degré $5$. La dérivée sixième a été recalculée par récurrence. La borne directe vaut $M_6/315$. Conserver les distances des nœuds à l’origine dans le reste de Taylor donne la borne plus fine, inférieure à $3{,}74\times 10^{-5}$. |
| Q6–Q8 | Maximum en dimension finie et cas d’égalité | La positivité du maximum de Q6 justifie la normalisation sur la sphère unité. Les constantes de Q7 sont réalisables. Les deux polynômes de Q8 ont la norme unité requise et saturent leurs majorations respectives. |
| Q9–Q10 | Normes en degré quelconque | Q9b est interprétée pour $N_\infty$, conformément à Q9a. Pour $N_2$, Q10a établit la continuité et calcule le supremum sous forme d’une série convergente. Les polynômes tronqués l’approchent. Pour tout polynôme fixé, la queue strictement positive de la série donne une inégalité stricte. |

## Vérifications de forme

Les deux corrigés comportent les dix repères Q1 à Q10, dans les trois parties de l’énoncé. Les sous-questions sont distinguées dans chaque solution. Les en-têtes, la présentation et le bilan ont été contrôlés. Le guidé comporte une à trois indications par question et représente environ 2,19 fois la longueur du brut en caractères. Les délimiteurs des blocs mathématiques sont appariés et chaque bloc contient une seule relation principale.
