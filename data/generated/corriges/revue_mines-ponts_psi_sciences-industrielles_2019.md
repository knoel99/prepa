# Revue du corrigé — Mines-Ponts PSI, Sciences industrielles 2019

## Périmètre

Les 29 questions apparaissent dans les deux versions. Source : texte extrait des 12 pages de sujet. Ni les annexes A1 à A4, ni les 11 pages de document-réponse, ni un rapport de jury ne sont fournis. Aucune cote n'a été déduite de la seule extension d'un axe gradué.

## Résultats limités par la source

| Questions | Limite et traitement retenu |
|---|---|
| Q1, Q2 | Sens du vérin et symboles de son attache et de son guidage non visibles. Critère des entraxes, mobilité utile, hyperstatisme du quadrilatère, formule spatiale et variantes explicites pour le vérin. |
| Q4, Q5, Q6 | Pas de construction à l'échelle, de trait de la figure 3 ni de durée exigée. Construction décrite ; temps et débits calculés par mètre de course et par vérin. |
| Q12 | Les quatre pics et le signal de mesure de la figure 8 manquent. Critère sur les maxima et test de compatibilité avec la plage de précontrainte, sans inventer un verdict par longueur. |
| Q13 | Pas de position dessinée sur le document-réponse. Signes déterminés par les abscisses des attaches ; formule générale et spécialisation à deux paires symétriques. |
| Q16 | Figure 12 et seuil d'Id 1.4.3.1 manquants. Valeurs initiales et finales établies pour les deux angles. |
| Q17, Q18 | Dimensions orientées d'A2.2–A2.3 et droite de la figure 13 indisponibles. Fermeture et dérivée données dans des coordonnées d'attaches explicites ; pas de pente numérique. |
| Q19, Q21, Q24 | A4 manque : le comportement entrée-sortie est déterminé par les équations, mais pas la normalisation ni la position originale de chaque bloc numéroté. La réalisation proposée précise ses signaux et donne également le transfert indépendant du découpage. |
| Q22, Q23 | Décomposition et valeurs de Bode illisibles. Ordre, identification, unités et condition de réduction fournis ; pas de constantes numériques supposées. |
| Q25, Q27 | Coupure et marge obtenues par le calcul malgré l'absence du Bode du document-réponse. Le seuil de marge d'A3 manque pour statuer et dimensionner numériquement l'avance. |
| Q28, Q29 | Réponse temporelle du PID et critères chiffrés non joints. Méthode de lecture, allure du rejet et régime permanent déduits ; temps et dépassement non inventés. |

## Points de contrôle

- **Q7–Q9 :** le pas d'environ $720\ \mathrm{mm/tour}$ est un recoupement par le couple arrondi, la précontrainte et l'angle de $17^\circ$, non une lecture effective de la figure 5. La validation du réglage sur obstacle est corroborée par la plage explicitement donnée avant Q12.
- **Q10–Q11 :** le calcul emploie le point d'articulation $O_3$ commun aux figures 6 et 7, le déport signé de la figure 7 et une définition explicite de l'angle d'axe. Il ne confond pas accélération nulle **en rotation** et accélération nulle du centre de masse.
- **Q15 :** la limite $1/\sqrt2$ s'applique au second ordre usuel et au transfert relatif ici. Le numérateur de la transmissibilité absolue interdit de conclure à l'absence stricte de pic de cette dernière.
- **Q28 :** la marge obtenue avec une avance de phase n'est pas attribuée sans justification au PID optimisé.

## Compteurs

Le compteur de source ci-dessous compte une question dès qu'un résultat **demandé** (lecture, affectation au schéma, tracé coté ou comparaison à un seuil) ne peut être entièrement restitué. Il s'agit des 19 numéros du tableau, non de questions omises. Les limitations documentaires ne sont pas comptées comme erreurs de calcul.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 19
