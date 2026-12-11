# ENS de Lyon Second concours — Informatique 2010 · Revue

## Périmètre

Les deux corrigés suivent les 24 questions de `sujet.txt`, de Q1.1 à Q3.17. Les figures 1 et 2 sont des pseudocodes lisibles dans la transcription. Les références aux numéros de ligne de ces deux algorithmes ont été confrontées au PDF local.

## Points relevés

- **Q2.5 — Alphabet réduit à une lettre.** L’énoncé autorise ce cas. La famille qui atteint la borne générale requiert deux lettres distinctes. Avec une seule lettre et un motif qui tient dans le texte, le premier départ réussit, ce qui donne le pire cas de $m$ lectures.
- **Q3.10(i) — Hypothèse manquante.** L’affirmation d’existence est fausse telle quelle. Pour $M=\texttt{aaa}$, $T=\texttt{baa}$ et $i=2$, tout le texte à partir du départ considéré coïncide avec le début du motif. Le caractère suivant est hors bornes. Les deux versions définissent la longueur maximale du préfixe reconnu, puis prouvent l’existence et l’unicité demandées sous la condition $i+k\le t$. À la ligne 5 de KMP, cette condition est vérifiée avant la comparaison.
- **Q3.10(ii) — Bloc reconnu vide.** La définition stricte du suffixe propre impose de traiter $k=0$ à part. Le corrigé donne la borne directe $j\ge i+1$ et précise la convention $n=0$ qui permet de lire la formule dans ce cas. Le calcul de KMP traite déjà cette situation à la ligne 9.
- **Q3.9 — Coûts du prétraitement.** La construction choisie en Python lit $M$ exactement $m$ fois et remplit une table de $(m+1)|\Sigma|$ cases. Les deux versions distinguent ces deux mesures et précisent que les positions d’occurrence restent indexées à partir de $1$.
- **Q3.14 — Lectures répétées de KMP.** Le décompte inclut les lectures d’une même case pendant les replis. La majoration $2t-1$ est établie pour $t\ge 1$. Le guidé donne une famille qui l’atteint sur un alphabet à deux lettres.

## Vérifications

Les sorties de boucle de Q2.1 et les tableaux de Q3.4 et Q3.11 ont été recalculés. Les quatre fonctions Python sont identiques dans les deux versions. Leur exécution, ainsi que la simulation des figures 1 et 2, a été confrontée à une recherche de référence sur 75 864 couples de motifs non vides et de textes courts, sur des alphabets de un, deux et trois caractères. Le contrôle a porté sur la première occurrence, les nombres de lectures, les transitions, les valeurs de $S$ et les invariants de KMP.

La numérotation a été comparée à celle de la transcription. Le contrôle de forme a également vérifié les deux en-têtes, les indications avant chaque solution du guidé, les délimiteurs mathématiques et l’absence de caractères de contrôle parasites. Le guidé représente environ 1,94 fois la taille du brut en caractères.
