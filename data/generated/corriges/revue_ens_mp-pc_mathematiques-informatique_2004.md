# ENS MP-PC — Mathématiques-informatique 2004 · Revue

## Source et périmètre

Le fichier sujet.txt a été lu dans son intégralité. Il contient onze sauts de page et aucun énoncé exploitable. Le sujet a été récupéré en lisant les onze pages du scan sujet.pdf présent dans le même dossier, de la couverture à la dernière question. La revue porte sur les deux corrigés originaux rédigés pour ce lot, à partir de cet énoncé. Le dossier du sujet ne contient ni rapport de jury ni corrigé officiel.

Les deux versions couvrent les 23 questions dans l'ordre et conservent les cinq intitulés de partie. La Q3.2 utilise le pseudo-code demandé par l'épreuve, dans le style de GS1 et GS.

## Conventions et anomalies de l'énoncé

| Repère | Observation et traitement |
|---|---|
| Couverture et préliminaires | La couverture indique que la calculatrice est interdite. La fin des préliminaires l'annonce autorisée et inutile. Les calculs du corrigé se font à la main. |
| Q2.1–Q2.2 | En degré $1$, deux retraits successifs donnent l'ensemble vide en Q2.1. En Q2.2, il n'existe pas de vecteur de base associé à cet ensemble. La composition est nulle par la définition de $d_0$. |
| Q3.3 | La condition d'ajout doit porter sur les sous-ensembles stricts **non vides** de $\gamma$. L'ensemble vide est exclu des simplexes par définition. Quand l'ajout crée un cycle, le nombre de Betti qui augmente est celui du degré $p$. Le degré $p-1$ donné entre parenthèses est celui du bord de $\gamma$ pour $p\ge1$. |
| Q4.3 | La phrase qui introduit $c_p(K')$ omet le degré. On compte les simplexes critiques de dimension $p$, comme le demandent les sommes alternées. |
| Q4.4 | La substitution imprimée $K'=K'$ se lit $K'=K$. On additionne deux inégalités fortes successives, avec la somme vide au degré $-1$. |
| Q5.4 | La définition explicite de l'évasivité écarte la paire qui contient $\varnothing$. Elle correspond à la reconnaissance sous la promesse d'une entrée non vide. Si l'on exige le rejet de l'entrée vide en ne connaissant l'entrée que par requêtes, cette paire peut aussi forcer une dernière question. Par exemple, pour un seul sommet et son singleton comme unique simplexe, une question est nécessaire pour distinguer les deux entrées, alors qu'aucune partie n'est évasive au sens de Q5.4. La borne du sujet porte sur ses parties évasives et force, lorsque la somme des nombres de Betti atteint deux, une paire d'entrées non vides sous les deux conventions. |

## Figures et contrôles mathématiques

- Les figures sont absentes de l'extraction texte. La figure 1, la figure 2 et les diagrammes (3) et (4) ont été lus dans le PDF local. La figure 1 et les tableaux de la partie 3 permettent d'identifier les simplexes nécessaires aux Q2.4, Q3.5 et Q5.4. Les exemples graphiques de contraction et d'appariement sont lisibles. Les preuves des parties 3 et 4 s'appuient sur les incidences et les définitions de l'énoncé.
- **Q2.4 et Q3.5.** Les rangs des bords en degrés 1 et 2 sont respectivement 2 et 0 pour le contour de gauche, 6 et 2 pour le complexe de droite. Pour ce dernier, le calcul direct des rangs recoupe la suite de six contractions. Chaque complexe a une caractéristique d'Euler nulle et un nombre de Betti égal à 1 dans chacun des degrés 0 et 1.
- **Q3.2–Q3.4.** Les deux blocs du tableau sont construits dans les bases de l'énoncé, avec les signes alternés. Le coût inclut l'initialisation et les cas de dimensions nulles. L'ajout d'un simplexe est vérifié par les variations de rang et la contraction par la coordonnée non nulle de la face retirée dans le bord de son partenaire.
- **Q4.3 et Q5.2–Q5.4.** L'écart des inégalités fortes ne peut augmenter que d'une unité lors d'une réinsertion critique, à la coupure entre les deux degrés modifiés. L'ordre sur les suites place un prolongement strict avant son préfixe. La comparaison requise en Q5.3 utilise les listes après basculement de la dernière réponse. En Q5.4, le décompte se fait par paires disjointes après retrait de l'unique exception éventuelle.
