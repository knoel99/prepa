# X-ENS MP — Physique 2020 · Revue du corrigé

## Périmètre

Rédaction originale à partir des 37 questions de *Faisceaux gaussiens et pinces optiques*. Le fichier `data/sources/annales/x-ens_mp_physique_2020/sujet.txt` a été lu intégralement, formulaire et remarques compris. Le PDF du même dossier a servi à contrôler les figures et les formules dont la mise en page est perdue dans le texte. Les exemples publiés ont servi de modèles de présentation. Aucune copie antérieure n’a été notée et aucune appréciation n’est attribuée au jury.

Les deux versions suivent les cinq parties de l’énoncé. Toutes les questions de Q1 à Q37 sont traitées, y compris les tracés demandés en Q7, Q12 et Q13.

## Points vérifiés et décisions de rédaction

| Questions | Nature et portée du point vérifié | Traitement retenu |
|---|---|---|
| Q1 à Q5 | Le seuil entre propagation et évanescence demande un traitement séparé. | Au seuil, la solution générale est affine en $z$. La sélection de la branche sortante ou décroissante intervient après Q2. La transformée directe n’a pas de facteur $1/(2\pi)$. |
| Q7 à Q10 | Une confusion entre amplitude et intensité changerait le tracé et la nature des extrema. | Le tracé de Q7 conserve les lobes négatifs. Q8 distingue les zéros des extrema secondaires. Le capteur de Q9 mesure le carré du module dans la coupe étudiée. |
| Q11 à Q13 | Le spectre gaussien déborde mathématiquement du domaine propagatif. La nappe ne s’élargit que dans une dimension transverse. | La décroissance du spectre justifie le prolongement paraxial. L’intensité sur l’axe varie en raison inverse de la largeur et l’intégrale transverse par unité de longueur selon $y$ est conservée. |
| Q14 | La partie III ne redonne pas de longueur d’onde. | L’application numérique reprend explicitement les $600\,\mathrm{nm}$ de la partie II. Les rayons au col diffèrent d’un facteur dix et les distances de Rayleigh d’un facteur cent. |
| Q15 à Q22 | Le diamètre de la sphère et le signe de la convention temporelle affectent les résultats. | Le rayon vaut $5\times10^{-11}\,\mathrm m$. Avec $e^{-i\omega t}$, l’amortissement contribue par $-i\Gamma\omega$ au dénominateur. La pulsation propre reste bien supérieure à celles du visible. |
| Q23 et Q24 | Le champ à l’intérieur de la sphère diffère du champ incident. | L’équation de polarisation est résolue avant l’intégration sur le volume. Le moment s’annule quand la sphère a le même indice que son environnement. |
| Q25 à Q30 | Risques de signe et de facteur deux. | La symétrie annule l’impulsion diffusée. La charge négative se déplace à la vitesse $-\dot{\vec\delta}$. Le carré de l’amplitude crête vaut deux fois la moyenne du carré du champ. La longueur d’onde de (22) est celle du vide. |
| Q31 à Q33 | La stabilité exacte au centre est impossible avec une poussée non compensée. | Les deux versions distinguent le maximum d’intensité de l’équilibre en aval. Pour le profil (27) et une diffusion axiale, le critère strict de Q31 résulte du maximum de $4z/(z_R^2+z^2)$. Q32 reste qualitative. |
| Q34 à Q37 | La puissance incidente et la puissance diffusée jouent des rôles différents. | L’intégrale de l’intensité sur le plan focal donne la puissance incidente. Les ordres de force fournis par le sujet servent de référence pour la raideur, les changements de bille et les fluctuations thermiques. |

## Limites de la source et des modèles

**Figures 1 à 3.** Le texte extrait ne contient que les légendes. Le PDF local confirme la fente de largeur totale $W_0$ selon $Ox$, le rayon $R_0$ de la distribution positive et la propagation du faisceau suivant $+Oz$. Aucune grandeur n’a été mesurée sur ces dessins. Les trois graphiques des corrigés sont des tracés schématiques en coordonnées réduites, construits à partir des fonctions calculées. Les équations et les repères indiqués fixent les valeurs précises.

**Q13 — Incohérence de normalisation, sans effet sur les profils demandés.** La formule (18) imprimée donne $K(0)=\sqrt 2\,E_0$, alors que (16) impose $K(0)=E_0$. Le rapport des modules au carré élimine ce facteur constant. On rapporte donc toutes les intensités à celle du centre au col. À la distance de Rayleigh, la hauteur est divisée par $\sqrt 2$ et le rayon multiplié par $\sqrt 2$.

**Q33 à Q36 — Domaine de validité.** La focalisation à une largeur de l’ordre de $\lambda/\pi$ pousse l’approximation paraxiale à sa limite. Le profil (27) est utilisé tel qu’il est fourni pour le voisinage du foyer. Les estimations de Q36 extrapolent le modèle dipolaire, particulièrement discutable pour un rayon de $200\,\mathrm{nm}$ à la longueur d’onde de $600\,\mathrm{nm}$. La comparaison des deux forces en un point ne démontre pas à elle seule la disparition de tout équilibre.

## Contrôles numériques

Quelques valeurs intermédiaires sont conservées ici avant l’arrondi à un chiffre significatif demandé dans les solutions.

- **Q10 et Q14.** La largeur totale calculée vaut $24\,\mathrm{mm}$ avant arrondi. Les distances de Rayleigh sont proches de $5\,\mathrm{cm}$ et $5\,\mathrm m$.
- **Q15.** Avec les constantes du formulaire, la pulsation propre est proche de $4{,}49\times10^{16}\,\mathrm{rad\,s^{-1}}$. L’arrondi direct donne $4\times10^{16}\,\mathrm{rad\,s^{-1}}$.
- **Q30 et Q34.** L’intégrale du profil focal donne une aire effective $\pi W_0^2/2$. Pour $40\,\mathrm{mW}$, l’intensité maximale estimée est $7\times10^7\,\mathrm{W\,cm^{-2}}$. En prenant exactement $W_0=\lambda/\pi$, Q30 et le rappel linéarisé donnent environ $2\,\mathrm{pN}$ à $50\,\mathrm{nm}$ et une diffusion au foyer d’environ $0{,}4\,\mathrm{pN}$. L’écart d’un facteur voisin de deux avec les valeurs de Q34 est compatible avec les estimations d’ordre de grandeur. Le rapport des forces reste voisin de cinq.
- **Q35 et Q36.** Les forces de référence de l’énoncé conduisent à une raideur de $2\times10^{-5}\,\mathrm{N\,m^{-1}}$. Les facteurs multiplicatifs sont respectivement $8$ et $64$ pour la silice de rayon double, puis $7$ et $49$ pour le polystyrène. Les poussées estimées avant arrondi valent respectivement $12{,}8\,\mathrm{pN}$ et $9{,}8\,\mathrm{pN}$.
- **Q37.** L’équipartition sur une coordonnée donne une variance de $2{,}1\times10^{-16}\,\mathrm{m^2}$. Sa racine vaut environ $14{,}5\,\mathrm{nm}$ avant arrondi, bien en dessous du rayon de la bille et de la largeur au col.

## Contrôle éditorial

Chaque version comporte 37 titres de question et 37 solutions dans l’ordre de l’épreuve. Le guidé contient 60 indications graduées, des rappels de cours et des remarques de méthode. Sa longueur en caractères est environ le double de celle du brut. Le contrôle local porte sur la structure Markdown, les délimiteurs de formules, l’unicité des relations par ligne de mathématiques hors texte, le rendu KaTeX et l’absence de caractères de contrôle parasites.
