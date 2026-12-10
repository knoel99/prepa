# ENS PC — Mathématiques 2009 · Revue

## Source et couverture

Le fichier texte contient sept sauts de page et aucun texte exploitable. La rédaction et la relecture s’appuient sur les sept pages du PDF, lues à partir d’un rendu local. Le scan est lisible sur toute l’épreuve et ne comporte aucune figure ni annexe à interpréter. Le dossier de l’épreuve fournit le sujet seul. [Fichier texte](../../../../sources/annales/ens_pc_mathematiques_2009/sujet.txt) · [Sujet PDF](../../../../sources/annales/ens_pc_mathematiques_2009/sujet.pdf)

Les deux corrigés couvrent les 26 demandes du sujet, soit 16 en A, 6 en B et 4 en C. Les repères QA.6, QA.7 et QA.9 introduisent des groupes de sous-questions. Leurs consignes sont reprises aux endroits où elles s’appliquent.

## Points vérifiés

| Repère | Point de vigilance | Traitement retenu |
| --- | --- | --- |
| QA.1, QA.3 | Le « réel positif » de QA.1 peut être nul. | L’unicité est établie sur $[0,+\infty[$, puis la valeur nulle est reliée aux racines de $P$. |
| QA.2, QA.7.3 | Les dérivées latérales peuvent différer quand une valeur absolue change de régime. | Les six pentes de QA.2 sont calculées. L’exemple en $0$ fournit le contre-exemple demandé en QA.7.3. |
| QA.6.3 | Si $m(x)=\varepsilon$, la borne inférieure évidente peut être atteinte. | Une demi-tolérance permet de déduire une estimation strictement inférieure à la tolérance demandée. |
| QA.7.2, QA.7.4, QA.8 | La justification de la dérivée et son contrôle global exigent de traiter les points exceptionnels. | La différence de puissances isole le taux d’accroissement hors des racines. Le terme de premier ordre donne les pentes aux racines simples. Le théorème des accroissements finis est appliqué après subdivision. |
| QA.10 | L’indice de $\alpha_n$ pourrait suggérer une borne uniforme en $P$. | La preuve construit une constante strictement positive pour le polynôme fixé, à partir du prolongement de $f$ aux racines et de ses limites aux deux infinis. |
| QB.4, QB.5 | Il faut retirer le maximum avec $1$ en QB.4 et conserver le quotient $a_0/a_1$ sans facteur $2$ en QB.5. | L’annulation du produit en $1$ traite le premier point. L’initialisation de la récurrence sur les coefficients pondérés traite le second, degré $1$ compris. |
| QC.1 à QC.3 | La recherche du prochain point doit finir et l’exclusion porte sur des intervalles ouverts. | La divergence de $m$ à droite assure l’existence du prochain test accepté. Un minorant des pas assure l’arrêt. Les bords susceptibles de porter une racine sont conservés, et la grille contrôle toute la zone ajoutée. |
| QC.4 | L’énoncé imprime $m(x_n)$, alors que les $x_i$ désignent les racines inconnues. Une approximation quelconque peut aussi surestimer un rayon. | La solution traite les $y_j$ et les points d’essai. Elle utilise une borne inférieure certifiée par dichotomie et une demi-maille, avec une preuve de la même garantie $Z_\varepsilon$. |

La dépendance de $\alpha_n$ au polynôme en QA.10 est réelle. Pour $\delta>0$, considérons $P_\delta(X)=(X-1)(X^2+\delta^2)$. Sa seule racine réelle est $1$ et elle est simple, donc $d(0,Z)=1$. Le terme d’indice $2$ dans l’équation (1) en $0$ vaut $m(0)^2$, et le membre à équilibrer vaut $\delta^2$. On a donc $m(0)\leq\delta$. Une même constante strictement positive ne peut ainsi convenir à tous les polynômes de degré $3$.
