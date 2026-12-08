# Revue du corrigé — Centrale-Supélec PSI, Sciences industrielles 2019

**Périmètre.** Les deux corrigés couvrent Q1 à Q34 dans l'ordre. La source fournie est le texte du sujet et du document réponse ; aucun rapport de jury ni corrigé antérieur n'est fourni. Les équations des schémas-blocs et les branches du graphe de structure sont reconstructibles. Les tracés à l'intérieur de plusieurs graphiques ne le sont pas.

## Résultats limités par la source

| Questions | Limite | Traitement retenu |
|---|---|---|
| Q1, Q10, Q13 | La figure 4 ne livre pas ses extrema temporels. | Les fréquences et amplitudes spectrales sont données explicitement. Pour l'exigence **par harmonique**, la résolution plafond est $13\ \mu\mathrm{m}$ ; s'il était attendu une lecture de l'amplitude globale sur la figure 4, celle-ci n'est pas vérifiable. |
| Q15 | Pas de points lisibles sur la caractéristique couple-couple de la figure 9. | Pente théorique $3{,}12$, méthode de confrontation et limite d'identifiabilité. Aucune pente n'est déclarée mesurée. |
| Q19, Q22, Q23 | La figure 10 conserve les axes mais pas les coordonnées des ruptures de pente ou les niveaux des paliers. | Une majoration de l'angle suffit pour Q19. Pour Q22–Q23 : formules d'identification, encadrement du couple sous l'hypothèse que le palier est dans le cadre, mais pas d'inertie expérimentale inventée. |
| Q34 | Pas de trace exploitable pour chronométrer la réponse de la figure 18 ni mesurer les crêtes de la figure 19. | Temps de réponse **théorique** à amortissement critique et test d'erreur relative à partir de l'échelle, conditionné à l'absence d'écrêtage du tracé. |

## Points d'incertitude et contrôles

- **Q6.** Le code applique le facteur deux de l'énoncé. Pour la grandeur continue physique, la moyenne ne se double pas. Avec l'exponentielle de Fourier de signe négatif, l'argument du coefficient positif d'une sinusoïde pure sur un nombre entier de périodes est sa phase en convention **cosinus** ; une phase écrite en convention sinus s'en déduit en ajoutant $\pi/2$. Cela ne change ni les amplitudes demandées ni la règle de déphasage de Q7.
- **Q9.** La conclusion d'incompatibilité résiste à la distinction entre pulsation propre et véritable coupure à $-3$ dB.
- **Q11, Q21.** Le signe moins de la loi vis-écrou vient du mouvement de l'écrou relativement à la vis. Le moment des poids est positif dans la convention géométrique donnée, d'où un couple moteur de maintien négatif.
- **Q21–Q23.** Une incohérence physique des données mérite d'être signalée : pour le solide 3, le théorème de Huygens imposerait $J_3\geq m_3a_3^2\simeq1{,}70\ \mathrm{kg\,m^2}$ autour de l'axe en $B$, mais le sujet donne $0{,}60\ \mathrm{kg\,m^2}$ sur cet axe. Le calcul demandé utilise la valeur **telle que définie**, sans la réinterpréter comme une inertie au centre de masse. Cette incohérence limite la portée d'une validation physique.
- **Q23.** L'inertie ramenée par égalité des énergies ne contient pas le rendement. Celui-ci apparaît dans le coefficient effectif si l'équation moteur est normalisée avec un coefficient unité devant le couple fourni.
- **Q30.** Le texte indique la plage $0{,}04$–$0{,}09\ \mathrm{rad}$ sans tabuler $B_1,B_2$. Les rapports d'erreurs sont déterminés sans ambiguïté. Les écarts de 9 et 8 mrad correspondent à une conversion proportionnelle commune des deux amplitudes cartésiennes ; les plages sans cette hypothèse sont également données.

## Compteurs

Les erreurs ci-dessous concernent le corrigé après contrôle, non les incohérences du sujet. Le compteur de source dénombre les questions dont une **conclusion expérimentale demandée** reste au moins partiellement indéterminable : Q15, Q22, Q23 et Q34. Aucune question n'est omise en entier.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 4
