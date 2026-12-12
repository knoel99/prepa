# Revue — DNB Générale — Mathématiques — Métropole — La Réunion Antilles — Guyane 2021

Corrigé original, rédigé directement à partir du sujet : il n'existe pas de copie IA source pour cette épreuve, donc aucune erreur de copie à reprendre. Le fichier `sujet.txt` a été lu en entier (8 pages, code 21GENMATMEAG1), puis confronté à `sujet.pdf` (pages 1 à 8) pour les éléments perdus à l'extraction. Le diplôme national du brevet ne publie pas de rapport de jury : aucun encadré `[!JURY]` n'a été écrit. Seule la consigne de la page de garde (toutes les réponses justifiées, traces de recherche valorisées) est reprise dans la présentation des deux corrigés.

## Limites de l'extraction du sujet

- **Page 2, exercice 1.** La feuille de calcul est une image absente de `sujet.txt`. Lue sur le PDF : les températures occupent les cellules B2 à M2, soit 4,4 ; 7,8 ; 9,8 ; 11,2 ; 13,4 ; 19,4 ; 22,6 ; 20,5 ; 17,9 ; 14,4 ; 8,2 ; 7,8 (janvier à décembre), la cellule N1 portant « Moyenne sur l'année ». Toutes les valeurs utilisées dans les corrigés viennent de cette lecture ; aucune n'est inventée.
- **Page 3, exercice 2, question 4.** Le schéma de l'ombre est une image. Lues sur le PDF : les points A, D, C sont alignés au sol avec AD = 2 m et DC = 54,25 m ; E est la tête de Marie, ED = 1,60 m ; B est le sommet de la tour et BC sa hauteur, perpendiculaire au sol ; A, E, B sont alignés. Le corrigé en déduit (ED) ∥ (BC).
- **Page 5, exercice 3, partie B.** La figure des vingt motifs est une image. Lue sur le PDF : deux couronnes de dix motifs, la couronne intérieure numérotée de 1 à 10 et l'extérieure de 11 à 20 ; le motif 1 est en haut, la numérotation tourne dans le sens des aiguilles d'une montre ; l'axe (d) est la droite horizontale passant par O. Cette lecture fixe les réponses du QCM : motif 20 (haut gauche) symétrique du motif 17 (bas gauche) ; 72° entre les motifs 1 et 3.
- **Pages 6 et 8, exercice 4, question 3.** Le script Scratch est une image. Lu sur le PDF : lignes 1 à 4 et 7 complètes, lignes 5 (« mettre z à y + ⬜ * ⬜ ») et 6 (« mettre Résultat à ⬜ − ⬜ ») à compléter. Le corrigé restitue les variables et les nombres attendus.
- **Page 7, exercice 5, question 2.** La figure du composteur est une image. Lue sur le PDF : largeur 70 cm, profondeur 67 cm, hauteur totale 1,1 m ; le détail du trapèze donne AD = 39 cm (petit côté), CB = 67 cm (grand côté), DC = 53 cm (côté oblique), DH hauteur, angles droits en A et en B. Le prisme a pour base le trapèze et pour hauteur la largeur 70 cm ; le pavé a pour hauteur 110 − 45 = 65 cm.
- **Page 8.** L'annexe à rendre ne contient que le script Scratch de l'exercice 4 ; elle ne porte aucune valeur supplémentaire.

## Vérifications mathématiques

- **Exercice 1.** Novembre est la cellule L2 : 8,2 °C. Étendue : 22,6 − 4,4 = 18,2 °C. Somme des douze valeurs : 157,4 ; 157,4 ÷ 12 ≈ 13,1167, soit 13,1 °C au dixième, conforme à l'énoncé. Pourcentage : 1,2 ÷ 11,9 × 100 ≈ 10,08 %, soit 10 % arrondi à l'unité.
- **Exercice 2.** 2 000 000 − 1 900 000 = 100 000. 1 900 000 ÷ 365 ≈ 5 205,5 (2019 n'est pas bissextile) : « environ 5 200 » est vrai. Décompositions : 126 = 2 × 3² × 7 et 90 = 2 × 3² × 5 ; diviseurs communs 1, 2, 3, 6, 9, 18 ; PGCD 18, d'où 7 garçons et 5 filles par groupe. Thalès : 1,60 × 56,25 ÷ 2 = 45 m.
- **Exercice 3.** Total de l'urne : 7 + 4 + 3 + 2 = 16 ; 7/16 correspond aux jetons verts ; 1 − 3/16 = 13/16. Sur la figure, le motif 20 est à 126° du rayon de référence et son symétrique par rapport à l'axe horizontal est à 234°, c'est-à-dire le motif 17 ; deux secteurs de 36° séparent les motifs 1 et 3, soit 72° ; le rapport 2 de l'homothétie multiplie les aires par 4.
- **Exercice 4.** 4² + 3 × 4 − 10 = 16 + 12 − 10 = 18 ; (−3)² + 3 × (−3) − 10 = 9 − 9 − 10 = −10. Développement : (x + 5)(x − 2) = x² + 3x − 10 ; les solutions de l'équation produit nul sont −5 et 2.
- **Exercice 5.** 5,2 × 6,5 ÷ 100 = 0,338 t. CH = 67 − 39 = 28 cm. Pythagore : 53² − 28² = 2 809 − 784 = 2 025 = 45², donc DH = 45 cm. Aire : (39 + 67) ÷ 2 × 45 = 53 × 45 = 2 385 cm². Volumes : prisme 2 385 × 70 = 166 950 cm³ ; pavé 70 × 67 × 65 = 304 850 cm³ ; total 471 800 cm³ = 0,4718 m³, proche de 0,5 m³ : l'affirmation est vraie.

## Choix de rédaction

- **Exercice 1, Q3.** La formule `=MOYENNE(B2:M2)` est retenue, avec l'équivalent `=SOMME(B2:M2)/12` signalé ; les deux sont acceptés par le tableur.
- **Exercice 2, Q3.b.** La liste des diviseurs communs est justifiée par les exposants des facteurs premiers communs (2 et 3), les facteurs 7 et 5 étant écartés.
- **Exercice 3.** Bien que le sujet ne demande aucune justification, chaque réponse du QCM est accompagnée d'une justification courte, utile en correction.
- **Exercice 4, Q3.** Le script est rendu dans un bloc `text` avec les lignes 5 et 6 complétées ; l'ordre des facteurs `x * 3` ou `3 * x` est indifférent et signalé.
- **Exercice 5, Q2.d.** Le volume est calculé par décomposition en prisme et pavé, puis la vérification de la contenance annoncée est traitée en fin de question, comme le sujet l'enchaîne après le d).

## Vérifications de forme

- 27 questions et sous-questions (exercice 1 : 5 ; exercice 2 : 6 ; exercice 3 : 5 ; exercice 4 : 6 ; exercice 5 : 5). Chaque corrigé compte 27 titres `### Q…` et 27 `#### Solution`, dans l'ordre du sujet.
- Guidé : 27 indications, au moins une avant chaque solution ; encadrés méthode et piège répartis dans les cinq exercices ; aucun encadré jury (le DNB n'en publie pas).
- Longueur : 11 833 caractères pour le brut, 25 914 pour le guidé (rapport 2,19, au-dessus du minimum de 1,2).
- Délimiteurs `$$` appariés (128 dans chaque fichier). Ni `align`, ni `\newcommand`, ni TikZ, ni `\quad` ; une seule relation par ligne de bloc ; aucun caractère de contrôle ni tabulation.
- Non vérifié : le rendu KaTeX et le script `verifier_corriges.py` (pas de méta dans ce lot). Seules des commandes de lecture et de comptage ont été lancées ; aucun programme de calcul n'a été exécuté.
