# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2022 · Revue

## Source et couverture

Rédaction originale et relecture interne à partir de `sujet.txt`, lu en entier, et de `sujet.pdf`, dans le même dossier du dépôt. Les références de pages ci-dessous suivent la numérotation imprimée du sujet 22-SCIPCJ1ME1.

Les deux versions traitent les 43 questions dans leur ordre d’origine. Elles couvrent les sept questions obligatoires et les deux choix de six questions sur le NINO, puis les trois exercices de physique (6, 9 et 9 questions). Les numéros Q1 à Q9 en physique sont propres à chaque exercice. Les consignes de choix des candidats sont rappelées dans la présentation.

## Limites de l’extraction texte

Les graphiques et certains symboles sont absents de `sujet.txt`. Le PDF local permet de lire les figures concernées. Les lectures graphiques restent des estimations et les solutions expliquent les constructions qui permettent de les retrouver.

| Questions | Limite du texte et vérification dans le PDF |
|---|---|
| SI Q1.2 et Q1.3 | Les exigences de la figure 3 et les courbes de la figure 6 ne sont pas lisibles dans le texte. Les pages 5 et 8 confirment le siège parallèle à la route, le rejet en moins de $0{,}1\,\mathrm s$, le dépassement inférieur à $10\,\%$ de l’amplitude de la perturbation et l’erreur statique nulle. Le réglage 1 dépasse le seuil de $3^\circ$, le réglage 2 garde un écart final et le réglage 3 satisfait les trois critères à la résolution du tracé. Le dépassement est lu au-delà de la position d’équilibre visée lors du retour. |
| SI Q1.6 et Q1.7 | Les ordonnées de la figure 9 sont absentes du texte. Page 9, le facteur $10^{-3}$ s’applique à l’inclinaison en degrés. L’inclinaison revient vers zéro, tandis que la translation atteint environ $-0{,}074\,\mathrm m$ en $0{,}50\,\mathrm s$. La translation enfreint Id.2.3. |
| SI Q1.8 à Q1.10 | Les figures 11 à 13, pages 10 à 12, donnent le diamètre de roue de $390\,\mathrm{mm}$, le tableau cote-course, le port 5 en sortie de vis-écrou et la courbe vitesse-tension. La course est estimée par interpolation entre 54,2 et 54,3 mm. Pour $11\,\mathrm{mm\,s^{-1}}$, la tension lue est d’environ $27\,\mathrm V$. |
| SI Q1.11 à Q1.13 | Les notations vectorielles sont dégradées dans le texte. La page 12 et le DR1, page 19, confirment la symétrie des bras de levier et la verticale commune à $G$ et $E$. Le schéma est restitué avec les réactions normales du modèle plan. Les $180\,\mathrm N$ du tableau s’appliquent à chaque béquille. |
| SI Q1.16 à Q1.18 | Les pages 16 à 18 rétablissent le diviseur $3600$ dans le calcul des wattheures, la loi polynomiale de la figure 20 et les caractéristiques élémentaires $3{,}6\,\mathrm V$ et $2{,}9\,\mathrm{Ah}$. La fonction du DR2, page 20, a été transcrite en Python valide avec un paramètre scalaire. |
| Physique A Q1 à Q5 et B Q3 | La figure de la panenka, page 22, confirme le repère horizontal vers la cage et vertical vers le haut. En physique B, la page 23 rétablit le dénominateur $\tau$ sous $T(t)$ dans l’équation différentielle. |
| Physique B Q6 à Q8 | Les courbes de l’annexe, page 27, sont absentes du texte. La lecture à environ $37{,}7\,^\circ\mathrm C$ donne des temps caractéristiques voisins de 70 et 90 min. Les passages de la série aluminium et carton à 45 puis $42\,^\circ\mathrm C$ se lisent vers 42 et 59 min. Ces valeurs dépendent de l’interpolation graphique et de l’estimation de la température initiale pour Q6. |
| Physique C Q6 à Q9 | La disposition de la figure 2 et le tracé de la figure 3 ont été relus page 26. L’écart temporel est proche de 1,9 s entre deux maxima, avec une seconde par division. Le facteur de correction de la formule contient une racine carrée que l’extraction texte a perdue. |

## Relecture des résultats

- **Stabilité et freinage.** La conversion des $30^\circ$ en radians donne une décélération d’environ $1{,}1\,\mathrm{m\,s^{-2}}$ en valeur absolue. À $10\,\mathrm{km\,h^{-1}}$, le freinage modélisé dure environ 2,5 s et couvre 3,5 m. La solution applique les exigences de mouvement et de transfert à leurs situations respectives.
- **Béquilles.** L’égalité des réactions en A et B est obtenue par les moments en G. La somme verticale rend compte des quatre appuis. Les deux roues portent chacune environ $11{,}8\,\%$ du poids dans le cas le moins favorable du tableau, au-dessus des $10\,\%$ exigés.
- **Autonomie.** Le dernier tronçon ajoute environ $3{,}84\,\mathrm{Wh}$ au cumul de $150\,\mathrm{Wh}$. L’énergie nominale calculée à la Q1.18 vaut $626{,}4\,\mathrm{Wh}$ avant arrondi. La Q1.19 utilise les données de continuation de l’énoncé, $620\,\mathrm{Wh}$ de capacité et $155\,\mathrm{Wh}$ consommés, donnant $75\,\%$ de charge. La tension batterie du modèle de vérin à la Q1.10 est de $55\,\mathrm V$. La tension nominale calculée à la Q1.18 à partir des éléments est de $54\,\mathrm V$.
- **Physique.** Le passage du ballon au milieu du but conduit à environ $47\,\mathrm{km\,h^{-1}}$. Le modèle exponentiel de la première expérience de refroidissement donne environ sept minutes dans la plage optimale. Les temps lus pour la troisième expérience restent très inférieurs à trois heures. Pour le son, la valeur calculée de l’interfrange, environ $0{,}19\,\mathrm m$, est cohérente avec la lecture du tracé.

La relecture interne a vérifié les bilans, les unités et la cohérence des résultats entre les deux versions. Les incertitudes résiduelles portent sur la lecture des tracés du sujet, en particulier les temps de passage dans l’annexe et l’intervalle entre les maxima du signal sonore.
