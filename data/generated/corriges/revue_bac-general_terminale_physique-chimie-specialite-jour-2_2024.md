# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2024 · Revue

## Périmètre

Les corrigés sont rédigés à partir des onze pages de `sujet.txt`, annexe comprise, pour l’épreuve 24-PYCJ2ME1 du 20 juin 2024. Les figures et le code ont été vérifiés dans le `sujet.pdf` du même dossier. La revue porte sur les deux versions nouvellement rédigées et sur leurs réponses aux 32 questions, soit 16, 8 et 8 questions dans l’ordre du sujet.

## Limites de la transcription et vérifications

| Passage | Limite de `sujet.txt` | Réponse déductible et contrôle dans le PDF |
| --- | --- | --- |
| Exercice 1, Q1 à Q5, figure 1, p. 2 | Les axes et les flèches ont disparu de la transcription. Certaines formules contiennent des glyphes altérés. | Les conditions initiales et la hauteur du panier se déduisent du texte. La figure confirme l’orientation des axes, l’origine sous le point de lâcher et la position de $C$. |
| Exercice 1, Q7 et Q8, figures 2-a et 2-b, p. 3 | Les courbes et les graduations sont absentes. | La formule de Q5 permet de calculer la vitesse pour chaque angle admissible et d’expliquer l’asymptote en $90^\circ$. La figure 2-b permet la lecture demandée, environ $55^\circ$ et $5{,}32\,\mathrm{m\,s^{-1}}$. La minimisation numérique avec les données du texte donne environ $55{,}3^\circ$ et $5{,}318\,\mathrm{m\,s^{-1}}$. |
| Exercice 1, Q9 et Q10, figure 3, p. 4 | Les choix de Q9 sont présents. Le code, notamment les lignes 89 à 92, est absent. | Le choix `max(y) < Ha` se déduit des propositions et de la comparaison des hauteurs. La figure confirme le rôle du booléen, la comparaison au rayon et la distance calculée entre le centre du ballon et le bord avant. |
| Exercice 1, Q12 à Q15, figure 4, p. 5 | Les axes et la légende sont présents, mais les points des trois séries sont absents. | Le texte permet de prévoir comment chaque énergie évolue, et Q13 donne l’ordre de grandeur de la perte utilisé en Q15. Le PDF permet d’associer les courbes 1, 2 et 3 aux énergies mécanique, potentielle et cinétique et de relever les paliers d’environ $6{,}1\,\mathrm J$ et $3{,}6\,\mathrm J$. |
| Exercice 1, Q16, figure 5, p. 6 | La valeur du seuil de danger manque. | Le texte permet de calculer le niveau minimal au banc, environ $109\,\mathrm{dB}$, à partir du niveau nécessaire à $20\,\mathrm m$. La décision demandée s’appuie sur le seuil de danger de $90\,\mathrm{dB}$ indiqué dans la figure. |
| Exercice 2, Q2 à Q5, p. 7 et 8 | Les liaisons des formules topologiques et les symboles des pictogrammes sont perdus. Les noms, les fragments écrits et le tableau de solubilité restent lisibles. | Le carboxyle désigne A. Le PDF confirme les structures de A, B et C et la substitution du chlore par le groupe méthoxy. Les libellés des pictogrammes et les solubilités du dichlorométhane permettent de justifier les protections et le choix du solvant. |
| Exercice 3, Q3 et Q4, figure 1 de l’annexe, p. 11 | La polarité et les légendes subsistent sous forme de texte. Les connexions et le séparateur sont difficiles à lire dans cette forme. | Les sens de circulation se déduisent des pôles et des demi-équations. Le PDF confirme le soufre à gauche au pôle positif, le lithium à droite au pôle négatif et les emplacements des flèches décrites dans les corrigés. |

## Points d’attention scientifique

- **Exercice 1, Q6 à Q11.** La vitesse du lancer-franc est calculée à l’angle demandé de $49{,}5^\circ$, pour lequel elle vaut environ $7{,}282\,\mathrm{m\,s^{-1}}$ avant arrondi. L’angle qui minimise la vitesse dans la première modélisation et celui qui fixe le seuil géométrique de $45^\circ$ dans la seconde répondent à deux critères distincts.
- **Exercice 1, Q9 et Q10.** Les comparaisons du programme sont strictes et portent sur des positions discrètes. Si $C$ est inclus dans la liste des points, un maximum égal à $H_a$ échappe au test de Q9. À Q10, une tangence exacte ainsi qu’une collision entre deux points échantillonnés peuvent échapper à la détection. Le début du programme, qui construit les listes, est absent de l’énoncé. Les solutions restituent le fonctionnement de l’extrait et le guide précise ces limites.
- **Exercice 1, Q13 à Q16.** La différence des deux paliers confirme la perte de $2{,}5\,\mathrm J$ à la précision du graphique. Le bilan énergétique donne $2{,}9\,\mathrm{m\,s^{-1}}$ pour le dribble. En acoustique, les $109\,\mathrm{dB}$ constituent une borne inférieure issue du critère d’audibilité à $20\,\mathrm m$.
- **Exercice 2, Q6 à Q8.** L’équation du lavage est équilibrée avec deux molécules d’eau produites. Le chlorure de cinnamoyle est limitant et mène, sous l’hypothèse de synthèse totale, à un volume de lavage de $0{,}10\,\mathrm L$. La masse théorique de $8{,}08\,\mathrm g$ conduit à un rendement d’environ $77\,\%$ avec le produit supposé pur.
- **Exercice 3, Q2 à Q8.** La production de dihydrogène, le sens des demi-équations, la neutralité du précipité et les conversions de charge ont été contrôlés. Les durées par gramme de $0{,}55\,\mathrm h$ et $3{,}0\,\mathrm h$ sont calculées au même courant, sur les bases massiques précisées dans chaque question.

## Contrôles de forme

Les 32 repères de question suivent la numérotation de chacun des trois exercices. Chaque question comporte une solution dans les deux versions et une à trois indications avant la solution dans le guide. Les en-têtes, l’encodage et les blocs à une relation ont été contrôlés, ainsi que le rendu des formules par KaTeX. Le guide est environ 2,1 fois plus long que le brut en nombre de caractères.
