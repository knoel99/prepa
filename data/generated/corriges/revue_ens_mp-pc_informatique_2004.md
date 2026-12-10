# ENS MP-PC — Informatique 2004 · Revue du corrigé

## Source et couverture

Le fichier texte a été lu en entier. Ses six octets sont des caractères de saut de page. Il ne contient aucun énoncé exploitable. Les six pages du PDF numérisé du même dossier ont été lues, de la couverture à l’annexe A. [Extraction texte](../../../../sources/annales/ens_mp-pc_informatique_2004/sujet.txt) · [Sujet numérisé](../../../../sources/annales/ens_mp-pc_informatique_2004/sujet.pdf)

La figure 1 et le pseudo-code de la figure 2 sont absents du texte et lisibles à la page 4 du PDF. Les neuf listes de successeurs et le sens des deux arêtes entre les sommets 6 et 9 ont été vérifiés sur le scan. Le tableau des transitions de Q8 a été lu à la page 5. Le PDF permet ainsi de traiter toutes les questions qui dépendent d’une figure ou d’un tableau.

La rédaction s’appuie sur l’énoncé. Le dossier source ne contient ni rapport de jury ni copie antérieure à contrôler. Les deux versions répondent aux 13 questions et à leurs sous-questions.

## Anomalies de fond de l’énoncé

| Question | Constat | Traitement dans les deux corrigés |
|---|---|---|
| Q1 | L’application constante de valeur $V$ est incompatible en un sommet OU sans successeur dès que $V$ comporte plusieurs sommets. La définition du graphe autorise ce cas. | Contre-exemple à deux sommets et condition exacte de validité pour un graphe d’au moins deux sommets. |
| Q2 | L’intersection point par point de deux applications compatibles peut faire disparaître tous les témoins d’une cible chez les successeurs d’un sommet OU. | Contre-exemple où chaque sommet a un successeur. La preuve de Q3 n’utilise pas la fermeture annoncée en Q2. |
| Q7.2 | La figure 2 omet les sommets ET sans successeur dont le compteur est déjà nul au départ. L’invariant numérique suggéré peut aussi être faux pour la cible, dont le compteur est forcé à zéro. | Contre-exemple à deux sommets. La pile initiale est complétée par les sommets ET sans successeur et l’invariant est établi hors des sommets initialement empilés. Cette réparation préserve le coût linéaire. |

## Conventions et points vérifiés

- **Q3 et Q5.** L’union et l’intersection vides sont prises relativement à $V$. L’itération depuis les singletons établit l’existence et la minimalité. La borne de stabilisation par cible justifie le nombre de passages simultanés indiqué dans le code.
- **Q6.** La recherche se fait cible par cible. Une propagation initialisée avec plusieurs cibles à la fois confondrait, en un sommet ET, une cible commune et une cible propre à chaque successeur.
- **Q8 à Q11.** La notation $\tau(q)$ dans les règles de la page 5 se lit $\tau(q,a)$, conformément à la définition et à la table. Les clauses de succès utilisent l’ensemble $Q_f$, omis dans le tuple de la même page. Un `true` termine une branche avant la profondeur finale. Le test du mot vide porte directement sur l’état initial.
- **Q9.** L’automate non déterministe est pris avec des transitions étiquetées par une lettre, selon la convention utilisée pour la comparaison des tailles.
- **Q12 et Q13.** La conversion par ensembles de suffixes traite explicitement le mot vide. La borne inférieure utilise un chemin acceptant. La construction alternante vérifie l’état initial du compteur, la parité et le blocage après le premier débordement.

## Vérifications locales

Les 63 ensembles du tableau de Q5 ont été recalculés. Le parcours corrigé de Q7 a donné les mêmes colonnes que l’itération de Q5 pour 4 514 graphes, dont tous ceux de un à trois sommets avec boucles autorisées et tous les étiquetages ET/OU. Les constructions de Q10 et Q12 ont été comparées à la récurrence booléenne sur 12 600 couples automate-mot. Pour Q13, l’automate a été évalué pour chaque entier $n$ de 0 à 10 sur les longueurs de 0 à $3\cdot 2^n+9$. La seule longueur acceptée a été $2^n$ dans chaque cas.
