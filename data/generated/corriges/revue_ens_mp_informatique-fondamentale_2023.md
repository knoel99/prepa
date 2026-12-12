# ENS MP — Informatique fondamentale 2023 · Revue

## Source et périmètre

Le fichier demandé, `data/sources/annales/ens_mp_informatique-fondamentale_2023/sujet.txt`, a été lu en entier. Il contient une notice de huit lignes qui identifie une épreuve commune aux filières MP et MPI. Le registre `src/bellecopie/corpus/banques_donnees/ens_informatique_2023.py` associe le même nom de PDF et la même adresse source à cette épreuve commune.

La rédaction repose sur l’intégralité de `data/sources/annales/ens_mp-mpi_informatique-fondamentale_2023/sujet.txt`, de la couverture à la Q4.11, et sur le PDF local du même dossier. La couverture confirme la session 2023, les deux filières et la durée de quatre heures. Le titre des deux corrigés reprend la filière MP demandée.

Les quatre parties de **Concision et ambiguïté** comptent successivement 8, 9, 6 et 11 questions. Les deux versions traitent les **34 questions**, avec leurs sous-questions et les numéros d’origine. La revue porte sur cette rédaction originale. Aucune appréciation n’est attribuée au jury.

## Limites de la transcription

| Passage | Difficulté et incidence | Vérification effectuée |
|---|---|---|
| Figure 1, Q1.1 à Q1.3 et Q2.1 | Les étiquettes sont visibles dans le texte, mais les flèches et les doubles cercles sont perdus. Une inversion des boucles changerait les réponses. | Lecture directe de la page 3 du PDF, numérotée 2 dans le sujet. Dans chaque dessin, $1$ est seul initial et $2$ seul final. Le seul changement d’état est $1\xrightarrow{b}2$. |
| Q3.3 à Q3.6 et partie 4 | L’extraction aplatit les exposants et peut faire lire une borne linéaire. | Les pages imprimées 6 à 9 confirment les puissances de deux, les dimensions de la matrice et le rang demandé. |
| Q3.5 et Q3.6 | La quantification sur les entiers naturels dépasse la définition de $L_n$ si zéro est inclus. | Les preuves portent sur $n\ge 1$, domaine fixé au début de la partie. Aucun langage $L_0$ n’est inventé. |

Les boucles de la figure 1 ont été relevées comme suit.

| Automate | Lettres de la boucle en $1$ | Lettres de la boucle en $2$ |
|---|---|---|
| $\mathcal A_1$ | $a,b$ | $a,b$ |
| $\mathcal A_2$ | $a,b$ | $a$ |
| $\mathcal A_3$ | $a$ | $a,b$ |

La figure est donc exploitable sans hypothèse graphique résiduelle.

## Relecture des solutions

| Questions | Nature et importance du point contrôlé | Traitement retenu |
|---|---|---|
| Q1.3, Q1.6 et Q1.8 | Distinction essentielle entre déterminisme et unicité du succès. Une formulation trop générale a été relevée dans un encadré du guide. | Le contre-exemple de Q1.6 précise désormais l’absence de transition en plus de l’absence d’état initial. La Q1.8 donne des automates à trois, deux et deux états. |
| Q2.1 à Q2.3 | Risque majeur de perdre une divergence passée ou initiale. | Les états $(2,2,0)$ et $(2,2,1)$ sont distincts. Le bit est défini dès le rang zéro. La Q2.2(iv) utilise un mot accepté, dont l’existence est garantie par l’hypothèse de la partie. En Q2.3, le produit peut avoir plusieurs calculs acceptants. |
| Q2.4 à Q2.6 | Justification de la complexité. | Les couples ordonnés d’arcs incluent les couples identiques. Deux ajouts au plus par couple, des listes d’adjacence et un parcours depuis tous les états initiaux donnent un temps quadratique en la taille de l’entrée. |
| Q2.7 à Q2.9 | Risque de décalage d’un rang et de confusion entre longueur et seuil. | Une lecture de $k$ lettres comporte $k+1$ états. Pour le seuil, on mémorise les différences pour chaque paire de calculs. Le cas $k=1$ est couvert. |
| Q3.1 à Q3.6 | Position de la lettre à distinguer. | Avec une numérotation à partir de un, on ajoute $i-1$ lettres pour tester la position $i$. Le remplissage initial par des $a$ assure le refus des mots trop courts. |
| Q4.1 à Q4.4 | Unicité du calcul acceptant et dépendance de l’état de coupure envers le suffixe. | Les deux automates de répétition sont explicités. Le raccord des chemins prouve l’existence, puis la non-ambiguïté identifie les états de coupure. |
| Q4.5 à Q4.8 | Point majeur de la preuve de rang. L’indication de Q4.7 donne a priori une seule inclusion entre espaces. | La somme par colonne compte chaque case positive exactement une fois. L’autre inclusion utilise l’hyperplan de première coordonnée nulle. La preuve de Q4.8 est indépendante de Q4.7, par inversibilité de la matrice de disjonction. |
| Q4.9 à Q4.11 | Risque de compter deux fois un état. | Les états de vecteur non nul sont exclus des états initiaux et finaux. L’acceptation de $\alpha_1\alpha_1$ impose l’existence de ces deux types d’états, et le refus du mot vide les sépare. |

## Contrôles locaux

- Les dix cases de la table de transitions du produit ont été comparées aux couples de transitions de la figure 1. Les tables communes aux deux versions concordent.
- Les trois automates de la figure, le produit et les constructions de la partie 3 ont été testés sur les 2 047 mots binaires de longueur au plus 10, mot vide compris. Pour le produit, un mot comportant $r$ lettres $b$ donne bien $r(r-1)$ calculs acceptants.
- Les deux constructions de $K_3$ ont été confrontées au critère de répétition sur les 3 280 mots de longueur au plus 7 sur trois lettres.
- Une élimination en arithmétique rationnelle, pour les valeurs de $n$ allant de 1 à 6, donne les rangs successifs $1,3,7,15,31,63$ pour les matrices d’intersection. Les matrices de disjonction sont de rang plein dans les six cas.

Ces contrôles finis complètent les démonstrations générales. Aucune question ne reste en suspens.

## Contrôle de forme

La numérotation a été comparée aux 34 intitulés du texte commun. Chaque version comporte 34 rubriques de solution. Les 47 indications du guide précèdent les solutions correspondantes. Le guide représente environ 2,45 fois la longueur du brut en caractères. Les formules ont été vérifiées avec KaTeX en local.
