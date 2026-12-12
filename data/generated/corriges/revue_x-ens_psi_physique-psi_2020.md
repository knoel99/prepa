# X-ENS PSI — Physique PSI 2020 · Revue du corrigé

Les deux versions couvrent les 52 questions du sujet « Mesures de précision - Application à la métrologie », y compris les deux sous-questions de Q7 et de Q11. La relecture s'appuie sur `sujet.txt`, formulaire compris, et sur le `sujet.pdf` du même dossier pour les figures et les symboles perdus à l'extraction. Le dossier source contient le sujet dans ces deux formats.

## Corrections et conventions

| Questions | Nature | Vérification et traitement |
| --- | --- | --- |
| Q4 | Interprétation des variations | Le corrigé traite la déformation qui conserve $h=D$ et les variations de chaque cote à l'autre fixée. Les trois calculs conduisent à des variations absolues inférieures au nanomètre pour un écart de masse de $10\,\mathrm{\mu g}$. |
| Q7 et Q12 | Correction de pesée | La poussée vaut environ $60\,\mathrm{mg}$ en équivalent de masse pour un étalon. L'incertitude après correction dépend de la connaissance des volumes et de la masse volumique de l'air. En air commun, la correction de la différence des masses s'annule pour des étalons de même volume. L'adsorption estimée à $3\,\mathrm{\mu g}$ dépend de l'état de surface et de l'environnement. La phrase du brut initial sur le biais de poussée a été corrigée. |
| Q13 à Q20 | Signe de la tension de Hall | La charge de l'électron fixe les signes opposés des coefficients croisés de conductivité. Pour $I$ vers $+x$, on prend $V_H=V(y=L)-V(y=0)$, ce qui donne une résistance positive pour $B_0>0$. Inverser les prises inverse son signe. |
| Q23 et Q26 à Q32 | Domaine du modèle magnétique | L'ARQS magnétique conserve l'induction et néglige le courant de déplacement devant le courant libre. La formule du capteur utilise un entrefer court, un noyau linéaire et des fuites négligées. La dépendance des pertes de Foucault en $(Ni_m f)^2$ suppose une géométrie et une répartition des courants fixées. Pour l'hystérésis, la puissance combine la fréquence et l'aire de la boucle parcourue. |
| Q35 et Q36 | Formulation de l'énoncé | Le texte présente $h/e^2$ comme un écart entre paliers successifs. La figure 5 présente des écarts variables, ce que montrent les niveaux proches de $6{,}5$, $8{,}6$ et $13\,\mathrm{k\Omega}$. L'analyse dimensionnelle demandée donne l'échelle universelle $h/e^2\simeq25{,}9\,\mathrm{k\Omega}$, à laquelle les valeurs des paliers se raccordent. |
| Q43 et Q45 | Notation et extraction | À la Q43, la quantité calculée est la moyenne du carré $\langle v^2\rangle$. À la Q45, le PDF imprime la valeur absolue du retard dans l'exponentielle. Elle disparaît dans le texte extrait. La parité de l'autocorrélation stationnaire permet également de la retrouver. |
| III.2 | Renvoi à la force aléatoire | Le début de la sous-partie note la force aléatoire $\vec f_a$ alors que la partie III.1 l'introduit comme $\vec f_b$. Les calculs Q49 à Q52 utilisent la conductivité et la relation entre tension et vitesses données dans cette sous-partie. |
| Q46 et Q47 | Diagramme spectral | Le tracé demandé applique $20\log_{10}$ à la densité et présente une asymptote à $-40\,\mathrm{dB}$ par décade. À la coupure, la densité est divisée par deux, soit $-6\,\mathrm{dB}$ dans cette convention. Le guide précise le lien avec la représentation en $10\log_{10}$. |
| Q51 et Q52 | Bande passante et valeur efficace | La transformée définie dans le sujet produit une densité bilatérale. En appliquant la formule de Q52 à une largeur positive d'environ $16\,\mathrm{MHz}$, on trouve environ $6\,\mathrm{\mu V}$. Un rectangle de largeur $2f_c$, qui inclut les deux moitiés de l'axe jusqu'à la coupure, donne environ $9\,\mathrm{\mu V}$. Le guide intègre aussi le spectre lorentzien sur tout l'axe et obtient environ $11\,\mathrm{\mu V}$. Les trois calculs situent le bruit à l'ordre de $10\,\mathrm{\mu V}$. |

## Figures et limites de lecture

- **Figure 1, comparaison des étalons.** L'extraction donne la légende. Le graphe du PDF montre des écarts entre références au fil des comparaisons. Les questions de la partie I se résolvent à partir des données écrites. Le graphe compare des étalons entre eux et ne suffit pas à attribuer une dérive absolue à l'un d'eux.
- **Figures 2 à 4, sonde et circuit magnétique.** Le PDF rend lisibles les orientations et le contour moyen. La figure 2 ne fixe pas la polarité de branchement du voltmètre. La figure 4 montre un flux principalement canalisé et des lignes de fuite. La relation entre les flux dans le fer et l'entrefer est justifiée par la conservation du flux dans le modèle à fuites négligées. Le tracé ne donne pas la fraction du flux perdue.
- **Figure 5, Q33 à Q36.** Les points, les axes et les paliers sont absents du texte extrait. La lecture du PDF donne environ $1{,}4\,\mathrm{k\Omega}$ à $1\,\mathrm T$ sur la tendance initiale. Cette lecture, confrontée à la loi classique, donne environ $9\times10^{-20}\,\mathrm C$. L'écart entre les pentes classique et lue ainsi que la résolution du graphique limitent la conclusion à l'ordre de grandeur $10^{-19}\,\mathrm C$.

## Contrôles de forme

Les deux corrigés suivent la numérotation du sujet et reprennent ses titres de partie. Chaque question dispose d'une solution et le guide la précède d'une à deux indications. Le tracé demandé à la Q46 est fourni en texte avec des points de repère tirés de la formule.
