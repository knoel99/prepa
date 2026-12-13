# X-ENS PSI — Sciences industrielles 2025 · Revue du corrigé

## Périmètre de la relecture

Le sujet XSR du 15 avril 2025 a été lu intégralement dans le fichier `data/sources/annales/x-ens_psi_sciences-industrielles_2025/sujet.txt`. Le PDF du même répertoire a servi à contrôler les notations et les figures nécessaires aux réponses de cours. La pagination citée ci-dessous est celle du livret imprimé. Le PDF comprend la couverture et les seize pages du livret.

Il s’agit d’une rédaction originale. Les deux exemples de référence ont servi à la mise en forme. Aucune copie candidate ni aucun rapport de jury ne sert de source aux réponses. Les constats de la revue concernent le sujet, son extraction et les deux versions rédigées.

**Le corrigé est partiel.** Les 54 numéros permettent la correspondance avec le livret. Les rubriques qui exposent une notion de cours sans résoudre l’application sont signalées dans les deux versions. Les calculs d’emploi de l’arme, de choix de munitions, de dimensionnement de ses composants, de diagnostic et de réglage de la visée sont exclus.

| Couverture | Nombre | Questions |
|---|---:|---|
| Réponse complète à la question de cours ou de modélisation | 8 | Q1, Q2, Q16, Q24, Q32 à Q34, Q38 |
| Portée limitée à des notions générales ou à un contrôle de cohérence | 38 | Q7 à Q15, Q17 à Q23, Q25 à Q29, Q31, Q35 à Q37, Q39 à Q46, Q48, Q49, Q51, Q53, Q54 |
| Application opérationnelle non traitée | 8 | Q3 à Q6, Q30, Q47, Q50, Q52 |

Dans les huit rubriques non traitées, l’encadré du guide indique le périmètre de l’exclusion. Le nombre de titres « Solution » ne mesure donc pas le nombre de réponses complètes.

## Contrôle du sujet et de son extraction

| Repère | Nature et importance du constat | Traitement retenu |
|---|---|---|
| Q1 et Q2, p. 3 | Schéma absent du texte, indispensable au décompte | Lecture sur le PDF des cinq sommets et des symboles en O, B, D, F et H. Le décompte des contraintes porte sur le graphe initial. L’équivalence de mobilité est démontrée séparément. |
| Q9 à Q13, p. 5 | Ambiguïté majeure de coordonnée | Le dessin mesure la position depuis un support fixe. Le texte fixe la position initiale à $L_0$ puis associe le retour à la position initiale à une cote nulle. Les deux versions distinguent la cote absolue et l’écart à l’état initial. |
| Q11 à Q13, p. 5 | Limite mathématique d’une condition exacte | Un repos instantané ne prouve pas l’équilibre. Pour une évolution libre linéaire homogène, une solution non nulle ne peut atteindre exactement l’état nul à date finie. Le raisonnement ne vaut pour la position initiale que si elle est aussi une position d’équilibre. Aucune tolérance arbitraire n’est ajoutée. |
| Q14 à Q17, p. 6 et 7 | Axes et indices dégradés | Contrôle de la figure et de la position du point de réduction sur l’axe de symétrie. La lettre $A$ désigne à la fois un point et un coefficient d’inertie. La preuve de Q16 n’utilise aucune symétrie longitudinale entre les extrémités. |
| Q17 et Q20, p. 3 et 7 | Domaines angulaires distincts | La présentation et la Q20 ne donnent pas la même borne supérieure. Les extrema sur toutes les directions sont distingués des extrema sur une plage restreinte. |
| Q21, p. 6 et 7 | Incompatibilité majeure des données inertielles | Le théorème de Huygens impose un moment au moins égal au produit de la masse par le carré de la distance entre les axes. Le moment annoncé en $A$ est inférieur à cette borne. Aucune nouvelle valeur ni réattribution au centre de masse n’a été supposée. |
| Q22 à Q25, p. 8 et 9 | Schéma perdu et indices corrompus dans le texte | La démarche générale distingue les vitesses relatives des vitesses qui interviennent dans l’énergie cinétique. Les calculs de la transmission particulière sont exclus. |
| Q26 à Q29, p. 9 | Barres de complémentation absentes et conventions de transmission incomplètes | Les quatre notations ont été vérifiées sur le PDF. Le texte ne définit pas le codage des messages. La résolution, l’erreur de quantification et l’exactitude sont distinguées. |
| Q32 à Q34, p. 11 | Notation et unité | Le schéma donne bien $K_I$ pour la constante de couple et $K_e$ pour le retour électromécanique. L’unité imprimée pour le moment d’inertie est $\mathrm{kg/m^2}$. L’unité dimensionnellement correcte est $\mathrm{kg\,m^2}$. |
| Q35, p. 11 | Incompatibilité numérique majeure | Le double de l’inertie individuelle imprimée dépasse déjà le total annoncé pour deux moteurs et une inertie supplémentaire non négative. Les deux valeurs ne peuvent donc être utilisées ensemble. Aucune correction décimale conjecturale n’est faite. |
| Q38, p. 12 | Convention d’unité | Le bloc de conversion de la figure fournit des degrés. Le gain est donc exprimé en volts par degré. |
| Q41 et Q44, p. 13 et 14 | Document réponse manquant | Le DR1 annoncé en page 1 n’est ni annexé aux 17 pages du PDF local ni fourni séparément dans le dossier. Aucun tracé sur ce document n’est revendiqué. |
| Q43 et Q49 à Q51, p. 14 à 16 | Indices ambigus | Le coefficient intégral du correcteur et la constante de couple ont des dimensions différentes. La page 16 imprime $C_{3p}$ là où la notation antérieure est $C_{p3}$. Cette inversion est signalée sans en déduire de réglage. |

Les courbes des pages 5 et 13 à 16 ne sont pas restituées par le texte. Les réponses de cours précisent les conditions d’une lecture graphique quand elles sont pertinentes. Aucune durée, marge, valeur de réglage ou distance n’est présentée comme lue sur ces courbes. Les exclusions de fond subsistent indépendamment de la disponibilité du PDF.

## Vérifications des démonstrations

- **Q1 et Q2.** La relation d’équiprojectivité rend une seule contrainte redondante. La démonstration de la liaison équivalente contient la réciproque.
- **Q16 et Q17.** Les deux plans de symétrie annulent les produits d’inertie. La rotation d’un quart de tour justifie l’égalité des moments transversaux. La forme quadratique reste comprise entre les moments principaux.
- **Q24 et Q25.** La condition suffisante de constance de l’inertie équivalente porte sur les composantes de rotation dans les bases principales. Le calcul au centre de masse évite de compter deux fois l’énergie de translation.
- **Q32 à Q34.** Le bilan thermique utilise les pertes Joule. L’élimination du courant conserve le signe du retour électromécanique. Les deux approximations sur le frottement ont été vérifiées séparément avant normalisation du polynôme.
- **Q39 à Q46.** La valeur finale est subordonnée à la stabilité. La marge de phase et la marge de gain se lisent à des pulsations définies différemment. L’entrée définitive dans une bande et l’erreur à date fixée sont deux mesures distinctes.
- **Q51, Q53 et Q54.** L’exemple de retard illustre la non-unicité d’une identification. Il ne constitue pas un diagnostic du système. Les forces d’inertie sont introduites seulement dans l’écriture relative du principe fondamental.

## Contrôle éditorial

Les deux versions reprennent dans l’ordre les 54 numéros du texte et comportent chacune une présentation, trois parties et un bilan. Le guide comporte 60 encadrés d’indication, des rappels de cours et des remarques de méthode. Sa longueur représente environ 1,77 fois celle du brut.

Les formules des deux versions ont été contrôlées avec KaTeX en mode strict. Chaque bloc comporte une seule relation. La matrice d’inertie est écrite en `pmatrix`. Les fichiers sont en UTF-8, sans caractère de contrôle parasite. Le dossier contient uniquement le brut, le guide et cette revue.
