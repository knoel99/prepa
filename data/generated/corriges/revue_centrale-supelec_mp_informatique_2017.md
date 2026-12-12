# Revue du corrigé

Les 32 questions sont traitées dans l'ordre du sujet : 10 en partie I, 10 en partie II, 5 en partie III et 7 en partie IV. Aucun rapport de jury ni aucune copie antérieure n'ont été fournis.

## Lisibilité de la source

- **I.B, figure 2.** Les pointes de flèche ne sont pas reproduites dans le texte extrait. Les deux étiquettes $a$ sont placées sur les liaisons entre les deux états ; le déterminisme et la complétude imposent une transition dans chaque sens.
- **I.C, figure 3.** La disposition des états et des étiquettes subsiste, mais pas le tracé des flèches. Seules les transitions utiles à $ada$ ont été utilisées. Les boucles $a$ en $2$ et $3$ fixent le sens des autres liaisons horizontales portant $a$. Sur la liaison supérieure, l'étiquette groupée $b,d$ part de $2$ puisque $1$ a déjà sa boucle $b$ ; la liaison verticale droite portant $d$ part donc de $3$. Il n'est pas nécessaire de reconstituer les diagonales.
- **Autres figures.** La fonction `f0` spécifie entièrement $M_0$. Les arcs de $G_0$ sont donnés en toutes lettres et sous forme de vecteur. La convention de la file circulaire est explicitée par le texte. En III.A, la table fournie représente toutes les transitions de la machine demandée.

## Points de contrôle

- **I.G.3 :** la table comporte les huit parties, même inaccessibles depuis l'ensemble entier. L'expression régulière exige une lettre après le premier $1$.
- **II.E à II.G :** les sommets sources sont distingués des sommets inaccessibles, dans la preuve comme dans les sentinelles Caml. La remontée des prédécesseurs restitue les lettres dans le sens direct.
- **III.C à III.E :** la dernière colonne n'est pas le puits. La transition supplémentaire nécessaire pour en sortir justifie la différence entre les longueurs $m$ et $m+1$.
- **IV.C à IV.F :** aucun choix particulier de la bijection de codage n'est supposé. Le parcours est effectué dans le graphe retourné et démarre de tous les singletons.

## Compteurs

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
