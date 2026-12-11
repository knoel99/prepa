# X-ENS PSI — Modélisation 2009 · Revue

## Sources et couverture

Le fichier `sujet.txt` a été lu intégralement. Il contient une mention de provenance et aucun énoncé exploitable. La rédaction et la relecture s'appuient sur les 24 pages de `sujet.pdf` présentes dans le même dossier, de la couverture à la table des transformées de Laplace. Les deux versions traitent Q1, posée dans l'introduction, puis Q2 à Q50 dans les quatre parties du sujet. La relecture est interne et s'appuie directement sur l'énoncé.

## Figures et lectures graphiques

| Repère | Lecture retenue | Limite |
| --- | --- | --- |
| Q11, figures 9 et 11 | Départ durable de la montée vers $3$ à $4\,\mathrm s$. À $0{,}60\,\mathrm m$ de la résistance, cela donne une vitesse de l'ordre de $0{,}18\,\mathrm{m\,s^{-1}}$. | Le bruit près de l'origine et le seuil de lecture empêchent de fixer un temps de transport précis. |
| Q13, Q14 et Q17, figures 9 et 11 | Plateau voisin de $40\,^\circ\mathrm C$. Les ordonnées $11{,}2$ et $16\,^\circ\mathrm C$ donnent des abscisses proches de $6{,}7$ et $7{,}8\,\mathrm s$. | Le calcul de $T_B$ amplifie l'incertitude sur l'écart entre les deux abscisses. Les paramètres de Broïda issus de l'échelon restent des estimations graphiques. |
| Q26 à Q29, figures 13 et 14 | Pour le calcul de Strejc, $t_U$ et $t_A$ sont repris des valeurs données dans la question. Le zoom de la figure 14 permet de comparer les départs. | Les courbes se superposent par endroits. La comparaison du transitoire est qualitative. |
| Q37, Q40 et Q43, figure 19 | La phase fixe les abscisses de Q37 et Q40, puis le module est lu aux mêmes abscisses. La coupure de Q43 est donnée analytiquement et située vers $0{,}17\,\mathrm{rad\,s^{-1}}$ sur le tracé. | L'épaisseur des courbes et l'échelle logarithmique justifient les arrondis de $C_0$ et de $T_I$. |
| Q45, figure 20 | Phase voisine de $-60^\circ$ à $0\,\mathrm{dB}$, soit une marge d'environ $120^\circ$. | La valeur est une lecture du diagramme de Black. Le critère de $45^\circ$ est vérifié avec une marge suffisante pour que l'incertitude de lecture ne change pas la conclusion. |
| Q8 et Q49–Q50, figures 8 et 21 | Le chemin dans le thermocouple et les connexions des quatre amplificateurs opérationnels sont lisibles sur le PDF. | Les repères des condensateurs du dessin et ceux du texte de Q50 divergent. Le tableau suivant indique les repères utilisés. |

Sur les figures 4, 10 et 15, certains libellés sur fond sombre ont un contraste faible. Les paragraphes qui accompagnent les schémas explicitent la démarche de modélisation. Les tracés demandés en Q42 et Q46 sont donnés dans des schémas textuels intégrés aux réponses.

## Ambiguïtés contrôlées

| Question | Point vérifié | Traitement dans le corrigé |
| --- | --- | --- |
| Q6–Q8 | En thermoélectricité, le courant d'une nature peut être entraîné par la force de l'autre nature. | Q6 établit une condition sur les deux forces prises ensemble. Q7 utilise le cas de courant électrique nul pour identifier le coefficient croisé. Q8 suit le chemin de N à M afin de respecter le signe de la f.é.m. |
| Q23–Q27 | Le texte annonce un point d'inflexion. Pour $n=1$, la réponse active est concave dès le départ. | Le changement de signe de la dérivée seconde est démontré pour $n\geq 2$. Pour $n=1$, le tableau est calculé avec la tangente au départ à droite. |
| Q31 | L'énoncé nomme $c_v$ « capacité thermique volumique » et demande une expression faisant aussi intervenir $\rho$. | Le bilan est formulé avec une capacité par unité de volume. Il donne $a=\lambda/c_v$ au sens littéral. La forme $a=\lambda/(\rho c_v)$ correspond à une capacité massique. Le modèle demandé est diffusif, conformément à l'équation imposée. |
| Q35 | « Au mieux » ne fixe pas de critère d'erreur général. Le produit infini est fourni juste avant la question. | La réponse principale conserve les deux premiers pôles du produit, ceux qui agissent aux plus basses pulsations. Le guidé précise le résultat qu'on obtiendrait avec un critère de raccord du développement limité. |
| Q41 | L'ouverture accidentelle peut désigner la boucle de régulation ou la contre-réaction locale de l'amplificateur. | La réponse précise dans quel cas un écart constant produit une rampe jusqu'à saturation et dans quel cas le composant saturerait directement. |
| Q50 | Le texte cite $C_1$ et $C_2$. La figure repère $C_2$ en contre-réaction d'AO2 et $C_3$ en série à l'entrée d'AO3. | Les deux condensateurs sont nommés par fonction. $C_{\mathrm I}$ désigne celui de l'intégrateur et $C_{\mathrm D}$ celui du dérivateur. Les transferts suivent le dessin. |

Les applications numériques de Broïda, de Strejc et des correcteurs ont été recalculées à partir des expressions littérales. Les deux versions ont les mêmes résultats et le guidé donne au moins une indication avant chacune des 50 solutions.
