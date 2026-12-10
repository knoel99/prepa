# X-ENS PSI — Physique PSI 2018 · Revue

## Périmètre et verdict

Les 50 questions ont été relues contre les huit pages de l’énoncé. La rédaction part de l’intégralité de `sujet.txt`. Le PDF local `sujet.pdf` a permis de vérifier les symboles altérés à l’extraction et les figures, en particulier le montage de compensation, le pont redresseur, le hacheur et la cellule de ligne. Les exemples de corrigés ont servi de gabarit éditorial. La relecture porte sur une rédaction originale et s’appuie sur le sujet et sur les calculs. Le dossier source contient le sujet dans les deux formats. Le rapport de jury n’y figure pas.

Les deux versions traitent Q1 à Q50. Les résultats graphiques sont donnés sous forme de constructions, de tableaux d’états et de chronogrammes définis par leurs intervalles. Le point qui impose de corriger une donnée de l’énoncé est l’égalité de puissance en Q35.

## Figures et précision des lectures

| Questions | Limite de l’extraction texte | Vérification locale et traitement dans le corrigé |
|---|---|---|
| Q12 à Q15 | Symboles et vecteurs de Fresnel dispersés dans le texte. | La page 4 du PDF fixe l’orientation du triangle de tensions et le sens de $\varphi_m$. La construction est décrite par ses points de départ et d’arrivée. |
| Q17 à Q24 | Connexions, polarités et tracés graphiques incomplets dans le texte. | Le pont de la page 4 et le chronogramme de la page 5 permettent de reconstruire les couples d’interrupteurs, les états du transistor et la tension de la bobine. Les intervalles sont donnés aux instants de commutation près. |
| Q24 | Le texte seul ne donne ni les hauteurs du tracé ni la largeur des impulsions. | Le quadrillage du PDF donne environ 10 divisions pour la crête de tension, 5 pour $E_0$ et 1 pour $RI_{Am}$. Les fronts sont à environ $0{,}6$ fois la crête en valeur absolue. Les valeurs numériques d’aire et de moyenne sont des estimations. La faible différence $\langle v\rangle-E_0$ est particulièrement sensible à la lecture et le nouveau courant moyen est donc donné par sa relation littérale. |
| Q26 à Q33 | La topologie du hacheur et les flèches sont difficiles à restituer à partir de l’extraction. | La page 6 du PDF fixe les potentiels de référence. Les nœuds et les boucles de chaque phase sont explicités, puis les niveaux de tension sont donnés sur les deux intervalles. |
| Q46 à Q50 | Le texte extrait réduit certains symboles grecs à des lettres latines et déplace les radicaux. | La page 8 du PDF confirme $\Lambda$ pour l’inductance linéique et $\Gamma$ pour la capacité linéique. La structure série-parallèle de la cellule fixe les signes des deux équations locales. |

## Points de fond vérifiés

- **Q1, Q2 et Q6.** Les approximations de courant et de tension ont des critères différents. La faible longueur électrique limite le retard de propagation. Le courant de charge capacitive doit aussi rester petit devant celui de l’installation. L’application de Q6 utilise une célérité indicative de ligne aérienne et une capacité exprimée par microfarad, puisque les paramètres réels de la ligne ne sont pas fournis.
- **Q14 et Q15.** L’angle $\varphi_m$ est le déphasage du courant de compensation. La chute $jX\underline I_C$ fait partie de la somme qui donne la tension réseau. Avec pertes, la compensation fixe à la fois la composante active du courant du moteur et la composante réactive nécessaire à l’optimum.
- **Q22 à Q24.** L’orientation des deux diodes découle du sens du courant de charge. L’interrupteur 1 bloque les deux signes de tension et doit s’ouvrir sous courant positif. L’incompatibilité de la simulation avec le régime périodique se déduit de la moyenne négative de la tension inductive. À calendrier de commutation fixé, le bilan moyen impose d’abaisser le courant moyen indiqué par la simulation, puis d’en recalculer l’ondulation.
- **Q27 et Q30 à Q33.** La période courte donne une approximation affine par phase. L’hypothèse d’ondulations relatives faibles se contrôle ensuite pour le point de fonctionnement. Les deux bilans volt-seconde donnent un gain $\alpha/(1-\alpha)$, supérieur à un seulement au-dessus de $\alpha=1/2$. Le taux de Q33 est une demi-ondulation relative.
- **Q35, incohérence de l’énoncé.** Le PDF imprime bien $P_L=KdI^2=U_0 I$. Avec la tension nominale aux bornes de l’installation, $U_0 I$ correspond à la puissance utile. Le produit du courant par la chute $KdI$ donne la puissance perdue. Le corrigé conserve la loi de Joule, le rendement fourni et la puissance utile fixée, avec deux convertisseurs idéaux et une faible chute en ligne. Ces hypothèses conduisent à $\alpha=\sqrt{101}/(1+\sqrt{101})$.
- **Q36 à Q45.** Le choix de la traction de gauche sur droite fixe le signe de $T_y$ et du flux. Pour le calcul de puissance instantanée, on revient au déplacement réel avant de former le produit. Le flux moyen nul d’une onde stationnaire se distingue de ses zéros permanents.
- **Q49 et Q50.** La notation harmonique de la partie B est exploitée en amplitudes de crête, avec la conversion en phaseurs efficaces indiquée en Q49. Pour la ligne coupée au quart d’onde, la condition de courant nul au bout et la tension non nulle à l’entrée sont incompatibles avec une solution harmonique finie dans le modèle sans pertes.
