# X-ENS MP — Physique 2017 · Revue du corrigé

## Périmètre

Rédaction originale à partir des huit pages de l’énoncé *Mécanismes physiques de la perception auditive*. Le fichier `data/sources/annales/x-ens_mp_physique_2017/sujet.txt` a été lu intégralement. Les passages ambigus ont été confrontés au PDF du même répertoire, en particulier aux pages 2, 3, 4, 6, 7 et 8. Les deux exemples publiés ont servi de repères de présentation.

La revue porte sur les deux corrigés rédigés pour ce sujet. Aucune copie antérieure ni aucun rapport de jury n’ont été utilisés. Les niveaux de gravité ci-dessous indiquent l’effet qu’aurait une mauvaise interprétation sur la solution.

Les deux versions traitent **35 questions numérotées de 0 à 34**, sans omission. Les sous-questions 4.a et 4.b, 28.a et 28.b, 30.a et 30.b sont repérées dans la solution du numéro correspondant.

## Lecture de la source et points corrigés

| Repère | Nature et portée | Traitement retenu |
|---|---|---|
| Figures 1 à 4 | Limite de l’extraction du texte | Les images de microscopie et les dessins sont incomplets dans le texte. Aucune mesure n’est tirée des micrographies. Le tableau de la figure 3, dont une case essentielle a disparu, est lisible dans le PDF local. |
| Q0 à Q2 | Notation altérée, effet mineur | Les symboles d’énergie de conformation mal extraits sont rétablis en $\varepsilon_F$, $\varepsilon_O$ et $\varepsilon$. Les symboles de comparaison et les exposants ont été rétablis d’après les expressions du sujet. |
| Q1 à Q18 | Contradiction de convention, effet majeur | Le paragraphe sous la figure 3 inverse les extensions des canaux. Le tableau de cette figure donne un allongement du ressort de $x-d$ à l’état ouvert et de $x$ à l’état fermé. Le dessin et la légende de la figure 4 confirment ce choix. Il rend l’ouverture plus probable en traction et reproduit les signes de l’équation (3). |
| Q4 et Q5 | Vocabulaire ambigu, effet sur la tension | La moyenne de la déflexion imposée en Q5 identifie $x_r$ à la coordonnée de demi-ouverture. Les deux tensions possibles et la tension moyenne sont distinguées. Une variation de 10 % est interprétée comme dix points de probabilité. Le guidé précise l’effet de l’interprétation relative. |
| Q11 | Cas limite, effet local | Au seuil, la raideur minimale est nulle. La branche de pente négative existe pour une inégalité stricte. Les valeurs numériques initiales donnent une raideur positive. |
| Q13 | Hypothèse physique déterminante | Le cycle tracé suppose que les états stables persistent jusqu’aux points de retournement, que les deux branches extrêmes sont accessibles et que le balayage franchit les deux seuils. L’hystérésis dépend du suivi des états métastables. |
| Q24 | Singularité du modèle linéaire, effet majeur | Au seuil et à la résonance exacte, la solution particulière purement harmonique n’existe pas pour un forçage non nul. Le tracé représente la limite du gain. La saturation apparaît en Q27 et Q28. |
| Q27 | Coquille dans le domaine des indices, effet majeur | La page 7 exclut seulement $k=0$. Or $k=-1$ donne le conjugué du fondamental, de même module. Les deux rangs de module 1 sont conservés. Seuls les rangs impairs de module au moins 3 sont négligés à faible amplitude près de la résonance. |
| Q30 à Q32 | Domaine des approximations | L’échelle ionique est $\tau$. La première harmonique suit l’enveloppe mécanique après le transitoire. La proximité du seuil est prise assez forte pour que $\kappa\lvert\nu-\nu_c\rvert\ll\omega_0$ et que l’amplitude change peu en une période. Le paramètre de commande dépend de la moyenne de la concentration. |
| Q31 à Q34 | Conditions d’existence et de régulation, effet majeur | Le repos exact est invariant. Une fluctuation amorce l’oscillation après franchissement du seuil. L’entrée résiduelle doit permettre ce franchissement. Une ouverture croissante ne garantit pas à elle seule une hausse de l’entrée moyenne. La courbure locale et la force du couplage sont explicitées. |

Les croquis de Q3, Q5, Q9, Q11, Q12, Q13 et Q24 sont des tracés qualitatifs construits à partir des équations. Ils ne représentent aucune donnée expérimentale supplémentaire. La Q21 précise le sens et l’évolution des trajectoires dans le plan de phase. Aucune réponse numérique ne dépend d’une lecture graphique incertaine.

## Vérifications physiques

- **Q0 à Q5.** À température ambiante, l’énergie élastique est de l’ordre de $5\times10^{-21}\,\mathrm J$. La précontrainte moyenne vaut environ $10^{-11}\,\mathrm N$ par élément. L’inversion exacte de la sigmoïde et sa tangente donnent toutes deux environ $7\,\mathrm{nm}$ pour passer de 50 % à 60 % d’ouverture.
- **Q6 à Q15.** La force obtenue en comptant les canaux ouverts donne le même résultat moyen que la somme des tensions moyennes. Le facteur de réduction de la raideur au centre de la fenêtre est $1-\nu$. La résultante à force fixée change de signe dans le sens stabilisant sur chacune des branches croissantes.
- **Q16 à Q25.** Le déterminant du système des modes libres et l’élimination de la variable interne donnent le même polynôme. Son terme constant est $\alpha\kappa$. La pulsation au seuil vaut environ $10^2\,\mathrm{rad\,s^{-1}}$. La normalisation de la force par $\lambda$ donne à $f_0$ les dimensions d’une vitesse et au gain celles d’une durée.
- **Q26 à Q28.** La convention d’amplitude complexe implique une amplitude de crête $2|y_1|$. Les trois permutations des rangs $(1,1,-1)$ fixent le coefficient du terme cubique résonant. La puissance du stimulus dans la loi du gain est $-2/3$.
- **Q29 à Q34.** Le bilan d’énergie moyen et la projection sur le fondamental donnent la même amplitude libre. Le produit croisé des deux exponentielles explique le facteur 2 dans la moyenne de $y^2$. La stabilité de l’amplitude et de la concentration est vérifiée dans le guidé à l’ordre du modèle moyenné.

## Vérifications de forme

Les deux versions suivent les parties I, II et III et leurs subdivisions. Chaque numéro comporte une solution. Le guidé ajoute 58 indications, des rappels de cours et des contrôles de calcul. Il représente environ 1,9 fois le volume du brut. Les applications numériques sont arrondies à un chiffre significatif. Les nombres imposés par le sujet et les coefficients exacts sont conservés.
