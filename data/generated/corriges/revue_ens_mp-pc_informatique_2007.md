# Revue — ENS MP-PC — Informatique 2007

## Source et couverture

Le fichier local `data/sources/annales/ens_mp-pc_informatique_2007/sujet.txt` a été lu en entier. Il contient huit sauts de page et aucun texte exploitable. Les huit pages du scan local `sujet.pdf`, page de garde comprise, ont donc été lues intégralement à l'écran. La relecture porte sur une rédaction originale et sur les données du sujet. Aucun rapport de jury de l'épreuve ni copie antérieure n'était disponible dans le dossier source.

Les deux versions suivent les 35 items terminaux du sujet. La vérification autonome demandée à l'ouverture de Q2.8 a sa propre solution, soit 36 solutions dans chaque version. Les numéros 2.1, 2.6 et 2.11 introduisent leurs sous-questions. En particulier, la conclusion de positionnalité demandée en 2.6 figure à la fin de Q2.6.2, après la construction des stratégies sur les deux régions complémentaires.

## Figures

| Question | Lecture du scan et contrôle |
|---|---|
| Q1.2 | Les huit arcs pondérés ont été relus, notamment les deux diagonales $3\to1$ de poids $-1$ et $2\to4$ de poids $2$. Les quatre lignes de la matrice finale ont été vérifiées par énumération des chemins sans répétition. |
| Q2.1.1 et Q2.1.2 | La figure 2 comporte les deux paires d'arcs opposés entre 0 et 1, puis entre 1 et 2. Les deux conditions de gain ont été vérifiées en tenant compte du sommet initial et des choix autorisés à chaque visite. |
| Q2.14 | L'agrandissement du scan distingue les deux sommets de couleur 2 et les deux sommets de couleur 3. Les coups annoncés ont été contrôlés sur la figure et leurs garanties vérifiées depuis chaque sommet des régions proposées. |

Les figures sont absentes de l'extraction texte. Le scan permet de lire les flèches, les poids et les couleurs nécessaires aux trois applications. Les réponses s'appuient sur ces lectures directes.

## Écarts de l’énoncé traités dans les solutions

| Question | Constat | Traitement dans le corrigé |
|---|---|---|
| Q1.4 | La définition de $w$ permet un arc de poids infini. La propriété des sous-chemins d'un chemin optimal est alors fausse en général. | Preuve quand le poids total est fini, puis contre-exemple acyclique de poids optimal infini. |
| Q1.9 | Pour deux sommets distincts, la matrice $W$ peut donner un poids infini à une arête présente comme à une arête absente. La réponse demandée peut donc dépendre d'une information absente de l'entrée. | Reconstruction par parcours des arcs d'égalité quand la distance est finie. Quand elle est infinie, réponse sous l'hypothèse de poids d'arcs finis, et solution avec l'adjacence si les arcs infinis sont autorisés. |

## Contrôles

- **Chemins et complexités.** Les invariants des deux calculs de distances ont été relus, ainsi que la détection d'un cycle négatif en Q1.10. La reconstruction de Q1.9 reste terminante en présence de cycles de poids nul.
- **Jeux.** Les cas des boucles et de la cible vide sont couverts en Q2.9–2.10. Le jeu de soustractions a été contrôlé sur les 5 000 positions dont les deux coordonnées sont comprises entre 1 et 50. La propriété de rang et le retour positif de Q2.12–2.13 ont été vérifiés sur les 21 952 configurations d'arène, de propriétaires et de cible à trois sommets. Le raccordement de Q2.15 couvre aussi les parties qui ne visitent qu'un nombre fini de sommets du joueur concerné. En Q2.20, la recherche de circuits compte tous les coups compatibles de l'adversaire.
- **Forme.** Les en-têtes, la présence des 36 solutions et d'indications avant chacune des solutions du guidé, les formules en blocs appariés et l'absence de caractères de contrôle ont été vérifiés localement. Le guidé fait environ 1,89 fois la longueur du brut en caractères.

La relecture n'a relevé aucun défaut de fond résiduel dans les deux corrigés. Les deux difficultés d'énoncé sont documentées ci-dessus et traitées dans les réponses concernées.
