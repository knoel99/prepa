# X-ENS M prime — Deuxième composition de mathématiques 1990 · Revue

## Source et périmètre

Le fichier `data/sources/annales/x_m-prime_deuxieme-composition-de-mathematiques_1990/sujet.txt` contient uniquement la notice de l’épreuve. Celle-ci désigne le fac-similé UPS `m90xm2`. L’identifiant `123d3d2006fad55d0649` correspond dans `src/bellecopie/corpus/banques_donnees/x_mathematiques_1990.py` à la deuxième composition commune aux options M′ et P′.

La rédaction s’appuie sur le texte intégral et sur les trois pages du fac-similé conservés dans `data/sources/annales/x_m-prime-p-prime_deuxieme-composition-de-mathematiques_1990/`. Les pages 112 à 114 permettent de contrôler les formules déformées dans l’extraction.

La garde attribue les parties I, II et III à M′. La mention « M′ seule » au début de III le confirme. La question préliminaire, sans numéro dans le sujet, porte le repère Q0 dans les deux corrigés. Les numéros 1 à 12 et les lettres des sous-questions sont conservés. **Toutes les questions de M′ sont traitées.**

## Corrections de lecture

| Passage | Gravité | Lecture retenue après contrôle du fac-similé |
|---|---|---|
| Page 112, hypothèses et Q1 | Majeure | La dimension est au moins deux. Une sous-algèbre peut ne pas contenir l’identité. La stabilité demandée dans Q1 porte sur les produits $am$. |
| Page 113, Q2.d | Majeure | La dernière sous-question de Q2 exige aussi la réciproque pour tout endomorphisme de noyau $H$. |
| Page 113, Q4 | Mineure | Les symboles désignent les formes $\ell_i$ du dual et les hyperplans $H_i$ qui en sont les noyaux. |
| Pages 113 et 114, Q7 et Q8 | Majeure | Un même entier $s\ge 1$ vérifie $g^s=I$ jusqu’à la fin de II. Q8.b demande d’exprimer $g$ puis $g^s$ à l’aide de $I$ et de $pgq$. |
| Page 114, Q11 | Majeure | Le renvoi est à Q8. Le bloc demandé en a est $g_W$, obtenu par projection sur le supplémentaire. |
| Page 114, Q12 | Majeure | L’indice parcourt les entiers relatifs. Le cisaillement conserve la première coordonnée et remplace la seconde par $n\xi+\eta$. La norme est la somme des modules. |

Ces niveaux indiquent l’effet possible d’une erreur de transcription sur la solution. La relecture porte sur les deux rédactions produites pour l’option M′. Aucune figure n’est nécessaire et aucun passage mathématique ne reste illisible.

## Vérifications mathématiques

- **Q1 à Q3.** L’évaluation est bijective après restriction à l’espace minimal. La linéarité du rapport de l’homothétie est obtenue par la trace dans le brut et par une forme coordonnée dans le guide. Pour construire la somme directe, chaque nouveau noyau est intersecté avec le reste précédent.
- **Q4 et Q5.** Les deux inégalités sur le nombre de termes ont des origines distinctes. Les formes engendrent le dual, puis la dimension de la somme directe est majorée par celle de l’espace des endomorphismes.
- **Q6 et Q7.** Le coefficient $a_{ij}$ se lit avec l’unité matricielle $E_{ji}$. La puissance imposée s’applique au produit parce qu’il appartient au groupe, sans supposer que les facteurs commutent.
- **Q8.** La loi des blocs diagonaux est établie avant l’injectivité. Le terme $pgq$ est de carré nul. La condition d’exposant fini intervient pour l’annuler dans le noyau du morphisme.
- **Q9 à Q11.** Les puissances négatives sont nécessaires en Q9. La construction des coordonnées de Q10 utilise Q6.b et ne requiert aucun exposant commun. En Q11, la minoration conserve la norme du projecteur pour tenir compte du choix arbitraire du supplémentaire.
- **Q12.** Le calcul de la norme d’opérateur donne $1+|n|$. Les vecteurs unitaires choisis pour exclure une borne inférieure uniforme dépendent de l’indice. Pour un vecteur fixé non nul, la borne inférieure reste strictement positive.

## Contrôle de forme

Les deux versions comportent chacune 13 solutions, dont celle de Q0. Le guide propose 26 indications graduées. Les blocs de formules et les expressions en ligne ont été lus par le parseur Markdown mathématique et rendus localement avec KaTeX. Les contrôles de structure et de densité des formules n’ont relevé aucune anomalie.
