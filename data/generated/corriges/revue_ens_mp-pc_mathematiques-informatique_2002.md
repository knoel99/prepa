# Revue — ENS MP-PC — Mathématiques-informatique 2002

## Périmètre et source

Les deux corrigés traitent les 27 questions, de Q1.1 à Q3.10. Le fichier `sujet.txt`, lu en entier, contient huit sauts de page et aucun caractère imprimable. La lecture intégrale des huit pages de `sujet.pdf` a fourni l’énoncé. Les figures 1 et 2, absentes du texte, sont lisibles dans le scan. Leurs algorithmes sont expliqués dans Q1.2 et Q3.1, et la procédure de la figure 2 est transcrite en Python dans Q3.3 avec une instruction d’émission. Le programme de la dernière page est également lisible et sa correspondance avec la construction est expliquée dans Q3.10. Le dossier local fournit le sujet seul.

## Points d’énoncé à préciser

| Référence | Gravité | Constat et traitement |
|---|---|---|
| Q3.8, page 7 | Majeure pour l’énoncé pris au pied de la lettre | La question pose des coefficients entiers et annonce la diagonale positive de la forme d’Hermite. Le dernier coefficient de la première ligne et les coefficients diagonaux du bloc $S$ doivent être non nuls pour que la forme de Q1.5 soit définie. La récurrence imprimée demande que ces coefficients soient positifs. Les corrigés le précisent et démontrent la formule avec les valeurs absolues dans le cas non singulier général. Les coefficients concernés en Q3.10 sont les $a_i$, strictement positifs. |
| Notations, page 2 | Mineure | Dans le rappel de Bézout, la condition avec un reste littéral égal à $1$ demande un module supérieur à $1$. La congruence à $1$ s’emploie aussi modulo $1$. Q1.8 traite le singleton séparément. |
| Définition de l’occurrence, page 5 | Mineure | La définition par le plus grand exposant exige une base supérieure à $1$. Q3.2 et Q3.3 l’appliquent aux facteurs premiers. En Q3.3, le cardinal $p=1$ donne le tuple de côtés tous égaux à $1$. |

## Vérifications

- Q1.1 à Q1.8. Les opérations portent sur les colonnes. Les preuves conservent le cas d’une ligne nulle, distinguent l’existence de la triangularisation et l’unicité de la forme normalisée, puis traitent le module $1$.
- Q2.1 à Q2.9. Le dénombrement des tables réduites de tailles 1 à 4 a été vérifié par énumération. Le caractère latin et non associatif de la table de taille 5, l’orthogonalité et les diagonales des tables de taille 4, ainsi que les coefficients et sommes des exemples magiques ont été vérifiés.
- Q3.1 à Q3.5. Le programme de Q3.3 a été confronté à une énumération exhaustive des vecteurs élémentaires pour 20 couples de dimension et d’occurrence, avec des dimensions de 2 à 5 et des occurrences de 1 à 5.
- Q3.6 à Q3.10. Une transcription locale du programme final a été vérifiée en comptant les antécédents dans chaque tranche de 868 cas compatibles, de dimensions 2 à 4, avec des côtés entre 1 et 4. L’exemple de côtés $(15,10,6)$ et de cardinal $30$ a été vérifié séparément. La preuve traite toutes les tailles compatibles.

La relecture n’a relevé aucune erreur résiduelle dans les solutions. Les réserves ci-dessus concernent l’énoncé et son extraction.
