# Revue du corrigé — Centrale-Supélec MP-PC-PSI-TSI, Informatique commune 2019

**Périmètre.** Les 24 questions du texte fourni sont traitées, dans l'ordre, dans les deux versions. La section II.C fait la liaison entre mesures et ajustement, sans question numérotée. Aucun rapport de jury ni copie de correction antérieure n'a été fourni.

## Figures et données

- Les figures du dispositif, du seuillage et de la chaine ne nécessitent aucune lecture chiffrée. L'ordre ligne-colonne de Q5 et la définition des angles de Q21 viennent du texte. La documentation utile de la figure 4 est transcrite.
- **Q8–Q9 :** le schéma des anneaux ne fournit pas dans l'extrait de règle métrique explicite pour le rayon extérieur. Le corrigé couvre tout le cliché jusqu'au centre de pixel le plus éloigné, avec des bandes de même largeur radiale. La variante limitée aux anneaux complets est indiquée dans le guide. Le codage d'un anneau vide est une convention, non une mesure. La complexité donnée est celle du classement direct programmé.
- Ni une calibration numérique profil-cote, ni une série numérique `Fz` ne sont fournies. Aucune question ne demande de reconstruire cette calibration ni de donner des valeurs numériques de $L_p$ et $L_0$.
- **Questions non traitables faute de figure : aucune.**

## Points de vigilance

- **Q11 :** l'appel à `curve_fit` suit l'interface abrégée. La convergence sur la branche physique dépend en pratique des données, de la mise à l'échelle et de l'initialisation.
- **Q12–Q15 :** la précision d'environ 16 chiffres concerne les flottants normalisés. L'ordre deux annoncé pour la dérivée centrée suppose en toute rigueur une régularité suffisante, par exemple une dérivée troisième continue au voisinage du point ; la seule hypothèse $C^2$ n'assure pas en général cet ordre. Le choix du pas est indicatif. À l'origine, la formule relative ne définit aucun quotient : le pas absolu de remplacement est explicité.
- **Q16 et Q19 :** la convergence depuis tout point initial n'est pas garantie. Les tests portent sur des dérivées estimées ; la courbure positive est contrôlée dans le cas d'un minimum non dégénéré. Une courbure dégénérée n'exclut pas un minimum, mais le contrôle utilisé ne permet pas de le confirmer.
- **Q22–Q24 :** le bloc modifié est contigu sans bouclage. Les rejets comptent comme itérations. Le seuil de variance est reproduit tel que demandé et ne certifie pas, à lui seul, l'équilibre physique.

## Compteurs

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0
