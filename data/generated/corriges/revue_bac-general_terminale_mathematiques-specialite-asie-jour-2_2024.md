# Bac général Terminale — Mathématiques (spécialité) — Asie jour 2 2024 · Revue du corrigé

## Verdict

Les deux corrigés traitent les quatre exercices du sujet 24-MATJ2JA1. Les 31 questions numérotées et leurs sous-questions représentent 35 réponses distinctes. Les repères reprennent la numérotation de chaque partie de l’énoncé. Les sous-questions des Q4 et Q5 de l’exercice 2 et de la Q2 de l’exercice 4, partie C, conservent leurs lettres sous le numéro commun.

## Vérifications mathématiques

- **Exercice 1.** Le minimum de $f'$ vaut bien $\ln 2$. Le minimum de $g$ justifie la comparaison entre les deux premiers termes de la suite. L’hérédité utilise la croissance de $f$, et l’encadrement place la limite dans le domaine où l’équation de point fixe a été résolue.
- **Exercice 2.** Les poids des branches issues d’un même nœud totalisent $1$. La récurrence sur $g_n$ et son terme général concordent avec $g_2=0{,}45$. Le calcul exact des écarts à $0{,}4$ aux rangs $7$ et $8$ confirme le premier rang au seuil de $0{,}001$. La fonction Python a été exécutée sur six valeurs de `e`, dont $0{,}001$ et $0{,}1$, qui donnent respectivement les rangs $8$ et $1$.
- **Exercice 3.** Les verdicts sont, dans l’ordre, vrai, faux, vrai et vrai. La fraction est traitée par encadrement, le nombre de codes a été recalculé par complémentaire et l’équation différentielle a été vérifiée par substitution.
- **Exercice 4.** Les coordonnées du projeté et du pied de la hauteur ont été contrôlées par substitution et produits scalaires. Le quotient des carrés des hauteurs vaut $\frac19$, ce qui confirme le rapport des aires $\frac13$ et sa valeur commune avec le cosinus.

## Limites de l’extraction texte

- **Exercice 2, Q2 et Q4a (pages 3 et 4).** `sujet.txt` omet les deux arbres. Les branches sont visibles dans le PDF local, et leurs poids se déduisent des probabilités énoncées et de leurs complémentaires. Les corrigés reproduisent les arbres pondérés en texte.
- **Exercice 2, Q9 (page 4).** L’extraction conserve la consigne et omet le programme. Le PDF local donne la signature `seuil(e)`, les valeurs initiales et le retour. La ligne 5 imprimée juxtapose `0.5` et `g`. Les deux corrigés écrivent explicitement la multiplication `0.5 * g`, conformément à la récurrence et à la syntaxe de Python.
- **Exercice 3, Q2 (page 5).** L’extraction omet la courbe de $h'$. Le texte seul permet de donner le critère de convexité, tandis que la comparaison des ordonnées exige le graphique. Le PDF local montre que $h'(1)>h'(3)$, ce qui établit que l’affirmation est fausse.
- **Exercice 4 (page 6).** Le schéma est absent du texte et la mise en page de certaines formules est fragmentée. La page PDF confirme les deux premières composantes négatives de $\overrightarrow{HC}$ et la fraction $\frac{17}{2}$ sous la racine dans la donnée de $HC'$. Les preuves utilisent les coordonnées, l’équation du plan et les orthogonalités.

## Vérifications de forme

Les deux versions ont les mêmes 31 solutions. Le guidé propose entre une et trois indications par question et contient environ deux fois autant de mots que le brut. Les titres, la signature, l’encodage UTF-8 et les blocs de formules ont été vérifiés.
