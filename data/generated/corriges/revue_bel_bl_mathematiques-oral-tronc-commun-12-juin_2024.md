# Revue du corrigé — BEL BL — Mathématiques (oral, tronc commun) — 12 juin 2024

## Source et couverture

Le fichier `sujet.txt` a été lu intégralement. La planche comprend les consignes de l’oral et huit questions. Les repères Q1 à Q3 reprennent l’exercice 1. Les repères Q4 à Q8 reprennent l’exercice 2 dans l’ordre (1), (2), (3), (4a) et (4b).

L’extraction texte transcrit le signe $\ne$ sous la forme `6=` et décale des coefficients des vecteurs de (3) et des matrices de (4). Le PDF local de la planche a permis de rétablir leur disposition. La lecture des formules suffit pour traiter les deux exercices, qui ne comportent aucune figure.

## Relecture mathématique

- **Q1 à Q3.** Les seuils entiers des quatre premiers cas et les sommes binomiales ont été vérifiés. La formule générale s’arrête à $\lfloor n/2\rfloor$ et chaque terme est de degré au plus $n$. Pour la limite, la loi faible est appliquée avec l’écart strictement positif $|p-1/2|$, en majorant le complémentaire sous le seuil et l’événement lui-même au-dessus.
- **Q4 à Q6.** Les trois valeurs propres distinctes justifient la liberté, et la dimension 4 exclut le caractère générateur. Les trois premières colonnes de la matrice exemple donnent les facteurs prescrits. Pour Q6, les coordonnées de $x$ sont positives ou nulles et somment à 1 gramme. Le vecteur image calculé à partir de $3v-2u$ puis divisé par 3 a pour masse 4 grammes.
- **Q7 et Q8.** Les produits de chaque matrice par les colonnes des bases données, leur indépendance et l’ordre des valeurs propres ont été contrôlés en arithmétique exacte. La matrice $A'$ résulte de l’échange simultané des lignes 2 et 3 et des colonnes 2 et 3 de $A$.

La question (4) est traitée en prenant sa matrice numérique comme une donnée autonome. Son spectre, constitué de 2, 5, $\tfrac12$ et 4, est incompatible avec l’hypothèse initiale $Av=3v$ pour un vecteur de population non nul.

## Contrôles de forme

Chaque version comporte les huit titres de question suivis d’une solution, ainsi qu’une présentation et un bilan. Le guidé contient douze indications, toutes placées avant les solutions, et deux rappels de cours. Sa taille est de 13 483 octets pour 6 474 dans le brut, soit un rapport d’environ 2,08.

Les 23 blocs mathématiques du brut et les 35 du guidé ont des délimiteurs appariés et une seule relation principale par bloc. Les matrices utilisent `pmatrix`. Le contrôle a confirmé l’absence de constructions LaTeX interdites et de caractères de contrôle hors fins de ligne.
