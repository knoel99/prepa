# Revue — ENS MP-MPI — Informatique fondamentale 2023

## Périmètre

La revue porte sur les deux corrigés originaux de l’épreuve « Concision et ambiguïté ». Le fichier texte local a été lu en entier, de la couverture à Q4.11. Les vérifications recouvrent les 34 questions, avec 8 questions dans la partie 1, 9 dans la partie 2, 6 dans la partie 3 et 11 dans la partie 4. [Énoncé texte](/home/user/prepa/data/sources/annales/ens_mp-mpi_informatique-fondamentale_2023/sujet.txt)

## Limites de l’extraction texte

- **Figure 1, Q1.1 à Q1.3 et Q2.1.** Le texte extrait conserve les noms d’états et les étiquettes, mais perd les flèches et les marques d’états initiaux et finaux. Les transitions ont été lues dans la figure originale, page 3 du PDF local, numérotée 2 dans l’épreuve. Elles sont transcrites en tables. Les langages et les cinq états accessibles du produit se déduisent de ces transitions. [Sujet PDF](/home/user/prepa/data/sources/annales/ens_mp-mpi_informatique-fondamentale_2023/sujet.pdf)
- **Parties 3 et 4.** L’extraction aplatit certaines puissances de deux et décale des entrées de la matrice exemple. Les puissances se retrouvent par dénombrement des mots de longueur fixée ou des sous-ensembles d’un alphabet. Les coefficients de la matrice exemple se recalculent à partir de la suite $\varepsilon,a,b,ab$ et du critère de lettre commune.
- **Q3.5 et Q3.6.** La mention $n\in\mathbb N$ se lit dans le domaine $n\ge 1$ du langage $L_n$, fixé en tête de partie.

## Vérifications de fond

- **Q1.1 à Q2.3.** Les degrés des trois automates et la table du produit ont été recalculés à partir des arcs lus sur le PDF. Une vérification sur tous les mots jusqu’à la longueur sept confirme les langages et les degrés annoncés. Le bit de divergence mémorise un désaccord passé, y compris lorsque les deux calculs se rejoignent.
- **Q2.4 à Q2.9.** Le comptage inclut les couples ordonnés et les transitions diagonales. La borne de temps inclut l’allocation du produit, puis le parcours. Le parcours traite le mot vide et la construction au seuil $k$ impose la divergence de toutes les paires de calculs.
- **Q3.1 à Q4.3.** Les constructions de $L_n$ et $K_n$ ont été confrontées à leurs définitions sur de petits alphabets et des mots courts. Dans la preuve de Q3.5, le prolongement a été vérifié en comptant le rang depuis la gauche après concaténation.
- **Q4.4 à Q4.11.** La somme de Q4.7 exprime chaque colonne au moyen des $v_q$. L’égalité des espaces engendrés est achevée en Q4.8 en identifiant l’hyperplan de première coordonnée nulle. Le rang de $M_n$ et l’inversibilité de la matrice de disjonction ont aussi été contrôlés sur les cas $0\le n\le 5$. Le rejet du mot vide assure que l’état initial et l’état final ajoutés au décompte sont distincts.

## Vérifications éditoriales

Les deux versions contiennent les 34 solutions dans l’ordre du sujet, avec les titres, la mention non officielle, la signature, la présentation et le bilan demandés. Le guidé place une à trois indications avant chaque solution et ajoute des rappels de cours. Sa longueur est d’environ 1,77 fois celle du brut, en mots comme en octets.

Les blocs mathématiques sont appariés et contiennent chacun une relation principale. Les matrices par blocs utilisent l’environnement *pmatrix*. Le contrôle local couvre les commandes LaTeX exclues et les caractères de contrôle. La livraison se compose des deux corrigés et de cette revue.
