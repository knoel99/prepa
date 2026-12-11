# DNB Générale — Mathématiques (septembre) — Centres étrangers 2020 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Sol max · vitesse standard

## Périmètre de la relecture

Le fichier `data/sources/annales/dnb_generale_mathematiques-septembre-centres-etrangers_2020/sujet.txt`
a été lu intégralement. Les figures et tableaux ont été vérifiés sur le `sujet.pdf` du même
dossier, qui porte le code 20GENMATG11. La revue porte sur les deux rédactions originales
et couvre les 32 questions et sous-questions des cinq exercices.

## Limites de l’extraction texte

| Repère du sujet | Données à relever dans le PDF local | Incidence sur la solution |
|---|---|---|
| Exercice 1, Q7, page 2 | L’extraction omet la roue. Le PDF montre 12 secteurs. Les nombres des six secteurs gris sont 2, 5, 8, 13, 15 et 23. | L’équiprobabilité est donnée dans le texte. Le quotient se calcule après avoir dénombré les quatre secteurs gris portant un nombre premier. |
| Exercice 2, page 3 | La mise en page du tableau est aplatie. Le PDF confirme les associations diamètre, masse et effectif. La case du diamètre correspondant à 620 g est vide sur l’original. | Le diamètre de 7 cm se déduit de l’étendue et du maximum. La concordance des colonnes permet de vérifier les effectifs des boules refusées. |
| Exercice 4, Q1 à Q4, page 5 | Le schéma manque dans le texte. Le PDF indique les altitudes de 213 m en $D$ et de 475 m en $A$, l’horizontale $[DH]$ et l’angle droit en $H$. | Le texte annonce 262 m comme dénivelé et fournit la longueur du câble et les durées. Les altitudes du schéma permettent de démontrer le dénivelé et de calculer l’altitude après trois minutes. |
| Exercice 4, Q5, page 5 | Le tableau des tarifs manque dans le texte. Le PDF donne des allers simples à 5,60 € au plein tarif, 3,20 € pour les moins de 15 ans et 4,20 € dans la tranche de 15 à 18 ans. | Les tarifs complètent l’équation construite avec les sept billets et le montant total de 30,20 €. |
| Exercice 5, page 6 | Le texte omet la figure 1 et les images des blocs. Le PDF montre cinq triangles. Le script initialise « côté » à 125 et $k$ à 0,8. Il multiplie « côté » par $k$ après chaque appel. Le bloc trace trois côtés. | L’angle de rotation se déduit du triangle équilatéral. La figure sert à compter les tracés, et les valeurs lues dans le script justifient les longueurs et les rapports. |

## Vérifications mathématiques

- **Exercice 1.** La multiplication des fractions est traitée avant la soustraction.
  Les facteurs communs donnent un PGCD de 38. Le volume utilise le rayon de 3 cm.
  La comparaison de Pythagore porte sur le carré du plus grand côté. Pour la roue, les
  secteurs non gris demeurent dans l’effectif total de 12.
- **Exercice 2.** La masse totale est de 21 387 g pour 30 boules, soit 712,9 g en moyenne.
  L’effectif cumulé passe de 14 à 17 à 725 g, ce qui fixe les deux valeurs centrales.
  Les 7 boules trop légères et les 5 boules trop larges forment deux groupes disjoints.
  Les deux boules de 800 g sont comptées parmi les boules trop larges.
- **Exercice 3.** La factorisation et le développement donnent bien la même expression.
  Les zéros −5 et 1 et la valeur négative en −2 justifient la réponse sur le caractère
  affine. Les antécédents de −5, à savoir 0 et −4, vérifient l’équation de la Q5b.
- **Exercice 4.** Le calcul de l’angle utilise le sinus. La pente utilise la projection
  horizontale du câble et vaut environ 42,3 %. La proportion exacte de trois quarts
  donne un gain d’altitude de 196,5 m. Deux billets à 3,20 €, trois à 4,20 € et deux
  à 5,60 € totalisent 30,20 €.
- **Exercice 5.** Le virage extérieur de 120° permet de retrouver l’orientation de départ
  après les trois côtés. Après un premier côté de 125 pixels, le suivant vaut 100 pixels.
  Le rapport de longueurs de 0,8 donne un rapport d’aires de 0,64.

## Vérifications de forme

Les deux corrigés reprennent les numéros d’exercice, les lettres des sous-questions et
les points indiqués par le sujet. Chaque question ou sous-question a son bloc de solution.
Le guidé place une ou deux indications avant chaque solution et ajoute des rappels de cours.
Le comptage des caractères confirme que le guidé dépasse 1,2 fois la longueur du brut.
