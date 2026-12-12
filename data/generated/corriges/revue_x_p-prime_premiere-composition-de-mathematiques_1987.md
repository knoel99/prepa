# X P prime — Première composition de mathématiques 1987 · Revue

## Sources et couverture

Le texte extrait a été lu en entier, puis comparé aux quatre pages de l'épreuve reproduites en deux doubles pages dans le fac-similé local. La rédaction part de l'énoncé. Les deux versions couvrent les 27 sous-questions dans l'ordre. Les repères Q1 à Q27 accompagnent la numérotation imprimée dans chaque solution. [Extraction texte](../../../../sources/annales/x_p-prime_premiere-composition-de-mathematiques_1987/sujet.txt) · [Fac-similé local](../../../../sources/annales/x_p-prime_premiere-composition-de-mathematiques_1987/sujet.pdf)

## Passages rétablis et portée des tracés

| Repère | Lecture ou précision retenue |
| --- | --- |
| I.1 et I.2.c, Q1–Q3 et Q6 | Le fac-similé confirme que l'identité définissant $A$ porte sur $f'''$ avec $f\in\mathcal C_3$. L'intégrale contre $B$ porte sur $f''$ avec $f\in\mathcal C_2$. |
| II.1.a, Q8 | L'identité, absente de l'extraction, relie $Tf'(a)$ à la différence $f(a+T)-f(a)$ et à une intégrale contre $f''(a+t)$ sur $[0,T]$, précédée du signe plus. |
| II.4.b–c, Q16–Q17 | Le fac-similé confirme que la pente imposée est $\theta'(0)=2$. Le lissage demandé conserve exactement la norme $2$ de la dérivée seconde. |
| III.2.a, Q23 | Le fac-similé restitue le terme $T^2f''(a)$, la différence seconde centrée et l'intégrale contre $f'''(a+t)$. |
| III.3.c, Q27 | L'intégrale suggérée porte sur $24+f'''(a_n+t)$, entre $-1/2+\alpha$ et $1/2-\alpha$. Les points $a_n$ sont choisis pour faire tendre $f'(a_n)$ vers $3$, après un changement global de signe si nécessaire. |

En I.1.c, I.2.b et II.4.b, l'énoncé demande de construire des graphes. Chaque corrigé donne un croquis textuel schématique et les formules qui déterminent exactement les branches, les raccords et les points remarquables. Les croquis sont à échelle indicative. Aucun résultat des solutions ne dépend d'une lecture d'image ou de l'estimation d'une coordonnée.

## Points de vigilance

- **II.3.a, Q13 — Oubli d'hypothèse confirmé.** Le quantificateur imprimé inclut les fonctions constantes. Toute dilatation et multiplication d'une constante donne une constante, ce qui rend impossible la normalisation de la dérivée seconde. Les deux versions donnent la construction pour les fonctions non constantes et traitent explicitement le cas dégénéré.
- **I.2.d, II.2.a et III.1.a, Q7, Q10 et Q19 — Unicité ponctuelle.** Les tests localisés déterminent le noyau sur les intervalles de continuité. Les valeurs isolées restent libres dans la classe par morceaux, sous réserve que les modifications préservent l'hypothèse de régularité. Pour $K_1$, la continuité sélectionne un représentant unique.
- **III.3.b, Q26 — Domaine de la dérivée troisième.** L'intervalle imprimé est fermé. Dans la classe $\mathcal E_3$, la dérivée troisième peut manquer à un raccord, notamment aux extrémités du segment pour l'extrémale de Q22. La conclusion de constance s'entend aux points où la dérivée est définie. La variation de $f''$ se calcule sur tout le segment grâce à sa continuité.

## Vérifications mathématiques

- **Partie I.** Les tests trigonométriques, la moyenne et le reste de Taylor donnent les mêmes coefficients et le même noyau. La convergence aux raccords est démontrée à partir d'une somme trigonométrique finie et du contrôle d'une intégrale oscillante. Les deux contributions en zéro dans l'intégration par parties de Q6 ont été vérifiées séparément.
- **Partie II.** Les masses des noyaux ont été recalculées sur chaque demi-segment. Le minimum en $T$ et le changement d'échelle donnent la borne normalisée $2$. La moyenne mobile atteint exactement la norme de dérivée seconde demandée parce que son segment de moyennage peut rester dans un seul morceau affine de $\theta'$. La renormalisation des approximantes établit l'optimalité à normes fixées.
- **Partie III.** La parité des noyaux, les minima en $T$ et les applications numériques $3$ et $12$ ont été vérifiés. La cubique de Q22 se raccorde à l'ordre deux et réalise ces deux valeurs. La preuve finale contrôle le déficit pondéré sur un segment intérieur, puis fait tendre sa distance aux bords vers zéro après la limite le long de la suite.

## Contrôles éditoriaux

Les deux versions suivent le gabarit à questions et reprennent les trois graphes demandés. Le guidé contient des rappels dans chaque partie et au moins une indication avant chacune des 27 solutions. Les calculs en bloc sont découpés par relation. Les optimisations sont menées avec des normes strictement positives et les cas de norme nulle sont traités à part.
