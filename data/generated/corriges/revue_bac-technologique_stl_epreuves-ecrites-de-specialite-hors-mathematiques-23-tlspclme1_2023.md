# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques — 23-TLSPCLME1 2023 · Revue

## Périmètre

La relecture porte sur les deux corrigés originaux et sur les 29 questions des quatre exercices. L’intégralité de `sujet.txt` a été lue, jusqu’au document réponse de la page 13. Le fichier `sujet.pdf`, conservé dans le même répertoire du dépôt, a permis de vérifier les figures et les notations que l’extraction texte ne restitue pas.

## Figures et notations de l’énoncé

| Questions | Limite de l’extraction texte | Vérification et traitement |
|---|---|---|
| Ex. 1, Q1–Q2 | Les pictogrammes et les trois montages sont réduits à leurs légendes. | Le PDF montre le pictogramme de corrosion pour les deux réactifs et identifie le montage 2 par la Vigreux et la collecte du distillat. Le protocole textuel spécifie le type de colonne. |
| Ex. 1, Q5–Q8 | La courbe de la page 13 est absente et les signes des exposants de Q7 ont été perdus. | La méthode des tangentes donne une lecture d’environ $16{,}8\,\mathrm{mL}$. Le résultat de Q7, $1{,}26\times10^{-1}\,\mathrm{mol\,L^{-1}}$, permet de retrouver indépendamment le même volume par stœchiométrie. La correction de récupération est appliquée en Q8. |
| Ex. 2, Q1–Q4 | Les exposants de l’étalonnage sont altérés et l’histogramme est absent. | Le PDF confirme la pente de $1{,}41\times10^{-4}\,\mathrm{L\,g^{-1}}$ et l’incertitude de $2\times10^{-4}$ sur l’ordonnée à l’origine. L’histogramme fournit $224{,}2\,\mathrm{g\,L^{-1}}$ et $14{,}3\,\mathrm{g\,L^{-1}}$ pour la moyenne et l’incertitude-type. La comparaison au seuil tient compte de cette dispersion. |
| Ex. 3, Q1–Q2 et Q5–Q7 | La caractéristique de la CTN et le câblage ne sont pas lisibles dans le texte. | Les projections sur la courbe donnent environ $720\,\Omega$ à $30\,^\circ\mathrm{C}$ et $780\,\Omega$ à $28\,^\circ\mathrm{C}$. Le diviseur de tension permet aussi de retrouver ces ordres de grandeur avec les tensions annoncées en Q5. Le code identifie l’entrée A0 et le PDF confirme le lien entre les broches et les couleurs des DEL. |
| Ex. 4, Q2 et Q6 | Les deux photographies sont absentes. La première largeur et l’écart normalisé qui en dépend exigent cette lecture. | Les graduations visibles dans le PDF donnent environ $25\,\mu\mathrm{m}$ par petit intervalle et un peu plus de cinq intervalles pour une ouverture. Le corrigé retient environ $135\,\mu\mathrm{m}$. La netteté des contours et le choix des bords limitent la précision de cette valeur. La compatibilité en Q6 se conserve si la lecture varie de quelques micromètres. |
| Ex. 4, Q4 et Q6 | L’indice de l’écart-type et la racine ont été déformés. Le signe de soustraction manque dans le numérateur de l’écart normalisé. | Les relations du sujet sont rétablies avec $\sigma_{n-1}$ et $\sqrt n$ pour l’incertitude de la moyenne, puis une différence en valeur absolue pour l’écart normalisé. |

## Points de calcul contrôlés

- **Ex. 1, Q6 à Q8.** La quantité titrée est celle récupérée dans le distillat. Le volume qui sert à l’exprimer comme concentration rapportée au vin est celui du prélèvement de $20{,}0\,\mathrm{mL}$. La conversion en teneur initiale divise par $0{,}80$ et donne environ $9{,}5\,\mathrm{g\,L^{-1}}$ après multiplication par la masse molaire.
- **Ex. 2, Q3 et Q4.** Deux incertitudes-types sous la moyenne, la concentration est encore de $195{,}6\,\mathrm{g\,L^{-1}}$, au-dessus du seuil de $180\,\mathrm{g\,L^{-1}}$. L’histogramme appuie la conclusion de maturité avec cette marge. Le degré alcoolique de $13{,}2\,\%$ est une estimation dans le modèle proportionnel donné.
- **Ex. 3, Q8.** Le pas arrondi à $4{,}9\,\mathrm{mV}$ conduit au code 427 en arrondissant à l’entier le plus proche, en accord avec le seuil du programme. Le pas calculé sans arrondi intermédiaire donne un quotient d’environ $427{,}614$ pour la tension affichée. Il mène à 428 à l’entier le plus proche, ou à 427 par troncature. La règle de passage à l’entier reste implicite dans l’énoncé. Les deux codes allument la DEL verte.
- **Ex. 4, Q5 à Q7.** La moyenne de la méthode 2 est de $123{,}25\,\mu\mathrm{m}$ et son incertitude-type est d’environ $1{,}63\,\mu\mathrm{m}$. Le calcul de l’écart normalisé emploie l’incertitude de la méthode 1, selon la formule fournie. La valeur de référence, issue de la méthode 2, suffit à conclure que les ouvertures sont trop larges pour satisfaire le critère de limpidité.
