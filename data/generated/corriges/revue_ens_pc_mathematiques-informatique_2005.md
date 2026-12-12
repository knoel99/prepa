# ENS PC — Mathématiques-informatique 2005 · Revue

## Périmètre et verdict

Les deux corrigés traitent **les 26 questions de Q1.1 à Q4.6** dans l’ordre du cahier ULC 523. La relecture porte sur les démonstrations, le programme de Q2.7, la justification de l’algorithme de Q3.6 et les cinq figures. Aucun défaut bloquant ou majeur ne subsiste à l’issue des vérifications.

## Identification de la source

Le fichier `data/sources/annales/ens_pc_mathematiques-informatique_2005/sujet.txt` a été lu intégralement. C’est une notice de provenance. Elle ne contient ni les questions ni les figures. Son champ `lien_source` correspond à l’entrée « Mathématiques-informatique » de `src/bellecopie/corpus/banques_donnees/ens_informatique_2005.py` pour le cahier commun MP-PC.

Les sept pages de `data/sources/annales/ens_mp-pc_mathematiques-informatique_2005/sujet.pdf` ont donc été lues intégralement sur le fac-similé local. La première page confirme la session 2005, la durée de quatre heures et la filière PC, groupe I, pour les ENS de Paris et Lyon. Le texte extrait du dossier commun ne contient que des sauts de page. Aucun rapport de jury n’est joint à ces deux dossiers. Les indications pédagogiques ne sont attribuées à aucun jury.

## Points de relecture

| Questions | Risque examiné | Vérification ou précision apportée |
| --- | --- | --- |
| Q1.1 à Q1.3 | Confondre vecteur et réarrangement | La différence de préfixes restitue les coordonnées triées. Le complément d’un préfixe renverse l’inégalité à total fixé. La preuve par les moyennes s’applique aussi à la somme des angles. |
| Q2.1 à Q2.4 | Inverser les permutations ou supposer les composantes positives | Les vecteurs sont des lignes. La comparaison des poids en Q2.3 tient compte du signe moins devant le second groupe et reste valable pour des coordonnées négatives. |
| Q2.5 à Q2.7 | Perdre l’ordre ou déplacer une coïncidence lors d’un tri | On choisit le dernier excédent avant le premier déficit. Les positions intermédiaires coïncident déjà avec la cible. Le transfert conserve l’ordre, y compris pour des indices voisins. Le code renvoie une seule matrice de mélange. |
| Q2.8 à Q2.10 | Déduire à tort la nullité de chaque produit d’un déterminant nul | La récurrence porte sur le nombre de lignes disponibles pour chaque famille de colonnes. L’extraction de Birkhoff annule au moins une case positive et le décompte inclut la permutation finale. |
| Q2.11 | Confondre contour et région, ou tracer un hexagone régulier | Le plan de somme quatre coupe le cube en un hexagone plein. Les sommets sont donnés dans l’ordre du contour et les côtés ont deux longueurs alternées. |
| Q3.1 à Q3.3 | Détériorer la coloration ou dépasser la cible | On échange deux couleurs sur une composante entière. Une unité peut ne créer aucune égalité nouvelle, mais la somme des écarts absolus diminue de deux. |
| Q3.4 à Q3.6 | Conclure sur les préfixes avant le tri des scores résiduels | Une inversion avant tri est d’amplitude au plus un. Un premier minimum négatif de l’écart à la borne imposerait une coupure d’amplitude au moins deux après tri. Les sommes de part et d’autre de cette coupure sont donc conservées. La conjugaison renumérote les arcs et les scores ensemble. |
| Q4.1 et Q4.2 | Appliquer la majoration après une fonction convexe qui change le total | La preuve passe par les moyennes des images, avec une comparaison coordonnée par coordonnée puis une comparaison à somme constante. |
| Q4.3 et Q4.4 | Appliquer la concavité du sinus au-delà de $\pi$ | Le cas du diamètre est précisé. Pour un centre extérieur, les aires orientées permettent d’améliorer strictement le polygone en partageant deux écarts avant d’appliquer la concavité. |
| Q4.5 et Q4.6 | Confondre domaine géométrique et domaine demandé, ou compter deux fois le rayon | La formule par parties positives prolonge la fonction à tout l’espace. La longueur des arcs comprend le facteur radial. Un intervalle entier de rayons assure la stricte minimalité à rotation près, pour un nombre de côtés fixé. |

## Figures

Les cinq figures, absentes du texte de la notice, sont lisibles sur le cahier commun. Aucune valeur n’a été estimée à partir de l’échelle d’un dessin.

- **Figure 1, page 3.** Le croquis en caractères et le tableau des six sommets permettent de compléter la figure. Le croquis est schématique. La formule de projection donne les positions exactes, avec le point initial en haut à gauche.
- **Figures 2 et 3, page 4.** Le guide suit les arêtes des couleurs 1 et 3 de la figure 2. Le sens des arcs de la figure 3 confirme que les victoires se lisent sur les lignes.
- **Figures 4 et 5, page 6.** Les rayons aboutissent aux sommets du polygone inscrit puis aux points de tangence du polygone circonscrit. Les arcs conservés sont déterminés par les contraintes des tangentes.

## Contrôles hors ligne

- **Q2.7.** Le même code Python figure dans les deux versions. Sur les 5 576 couples distincts satisfaisant les hypothèses de Q2.5 en dimensions 2 à 5, à coordonnées entières entre −3 et 3, les 10 194 appels en fractions exactes ont conservé l’ordre, la majoration de la cible et les coïncidences antérieures. Les sommes de lignes et de colonnes, la positivité au sens large et la terminaison en au plus $n-1$ mélanges ont été contrôlées.
- **Q2.8 et Q2.11.** Le critère du rectangle nul a été confronté à la recherche directe des permutations sur les 66 066 configurations de cases nulles ou non nulles en tailles 1 à 4. Les projections des six sommets et les longueurs alternées de la figure 1 ont été recalculées.
- **Q3.6.** La simulation du pseudo-code a couvert les 2 240 profils croissants admissibles de 2 à 10 sommets, chacun avec deux ordres de départage des ex æquo. Le contrôle porte sur la majoration résiduelle, la correspondance entre indices et sommets, l’orientation unique des paires et les scores finaux.
- **Q4.6.** Une intégration numérique des longueurs d’arcs a retrouvé les deux expressions du régulier de 3 à 14 côtés avec un écart absolu inférieur à $2\times10^{-6}$. Les preuves d’optimalité et d’unicité sont indépendantes de ce contrôle numérique.
- **Forme.** Chaque version contient 26 sections de solution. Le guide comporte 50 indications, avec une à trois pistes avant chaque solution, et représente environ 1,97 fois la longueur du brut en caractères. Les en-têtes, la numérotation, les blocs mathématiques, l’encodage et le rendu KaTeX en mode strict ont été contrôlés.
