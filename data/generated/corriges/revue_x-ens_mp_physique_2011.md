# X-ENS MP — Physique 2011 · Revue du corrigé

## Périmètre

Les deux corrigés ont été rédigés à partir des six pages de la composition de physique XULC « Imagerie par résonance magnétique ». Le texte intégral de l’énoncé et le PDF du même répertoire ont été confrontés. Aucune copie IA antérieure de cette épreuve n’a été trouvée dans le dépôt. La revue porte donc sur les solutions rédigées et sur la restitution du sujet. Les gravités ci-dessous indiquent les conséquences possibles d’une erreur de lecture ou de raisonnement.

Les **36 questions** sont traitées dans les deux versions. Les titres continus et les repères d’origine se correspondent ainsi.

- Q1 à Q10 couvrent I.1 à I.10, de l’antisymétrie des courants à l’homogénéité dans l’alésage.
- Q11 à Q16 couvrent II.1 à II.6, du mouvement de l’électron aux courants d’écrantage.
- Q17 à Q25 couvrent III.1 à III.9, de l’énergie d’un dipôle à la comparaison des pulsations de Larmor et cyclotron.
- Q26 à Q36 couvrent IV.1 à IV.11, de l’équation collective au choix du délai d’écho.

## Points vérifiés et corrections retenues

| Question | Point de vigilance | Gravité en cas d’erreur | Traitement retenu |
|---|---|---|---|
| I.1 à I.3 | Confondre les transformations du courant et du champ | Majeure | Le courant est un vecteur polaire et le champ magnétique un vecteur axial. La symétrie de révolution autorise un champ radial. Le flux sur un cylindre et l’invariance axiale l’éliminent dans le modèle long. |
| I.4 à I.6 | Optimiser la puissance à courant fixé | Majeure | Éliminer la densité de courant à champ fixé. La borne de 50 kW correspond à la limite d’un alésage nul pour les données de I.6. |
| I.7 | Déduire une température stationnaire des seules pertes Joule | Majeure | Comparer les vitesses initiales d’échauffement à rayon intérieur fixé. La température finale dépend des échanges thermiques. |
| I.8 et I.9 | Confondre le pas hélicoïdal et la variation de densité des spires | Mineure | Compenser les courants axiaux par des couches aller-retour et les effets de bord par des enroulements symétriques. |
| I.10 | Déduire de la faible variation axiale une borne arbitraire sur les dérivées | Majeure | Utiliser les deux équations locales dans l’alésage. En général, le premier terme correctif est linéaire en rayon pour la composante radiale et quadratique pour la composante axiale. Le guide précise les bornes uniformes sur un segment. |
| II.1 à II.4 | Confondre une dérivée temporelle nulle et une quantité nulle | Majeure | L’équation (1) conserve une fonction de la position. Son annulation dans (2) est un postulat supplémentaire. |
| II.5 et II.6 | Choisir le mauvais mode spatial ou le mauvais signe du courant | Majeure | Écarter le mode croissant, raccorder le champ sans nappe singulière et vérifier que le courant est dirigé vers les ordonnées positives pour un champ extérieur positif suivant Oz. |
| III.1 à III.4 | Maximiser la densité en colatitude au lieu de celle par unité d’angle solide | Majeure | Comparer des angles solides identiques. Le facteur sinus intervient dans l’intégration sur la sphère. |
| III.5 et III.6 | Oublier la normalisation ou diviser par le volume de l’échantillon | Majeure | Expliciter l’indépendance des orientations dans le modèle. Le terme linéaire disparaît de la normalisation et la moyenne isotrope du carré d’une projection vaut un tiers. L’aimantation désigne le moment total. |
| III.7 à IV.4 | Inverser le sens de la précession ou ajouter la rotation d’entraînement dans le repère mobile | Majeure | Conserver la pulsation de Larmor négative avec la convention de l’énoncé. Le premier quart de tour envoie l’aimantation longitudinale vers le demi-axe positif Y. La borne par le diamètre du cercle vaut à tout instant. |
| IV.5 à IV.7 | Confondre fréquence et pulsation ou diviser à tort le flux par deux | Majeure | Utiliser la valeur absolue de la pulsation divisée par $2\pi$. Le champ de l’onde circulaire a un module constant. |
| IV.8 et IV.9 | Supposer la compensation rigoureusement exacte malgré la durée des impulsions | Majeure | Conserver les deux durées libres distinctes. Les désaccords statiques se compensent à l’ordre dominant. Le guide donne aussi la composition exacte des rotations pour chaque groupe. |
| IV.10 et IV.11 | Décaler les conditions initiales ou confondre délai de retournement et date de mesure | Majeure | Démarrer les exponentielles à la coupure de la première impulsion. L’écho est mesuré au double du délai choisi. |
| Guide, I.7 et IV.9 | Indices accentués en mode mathématique | Mineure | Passer les deux indices en mode texte et vérifier toutes les formules avec KaTeX en mode strict. |

## Contrôles des calculs

Les calculs ont été refaits avec les constantes de la première page, en arrondissant seulement les résultats finaux à un chiffre significatif.

- **Bobine et matériau.** La puissance minimale théorique est de $5\times10^4\,\mathrm W$ pour le champ de $1{,}3\,\mathrm T$. La longueur de pénétration vaut $5\times10^{-8}\,\mathrm m$.
- **Polarisation.** Pour le champ de $1{,}5\,\mathrm T$ et une température de $300\,\mathrm K$, l’énergie extrême en valeur absolue vaut $2\times10^{-26}\,\mathrm J$. Son rapport à l’énergie thermique vaut $5\times10^{-6}$.
- **Rotations.** Les pulsations algébriques de Larmor et cyclotron valent respectivement $-4\times10^8\,\mathrm{rad\,s^{-1}}$ et $-10^8\,\mathrm{rad\,s^{-1}}$. Le rapport calculé avant arrondi est voisin de 3.
- **Excitation.** La fréquence vaut environ $6\times10^7\,\mathrm{Hz}$ et la norme du vecteur de Poynting de l’onde plane vaut $2\times10^5\,\mathrm{W\,m^{-2}}$. Le quart de tour dure environ $2\times10^{-4}\,\mathrm s$.
- **Écho.** La composition des rotations a été contrôlée à désaccord nul et pour deux petits désaccords opposés. L’écho pointe exactement vers $-Y$ à résonance. Hors résonance, les écarts à cette direction sont du premier ordre en $|\delta\omega|/\omega_1$ au plus. Le délai proposé est de 50 ms pour une lecture à 100 ms.

## Incertitudes et limites de la source

**Figure 1, page 3.** Le fichier texte conserve la légende, mais perd le dessin. Le PDF local montre des lignes traversant la boule au-dessus de la température critique et la contournant en dessous. La figure est qualitative. Le profil exponentiel est déduit de l’équation (2) dans le demi-espace et des conditions aux limites. Aucune valeur n’est lue sur le dessin.

**Symboles et tracés.** Le PDF permet de rétablir les opérateurs du formulaire, la constante de Planck réduite, les signes de comparaison, le repère tournant $R'$ et les indices des temps de relaxation. Les croquis de I.9, IV.4 et IV.10 ont été construits à partir des solutions. Ils donnent les allures, sans échelle graphique imposée.

**Hypothèses de mesure.** Le sujet ne spécifie ni distribution des désaccords ni modèle de bruit. IV.8 décrit le déphasage sans lui attribuer une loi de décroissance universelle. En IV.11, le choix $2T_E=T_2$ maximise la sensibilité de l’amplitude à bruit absolu constant et amplitude initiale connue. Avec une amplitude inconnue, plusieurs délais permettent d’identifier la pente logarithmique.

## Contrôle de forme

Chaque corrigé contient 36 solutions et trois croquis en texte. Le guide comporte 53 indications, à raison d’une à trois par question. Les 91 formules en bloc du brut et les 113 du guide comportent chacune une seule relation. Le rendu local reconnaît les 36 solutions repliables du guide et toutes les indications.
