# Revue — X-ENS PC — Physique B 2021

## Sources et périmètre

Le texte intégral de « Mécanique de la cellule » a été lu. Le PDF du sujet présent dans le dépôt a permis de vérifier la géométrie du montage AFM et de lire les tracés des figures 1, 10 et 11, absents de l'extraction texte. La relecture a porté sur les 48 questions du brouillon brut et sur les enrichissements du guidé. Aucun rapport de jury de cette épreuve ne figure à côté du sujet dans le dépôt.

## Ambiguïtés de l'énoncé

| Questions | Point de contrôle | Traitement retenu |
| --- | --- | --- |
| Q1 à Q3 | Le formulaire imprime $\mathrm{Pa\,s^{-1}}$ pour la viscosité dynamique. Q2 invite à conserver l'inertie locale en comparant la durée de son transitoire à des temps expérimentaux bien plus longs. | L'unité cohérente avec Navier–Stokes et le rapport $\eta_c/\rho_c$ est $\mathrm{Pa\,s}$. L'équilibre entre inertie locale et viscosité fixe un transitoire de l'ordre de $10^{-7}\,\mathrm s$. Il conduit à l'équation de diffusion demandée en Q3. À l'échelle des mesures, le rapport de l'inertie locale à la viscosité est au plus de l'ordre de $10^{-4}$. |
| Q4, Q9 à Q12 | Le symbole $\ell$ représente le trajet caractéristique entre deux chocs en II.A et la valeur quadratique moyenne d'une composante du pas en II.B. Le texte emploie aussi deux formulations différentes sur le statut du point d'arrivée. | La moyenne de Q10 porte sur les marches à $N$ pas partant de $A$, avec une arrivée aléatoire. L'annulation du produit croisé mobilise l'isotropie du pas suivant à position précédente fixée. La distance quadratique moyenne donne une échelle d'étalement. Les facteurs numériques de Q12 sont comparés avec les conventions de longueur explicitées. |
| Q18 | Le déplacement quadratique moyen est annoncé en pixels, unité de longueur. | La lecture principale traite $0{,}2$ pixel comme la racine du déplacement quadratique moyen et donne $D\simeq1{,}5\times10^{-16}\,\mathrm{m^2\,s^{-1}}$ et $\eta_c\simeq1{,}5\,\mathrm{Pa\,s}$. Si le nombre correspond au carré moyen en pixels carrés, on obtient $D\simeq7{,}5\times10^{-16}\,\mathrm{m^2\,s^{-1}}$ et $\eta_c\simeq0{,}31\,\mathrm{Pa\,s}$. |
| Q20 | La formule de confinement contient un facteur libre $\alpha$ et réutilise la notation $D$. | La pente initiale vaut $4\alpha D$. L'identification de $D$ au coefficient libre de Q17, avec l'exponentielle indiquée, impose $\alpha=1$. Le plateau fournit une échelle de confinement. |
| Q31 | Le sujet identifie la force moyenne à la valeur de la loi quadratique à l'indentation moyenne. | L'identification vaut au premier ordre de la linéarisation, le décalage de la moyenne exacte étant du second ordre en amplitude. |
| Q34 | Le sujet annonce une amplitude d'oscillation de $50\,\mathrm{nm}$. Les demi-amplitudes horizontales des ellipses tracées sont plus faibles et varient avec la fréquence. | Les lectures des amplitudes d'indentation utilisent les extrêmes horizontaux propres à chaque boucle. La valeur annoncée n'est pas utilisée pour normaliser les ouvertures des ellipses. |

## Figures et précision de lecture

| Questions | Figure | Lecture et limite |
| --- | --- | --- |
| Q28 | Figure 9, page 13 | La légende fixe l'axe vertical positif vers le bas. Le schéma et les positions données permettent d'écrire la flexion comme la différence entre le déplacement imposé et celui de la pointe. |
| Q29 | Figure 10, page 13, à gauche | Les deux forces sont lues au repère explicitement marqué $1\,\mu\mathrm m$, vers $0{,}9$ et $0{,}4\,\mathrm{nN}$. Les modules qui en résultent sont des estimations. Le dernier repère, marqué $2\,\mu\mathrm m$, présente le même espacement graphique que l'intervalle $0{,}5$ à $1\,\mu\mathrm m$. Aucune interpolation sur ce dernier intervalle n'est utilisée. |
| Q30 | Figure 10, page 13, à droite | Le retrait se fait à force plus faible et passe brièvement en force négative. Une boucle à une seule vitesse ne permet pas d'attribuer quantitativement le travail dissipé à la viscosité ou à l'adhésion. |
| Q34 et Q48 | Figure 1, page 2, et figure 11, page 14 | La figure 1 montre l'effet séparé du déphasage et du rapport des amplitudes. La figure 11 permet de lire les quatre fréquences de $0{,}1$ à $100\,\mathrm{Hz}$, le redressement des ellipses et l'évolution de leur ouverture. Les intersections et extrêmes donnent des valeurs approchées. Le test par la phase élimine le facteur géométrique de l'indentation. L'augmentation des modules déduite de $Z$ suppose, elle, une géométrie et une indentation moyenne comparables. |

## Vérifications des solutions

- Q14 à Q16. L'équation de Langevin a été intégrée depuis l'origine. La loi linéaire du déplacement quadratique moyen est son asymptote aux temps longs.
- Q25 à Q27. La force tangente est donnée avec son signe puis en norme. Le couple appliqué et le couple de rappel ont des signes opposés.
- Q33, Q34 et Q48. La pente de la corde des extrêmes horizontaux et la demi-largeur verticale centrale normalisée isolent les composantes en phase et en quadrature. Le rapport des tangentes du déphasage entre les fréquences extrêmes est de l'ordre de trois sur le graphe et de mille dans Kelvin-Voigt à paramètres constants.
- Q38 à Q42. Le travail sur le quart de période demandé est négatif pour la composante élastique. Son opposé donne l'énergie maximale stockée. Le travail net sur une période est la perte par cycle dans le modèle passif étudié.
- Q43 à Q47. Le montage en parallèle impose une déformation commune et l'addition des contraintes. Le temps de fluage est $\eta/E$, et le croisement des parties réelle et imaginaire a lieu à la pulsation inverse.

Les 48 questions ont une solution dans les deux versions. Les lectures graphiques sont renseignées avec la précision permise par le PDF.
