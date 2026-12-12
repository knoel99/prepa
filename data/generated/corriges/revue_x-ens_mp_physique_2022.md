# X-ENS MP — Physique 2022 · Revue du corrigé

## Périmètre

Les deux versions répondent aux 45 questions de **Flexion et flambage de systèmes mécaniques**, dans l’ordre des trois parties. La rédaction s’appuie sur l’intégralité de l’énoncé local, complétée par la lecture des figures du PDF du même dossier. Les deux exemples publiés ont servi de modèles de présentation. Il s’agit d’une rédaction originale, sans copie antérieure à noter ni rapport de jury utilisé.

## Point de fond — géométrie de la chaîne

**Q19 à Q25 · Incidence majeure sur le coefficient du seuil.** Le texte fixe l’angle entre deux liaisons successives. Pour une chaîne ouverte, il faut encore donner l’angle de la première liaison. Les deux flèches de la figure 4 indiquent des inclinaisons $\alpha$ et $2\alpha$ par rapport à la verticale. Le centre $A$ est pourtant dessiné à la hauteur de $O$. Une construction circulaire exacte avec $AO$ horizontal imposerait une première inclinaison de $\alpha/2$. Les deux lectures ne sont pas simultanément réalisables pour un angle non nul.

Les solutions suivent en priorité les angles fléchés. Elles donnent aussi l’effet de l’autre convention. Pour vérifier le calcul, on note $\beta_j$ l’inclinaison de la liaison et $\varphi_j$ la rotation absolue de la bille supérieure. La condition de roulement des deux billes au contact donne

$$\varphi_j+\varphi_{j-1}=2\beta_j.$$

L’angle à insérer dans l’énergie de Q8 est mesuré depuis la bille inférieure. Avec $\eta_j=\beta_j-\varphi_{j-1}$, deux angles relatifs consécutifs ont pour somme $\alpha$. Le tableau compare les deux constructions en conservant la même approximation intégrale pour le poids.

| Construction | Angles relatifs successifs | Énergie magnétique au second ordre | Seuil continu pour $S\simeq100$ |
|---|---|---|---|
| Première liaison à $\alpha$ | $\alpha$, puis $0$, en alternance | $K\lceil N/2\rceil\alpha^2/2$ | $(6S)^{1/3}\simeq8{,}4$ |
| Tangente verticale en $O$ | $\alpha/2$ à chaque contact | $NK\alpha^2/8$ | $(3S)^{1/3}\simeq6{,}7$ |

Attribuer à tous les contacts la rotation relative du premier conduit à un seuil voisin de onze billes. Ce calcul, évoqué en Q25 pour distinguer les hypothèses, ne vérifie pas la récurrence de roulement. Aucune de ces estimations n’est présentée comme une mesure expérimentale ou comme une réponse du jury.

**Q23 à Q25 · Incidence de l’approximation (8).** Pour les angles fléchés, le coefficient discret de la perte d’altitude se contrôle en inversant les deux sommations,

$$\sum_{j=1}^N(N-j+1)j^2=\frac{N(N+1)^2(N+2)}{12}.$$

Le terme dominant est $N^4/12$. Pour $S=100$, la comparaison discrète donne sept billes mobiles stables et une perte de stabilité à huit. Le calcul intégral demandé donne une échelle d’environ huit. La bille (0) est exclue de ces effectifs.

## Lectures graphiques et limites

| Repère | Donnée vérifiée dans le PDF local | Limite et traitement |
|---|---|---|
| Q1 à Q8, figures 2 et 3 | La rotation positive va de $+z$ vers $-y$. | Les flèches sont mal restituées dans le texte. La base polaire a été explicitée avant les produits scalaires. |
| Q28 à Q35, figure 7 | Pour $\theta>0$, le centre de courbure est à gauche et la fibre de cote $h>0$ est extérieure. | Le signe du déplacement a été vérifié sur la figure. La fibre neutre garde sa longueur. |
| Q33, figure 8, page 9/11 | La photo manque dans le texte. La longueur libre, suivie le long de la bande, paraît voisine des deux tiers de la longueur d’une feuille A4. | Pas d’échelle indépendante. La perspective et la prise entre les doigts limitent la lecture. Le grammage de $80\ \mathrm{g\,m^{-2}}$ est une hypothèse de papier courant. Seul l’ordre de grandeur de $Y$ est significatif. |
| Q45, figure 10, page 11/11 | Le graphe manque dans le texte. On lit douze intervalles entre treize crêtes d’environ $-3{,}9$ à $+3{,}9\ \mathrm{ms}$. | La période est voisine de $0{,}65\ \mathrm{ms}$. La valeur de $Y$ a été calculée avec cette période avant arrondi de la fréquence. |

Les croquis demandés en Q1, Q12 et Q39 sont des représentations qualitatives en texte. Les équations, le tableau de variations et les directions des nœuds permettent de refaire les tracés sans mesurer ces croquis.

## Autres vérifications physiques

- **Q8 à Q16.** Le produit scalaire contient une contribution transverse positive. La soustraction de la valeur au sommet donne $K\simeq9{,}8\times10^{-2}\ \mathrm J$. Avec la masse fournie, le calcul direct donne $S\simeq75$, compatible avec l’échelle $10^2$ indiquée en Q15. La fréquence de $37\ \mathrm{Hz}$ utilise cette dernière estimation. Au seuil $S=1$, la forme exacte du potentiel établit l’instabilité malgré l’annulation de la dérivée seconde.
- **Q28 à Q38.** L’intégration sur l’épaisseur donne une rigidité proportionnelle à $be^3$. La masse est proportionnelle à $be$, ce qui explique l’élimination de la largeur. L’analyse dimensionnelle laisse une fonction inconnue. La division des deux énergies cinétiques donne un rapport en $(e/L)^2$. Le changement de signe de la raideur transforme la pulsation en taux de croissance.
- **Q39 à Q45.** Le premier harmonique déplace le contour sans changer sa courbure au premier ordre. Le premier mode de flexion est donc $k=2$. L’inversion de la pulsation donne environ $87\ \mathrm{GPa}$. La surestimation attendue est conditionnée par l’effet raidisseur du fond. Le seul enregistrement sonore ne permet pas de quantifier les écarts de forme, d’épaisseur et d’inertie du verre réel.

## Contrôle éditorial

Chaque version contient une présentation, les solutions Q1 à Q45 et un bilan. Le guidé propose 65 indications, des rappels de cours et des encadrés de méthode et de pièges. Les formules des deux versions ont été contrôlées avec KaTeX, avec une relation par ligne de mathématiques affichées.
