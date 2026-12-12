# ENS de Lyon Second concours — Informatique 2009 · Revue

## Source et figures

Le fichier `sujet.txt` a été lu en entier. Il contient sept sauts de page et aucun énoncé ni figure exploitable. Les deux corrigés s’appuient sur la lecture intégrale du fichier `sujet.pdf` présent dans le même dossier, soit la couverture et les six pages numérotées. Le dossier local fournit le sujet seul.

| Figure du sujet | Donnée lue et vérification |
| --- | --- |
| Figure 1, page 2 | Les arêtes entre les sept voisins de $x$ et les sommets à distance deux ont été relevées sur le scan. L’énumération des 128 sous-ensembles confirme que le minimum est de cinq relais et que deux choix l’atteignent. |
| Figure 2, page 3 | La grille autour du disque sert d’indication à Q3.2. La démonstration utilise un pavage du rectangle en cellules d’aires égales afin de traiter aussi les positions en bord de terrain. |
| Figure 3, page 4 | Les relations parent-fils et les neuf étiquettes binaires ont été lues sur le scan. Les deux sorties de boucle ont été recalculées bit par bit. |
| Figure 4, page 5 | Les couleurs initiales et les relations parent-fils ont été lues sur le scan. Les trois sorties du second algorithme ont été recalculées à partir de ces couleurs. |

## Points relevés dans l’énoncé

- **Q2.5 — Minimalité par inclusion.** Le terme « optimal » désigne la condition de retrait impossible dans la définition du sujet. Le retrait glouton avec compteurs certifie cette condition. L’énumération de Q2.4 répond à la demande de cardinal minimum, appelée « optimum ».
- **Q2.8 — Ordre des réceptions.** Les preuves utilisent le modèle où une émission atteint tous ses voisins lors d’un même événement. Si des délais différents permettent des ordres de réception différents selon le récepteur, la règle de première réception peut échouer. Considérons les arêtes `sa, sb, ap, aq, bp, bq, au, bv, pt, qt`. Des choix valides de cardinal minimum sont $M(s)=\{a,b\}$, $M(a)=\{p\}$ et $M(b)=\{q\}$. Si les sommets $p,q$ reçoivent d’abord de $b,a$ respectivement, chacun ignore ensuite la copie qui l’aurait fait réémettre. Le sommet $t$ reste alors sans message.
- **Q3.1 — Symbole et domaine.** Le PDF imprime $N(x)\in N(Y)$, alors que $N(Y)$ est un ensemble de sommets. Les preuves utilisent $N(x)\subseteq N(Y)$. Comme la domination demande un voisin y compris pour les sommets de $D$, elle est impossible sur le graphe simple à un sommet. La preuve couvre les graphes connexes d’au moins deux sommets.
- **Q3.2 — Modèle probabiliste.** La mention d’un placement aléatoire est précisée par des positions indépendantes et uniformes, indépendantes des identifiants. La grille du corrigé reste fixe quand le nombre de sommets augmente. Deux témoins par cellule permettent de choisir un voisin distinct du sommet à couvrir. La taille moyenne est bornée uniformément et converge dans ce modèle.
- **Q4.2 à Q4.4 — Données et cas limites.** La figure 3 donne notamment $\mathtt{1101}$ pour un arbre de neuf sommets. Les étiquettes de la figure sont conservées et tiennent toutes sur les quatre bits disponibles. La racine effectue le calcul du tour sans attendre de message d’un parent. Pour un arbre réduit à la racine, la couleur 0 règle directement le cas où la formule imprimée appellerait $\log_2 0$.
- **Q4.5 et Q4.6 — Palette et grand-parent absent.** La trace de la figure 4 utilise deux couleurs à la fin, dans la palette autorisée de trois. Le pseudo-code de l’algorithme 2 ne définit pas la référence au grand-parent quand un fils de la racine doit être recolorié. Il faut alors éviter la nouvelle couleur de la racine en plus de l’ancienne couleur du fils. Par exemple, avec une racine de couleur 5 et un fils de couleur 1, le tour pour 5 donne 0 à la racine et doit donner 2 au fils.

## Vérifications

Les deux corrigés suivent les 18 questions du PDF. Des contrôles locaux ont recalculé les tableaux des figures 1, 3 et 4, vérifié les propriétés des relais, de la diffusion et de l’élection sur 771 graphes connexes étiquetés de deux à cinq sommets, et vérifié les mises à jour des couleurs sur 94 830 colorations valides de petits arbres enracinés.

Le contrôle de forme a porté sur les en-têtes, la numérotation, les indications avant chaque solution du guidé, la longueur des deux versions, les délimiteurs mathématiques et l’encodage. Les formules des deux corrigés ont été analysées localement par KaTeX.
