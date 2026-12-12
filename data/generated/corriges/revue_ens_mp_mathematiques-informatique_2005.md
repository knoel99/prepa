# ENS MP — Mathématiques-informatique 2005 · Revue

## Source et périmètre

Le fichier demandé, `data/sources/annales/ens_mp_mathematiques-informatique_2005/sujet.txt`, a été lu intégralement. Ses huit lignes forment une notice JSON. Elles indiquent la provenance et le lien du sujet, sans reproduire les questions.

Le champ `lien_source` correspond exactement à l’entrée « ENS, MP-PC, Mathématiques-informatique, 2005 » de `src/bellecopie/corpus/banques_donnees/ens_informatique_2005.py`. La garde du fichier local `data/sources/annales/ens_mp-pc_mathematiques-informatique_2005/sujet.pdf` confirme le code ULC 523, la session 2005 et la durée de quatre heures. En MP, groupe I, ce cahier est commun aux ENS de Paris, Lyon et Cachan. La garde mentionne également PC, groupe I, pour Paris et Lyon.

Les sept pages numérisées ont été lues intégralement, y compris les définitions, les cinq figures, la remarque après Q2.7 et les cinq lignes de l’algorithme de Q3.6. Le fichier texte de la fiche commune ne contient que des sauts de page. Aucun accès réseau ni rapport de jury n’a été utilisé. La signature des deux corrigés reprend le libellé fourni dans la demande.

La revue porte sur les deux rédactions MP confrontées au cahier. Les **26 questions** sont traitées dans les deux versions, sans question réservée ni valeur graphique supposée.

| Partie | Questions du cahier | Nombre |
| --- | --- | ---: |
| Préliminaires | Q1.1 à Q1.3 | 3 |
| Matrices doublement stochastiques | Q2.1 à Q2.11 | 11 |
| Applications aux graphes | Q3.1 à Q3.6 | 6 |
| Schur-croissance et polygones | Q4.1 à Q4.6 | 6 |

## Relecture mathématique

| Questions | Risque vérifié | Traitement retenu |
| --- | --- | --- |
| Q1.1 à Q1.3 | Confusion entre vecteur et tri | Les sommes dans l’ordre courant, celles des plus grandes valeurs et celles des plus petites ont des notations distinctes. La comparaison par les petites valeurs garde l’égalité des totaux. |
| Q2.1 à Q2.4 | Inversion des permutations ou hypothèse de positivité sur les vecteurs | Les vecteurs sont des lignes. Le tri de l’entrée s’annule à gauche de la matrice. La comparaison des sommes utilise un seuil commun, valable aussi pour les valeurs négatives. |
| Q2.5 à Q2.7 | Lacune majeure possible dans l’itération | Un transfert peut détruire la décroissance. La preuve conserve les inégalités dans l’ordre courant, sans déplacer les coordonnées déjà fixées. Le programme construit une seule matrice, conformément à la remarque de la page 3. |
| Q2.8 à Q2.10 | Justification de la sélection et de l’arrêt | Le critère du rectangle nul est démontré par récurrence. La soustraction conserve les zéros et en crée au moins un. La dernière permutation compte dans la borne. |
| Q3.1 à Q3.3 | Conflits de couleurs et terminaison | L’échange se fait sur une composante entière. L’erreur absolue totale décroît de deux unités, même si aucune nouvelle coordonnée n’atteint sa cible dès le premier échange. |
| Q3.4 à Q3.6 | Lacune majeure possible après le tri croissant | La preuve distingue les sommes avant et après tri. Au premier minimum négatif, un saut supérieur à une unité interdirait toute inversion à la coupure. La permutation simultanée des lignes et des colonnes conserve les rencontres déjà enregistrées. |
| Q4.1 et Q4.2 | Confusion entre croissance usuelle et Schur-croissance | La première comparaison porte sur les coordonnées après convexité. La seconde porte sur deux vecteurs de même total. |
| Q4.3 et Q4.4 | Centre extérieur ou sur le bord | L’aire orientée permet de traiter tout écart angulaire. Un écart supérieur à un demi-tour est réduit avant d’appliquer la concavité stricte sur l’intervalle approprié. |
| Q4.5 et Q4.6 | Domaine de définition et facteur radial | La formule des longueurs fournit un prolongement à tous les vecteurs réels. La longueur contient déjà le rayon. Le cas d’égalité est contrôlé au rayon des sommets du polygone régulier, puis sur un intervalle par continuité. |

## Figures et contrôles locaux

Les cinq figures sont lisibles dans le PDF. La figure 1 a été restituée en Q2.11 par un croquis et un tableau de coordonnées exactes. Les six permutations, leurs projections, l’ordre cyclique et les faces du cube portant les côtés ont été contrôlés. Le croquis indique les incidences, le tableau fixe l’échelle.

Les figures 2 et 3 fournissent au guide un chemin alterné et un exemple de scores. Les figures 4 et 5 fixent le sens de parcours des points de contact et la signification des arcs conservés. Les calculs utilisent les angles et les demi-plans des tangentes sans mesurer le dessin.

- **Q2.7.** Le code Python identique des deux versions a été testé en fractions exactes sur les 2 024 couples distincts de vecteurs décroissants comparables dans le sens demandé, de dimensions 2 à 5, à entrées entières de −2 à 3. Les 3 393 transferts vérifient la double stochasticité, les inégalités des sommes dans l’ordre courant et l’inclusion stricte de l’ensemble des positions exactes. Chaque suite atteint sa cible en au plus $n-1$ étapes.
- **Q3.6.** Une transcription du pseudo-code a parcouru les 754 profils croissants admissibles de 2 à 9 sommets. Les demandes résiduelles, les changements d’indices, les sommes des lignes, la diagonale nulle et l’orientation unique de chaque paire ont été vérifiés.
- **Q4.6.** Pour 3, 4, 5, 6 et 10 côtés, une intégration de la longueur des arcs par la méthode du point milieu sur 20 000 intervalles radiaux retrouve les deux valeurs calculées par secteurs avec une erreur absolue inférieure à $10^{-5}$. Ce contrôle numérique complète les démonstrations.

## Contrôles éditoriaux

Les deux versions comportent les 26 repères du cahier dans le même ordre et 26 rubriques de solution. Le guide comporte 47 indications, avec au moins une indication avant chaque solution, des rappels de cours et des exemples. Il dépasse le double de la longueur du brut en caractères.

Les contrôles locaux sur les en-têtes, les sections, l’aération des formules, les délimiteurs et l’UTF-8 sont satisfaits. Toutes les expressions mathématiques ont été rendues en mode strict avec KaTeX. Aucun défaut bloquant ne subsiste à l’issue de cette relecture.
