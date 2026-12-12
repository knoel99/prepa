# X-ENS MP — Physique 2018 · Revue

## Périmètre

Le sujet « Étude du dispositif de propulsion du lanceur Ariane 5 » a été lu intégralement dans `data/sources/annales/x-ens_mp_physique_2018/sujet.txt`. Les deux corrigés ont été rédigés directement à partir de l’énoncé. La présente revue porte sur ces rédactions, sans copie antérieure à noter ni attribution au jury.

Les six parties et les questions 1 à 41 sont traitées dans l’ordre. Les graphes demandés sont des tracés qualitatifs en texte, sans échelle. Les chiffres supplémentaires mentionnés ci-dessous servent à contrôler les calculs avant l’arrondi à un chiffre significatif demandé pour les réponses.

## Figures et limites de la transcription

Le texte conserve les légendes, mais perd notamment les courbes, les silhouettes des jets et la pente de la figure 7. Les sept figures ont pu être consultées dans le fichier `sujet.pdf` du même répertoire. Les lettres des schémas et les lectures de courbes proviennent de ce document local.

- **Figure 1, p. 1, Q10 à Q12.** (a) divergent, (b) convergent, (c) convergent-divergent. Les profils de vitesse se déduisent du signe de la relation (5). La figure ne fixe pas leur pente.
- **Figure 2, p. 4, Q24 et Q31.** À gauche, l’abscisse $0{,}13$ donne une ordonnée proche de $4{,}6$. À droite, l’abscisse $3{,}6$ donne environ 10. Le rapport représenté est $A/A_c$. Il faut l’inverser à l’entrée seulement. Les résultats se vérifient avec la Q17.
- **Figure 3, p. 5, Q25.** Le domaine grisé est droit en a, resserré en b, élargi en c. L’ordre des trois régimes ne se déduit pas de la seule légende. Il s’agit respectivement des cas adapté, sur-détendu et sous-détendu.
- **Figure 4, p. 5, Q30.** L’ordonnée $1/110$ est juste sous $10^{-2}$. L’abscisse correspondante est voisine de $3{,}6$. Seule l’ordonnée est logarithmique. Le calcul de la Q29 confirme cette lecture.
- **Figure 5, p. 6, Q32.** On lit $T_s/T_0$ voisin de $0{,}34$. La racine carrée de ce rapport donne le rapport des célérités. La Q27 permet une vérification indépendante de la lecture.
- **Figure 6, p. 6, Q36 à Q40.** La fente est diamétrale, le trou cylindrique a un rayon initial non nul et le canal annulaire a deux fronts. Aucune dimension n’est mesurée sur le dessin. L’étoile de la Q40 est une proposition qualitative et sa régularité exacte n’est pas établie.
- **Figure 7, p. 7, Q41.** La tangente à l’origine donne environ $5\ \mathrm{m\,s^{-2}}$. Après l’étoile, la pente est voisine de $4\ \mathrm{m\,s^{-2}}$. La légende seule ne donne que le temps d’extinction. Le couple $100\ \mathrm s$ et $500\ \mathrm{m\,s^{-1}}$ sert à lire la tangente prolongée. Le tracé ne résout pas séparément le largage.

Les symboles dégradés par l’extraction ont été vérifiés sur le PDF, en particulier $M'_0$ à la Q22, $e_0\ll R_0$ à la Q37 et $t^\star$ à la Q41.

## Relecture scientifique

- **Q1 à Q4 — enjeu majeur pour le bilan de quantité de mouvement.** La poussée de la relation (3) est opposée au jet. Le terme de pression est laissé de côté conformément au modèle. La moyenne du carré de la vitesse est distinguée de sa racine. Le débit fictif de la Q3 résulte de la masse volumique, de la section et de la vitesse thermique.
- **Q5 à Q8 — passage à l’écoulement réel.** La dérivée donnant la célérité est prise à entropie constante. La masse volumique d’entrée est calculée avec la pression et la température locales. La vérification du débit utilise $D$ et la vitesse moyenne dirigée.
- **Q9 à Q12, Q19 à Q23 — enjeu majeur pour l’amorçage.** La section critique $A_*$ dépend des conditions d’entrée. Une section géométrique $A_c$ inférieure à ce minimum est incompatible avec le débit imposé pour les conditions d’entrée fixées. La rédaction distingue le passage au supersonique du retour limite sur la branche subsonique.
- **Q13 à Q18, Q26 à Q29 — contrôle algébrique.** La dérivation logarithmique de l’invariant de la Q17 redonne (6). Le premier principe donne la même constante de température que la différentiation en Q27. Le facteur d’entrée reste dans la loi exacte. La soustraction de l’unité est conservée en Q29.
- **Q24, Q30 à Q33 — enjeu majeur pour les arrondis.** Les abscisses ont été conservées avant arrondi. Pour le rapport 45, hors du tracé de la figure 2, la comparaison utilise la monotonie. Aucune pression de sortie n’a été extrapolée graphiquement.
- **Q34 et Q35 — sens des actions mécaniques.** Les forces de pression exercées par le gaz sur le convergent et le divergent ont des composantes axiales opposées. L’imperméabilité d’une paroi inclinée met en défaut une vitesse strictement axiale.
- **Q36 à Q40 — approximation géométrique.** Le débit suit la surface active. La courte phase où subsiste le seul front intérieur dure $e_0/u$. Elle est distinguée du créneau limite. Le critère de choix en Q39 est une poussée initiale élevée puis régulière.
- **Q41 — enjeu majeur pour l’interprétation du vol.** Le bilan vertical est appliqué au départ. Le poids est ajouté à la résultante pour estimer la poussée. Après extinction, la pente reste positive et le modèle de vol vertical avec la seule force de la Q32 ne suffit plus. Le pourcentage demandé utilise la valeur de la Q32 malgré la sur-détente réelle au sol.

## Vérifications numériques

En unités SI et avant arrondi, on obtient $v_0\simeq 187{,}5\ \mathrm{m\,s^{-1}}$ et $M_0\simeq 0{,}129$. La loi de section conduit à $k_{c0}\simeq 0{,}219$, puis à $A_c\simeq 0{,}0429\ \mathrm{m^2}$.

À la pression d’adaptation, le calcul donne $M_s\simeq 3{,}62$, $k_{sc}\simeq 10{,}4$ et $T_s/T_0\simeq 0{,}338$. La vitesse obtenue par conservation de l’enthalpie totale est voisine de $3\,050\ \mathrm{m\,s^{-1}}$. On retrouve $F_s\simeq 0{,}763\ \mathrm{MN}$, contre $F_{\mathrm{th}}\simeq 6{,}47\ \mathrm{MN}$.

Pour la pente initiale, une courte sécante de la figure 7 donne environ $53\ \mathrm{m\,s^{-1}}$ en $10\ \mathrm s$. Sa pente est légèrement supérieure à celle de la tangente, conformément à la convexité de la courbe. Avec $g\simeq 10\ \mathrm{m\,s^{-2}}$, le produit de la masse initiale par $g+a_0$ vaut environ $12\ \mathrm{MN}$ avant arrondi. Le quotient vaut alors près de $6{,}4\,\%$, soit **environ 6 %** à la précision demandée.
