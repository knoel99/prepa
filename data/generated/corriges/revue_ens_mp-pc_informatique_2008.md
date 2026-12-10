# ENS MP-PC — Informatique 2008 · Revue du corrigé

## Source et couverture

Le fichier local `sujet.txt` contient uniquement huit caractères de saut de page. L'énoncé a été lu intégralement dans le PDF local `sujet.pdf`, qui comporte sept pages imprimées et une dernière page blanche. Les sept pages imprimées sont lisibles, y compris l'encadré qui définit `BaseMinimale1`. Le dossier de l'épreuve contient ces deux fichiers. La revue s'appuie sur l'énoncé.

Les corrigés traitent les huit questions de Q1.1 à Q2.5, avec leurs 33 réponses élémentaires dans l'ordre du sujet. Pour Q2.4.1, les deux dessins en texte sont reconstruits à partir des arêtes données. Le premier contient les deux triangles de $G$. Le second présente les douze arêtes de $G_i$ sous forme de quatre chaînes à extrémités communes. Les poids sont tous nuls, comme l'indique l'énoncé.

## Contrôles de fond

| Questions | Points vérifiés |
| --- | --- |
| Q1.1–Q1.2 | Suppression d'une arête de cycle sans rupture de connexité, compte de $n-1$ arêtes, symétrie des listes et marquage à la découverte. |
| Q1.3 | Unicité de la chaîne dans l'arbre, décompte des cycles de l'étoile et de la chaîne dans le graphe complet, reconstruction au coût de la sortie. `Phi` parcourt chaque arête hors de l'arbre dans un sens fixé par les numéros de ses extrémités. La borne avec terme constant couvre le graphe à un seul sommet. |
| Q2.1–Q2.2 | Coordonnées sur les arêtes hors de l'arbre, caractérisation par les degrés pairs et échange dans une base minimale. Le cycle élémentaire choisi pour la comparaison de poids a un produit scalaire impair et son poids est au plus celui du vecteur remplacé. |
| Q2.3 | Recherche d'une coordonnée libre dans le système homogène, conservation de l'indépendance par la mise à jour et distinction entre coût des supports et coût des cycles. |
| Q2.4 | Projection par parité des traversées et relèvement d'une composante élémentaire impaire pour l'inégalité réciproque. Les cycles de la partie 2 sont représentés par leurs arêtes. La disjonction d'une décomposition porte donc sur les arêtes. Le calcul reste valable avec des poids nuls. |
| Q2.5 | Orientation de la matrice triangulaire, conservation de la dernière coordonnée non nulle après mise à jour et réemploi des supports choisis dans le fils gauche. La somme des coûts couvre le cas limite $\omega=2$. |

## Contrôles de forme

Les en-têtes, les deux titres de partie, les sections de présentation et de bilan ainsi que les numéros ont été vérifiés. Le guidé propose de deux à trois indications avant chaque solution et contient des rappels de cours. Sa longueur atteint environ 1,7 fois celle du brut. Les blocs mathématiques sont délimités par paires et chacun porte une seule relation principale. Les fichiers sont en UTF-8.
