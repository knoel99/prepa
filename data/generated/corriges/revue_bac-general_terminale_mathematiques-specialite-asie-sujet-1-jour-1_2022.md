# Revue du corrigé — Bac général Terminale — Mathématiques (spécialité) — Asie sujet 1, jour 1 2022

## Périmètre

Les deux versions ont été rédigées d’après les neuf pages de l’énoncé 22MATJ1JA1, lu en entier dans `sujet.txt`. Les figures ont été vérifiées dans `sujet.pdf`, conservé avec le texte dans le dépôt. Les quatre exercices sont traités, soit 43 questions et sous-questions dans chaque version. La présentation rappelle que le candidat en choisit trois le jour de l’épreuve.

## Limites de l’extraction texte

| Question | Limite et traitement |
| --- | --- |
| Exercice 1, Q1b | L’extraction conserve une partie des étiquettes de l’arbre, avec la barre de $\overline G$ perdue, et omet les branches. La page 2 du PDF confirme la structure. L’arbre est restitué en texte et pondéré à partir de l’énoncé. |
| Exercice 3, Q1 | La perspective du cube et la figure à annoter sont absentes du texte. Les pages 6 et 9 du PDF confirment les arêtes. Le placement déduit des coordonnées est donné par des fractions de longueur à reporter sur l’annexe. |
| Exercice 4, partie A, Q1 | La courbe et la tangente sont absentes du texte. Leurs rôles sont précisés dans l’énoncé et la page 7 du PDF les confirme. Les coordonnées données de $A$ et $B$ suffisent pour obtenir l’ordonnée et la pente. |
| Exercice 4, partie C, Q1 | La courbure se lit sur le graphique de la page 7 du PDF. Cette lecture donne les deux abscisses conjecturées. Le changement de signe de la dérivée seconde en $-1$ et $1$ donne leur valeur exacte à partir des seules données du texte. |

## Vérifications mathématiques

- **Exercice 1.** Les probabilités et les arrondis binomiaux ont été recalculés. La probabilité de gagner au moins une partie après neuf essais reste strictement sous $0{,}99$ avant arrondi, et celle après dix essais dépasse ce seuil.
- **Exercice 2.** Le script Python des deux versions renvoie 8. Le premier franchissement est confirmé par le calcul des termes de rangs 7 et 8. Le modèle continu donne un écart d’environ 11 minutes par rapport aux 4 heures du modèle discret. La conclusion sur la toxicité se fonde sur la majoration de la suite par $2{,}5$ mg.
- **Exercice 3.** Les coordonnées de $L$ vérifient l’équation du plan et le déplacement de $E$ à $L$ est colinéaire au vecteur normal. La distance $EL$ et le volume calculé avec la base $EQR$ donnent bien l’aire $\sqrt6$ pour $PQR$.
- **Exercice 4.** Les deux limites, le minimum, les variations et les solutions de l’équation logarithmique ont été vérifiés. Le numérateur de la dérivée seconde change de signe aux deux bornes de l’intervalle de convexité $[-1;1]$.

## Contrôles de forme

L’ordre et la numérotation correspondent au sujet. Le guide comporte 54 indications, toutes placées avant la solution qu’elles préparent, ainsi que des rappels de cours. Il représente environ 2,5 fois la longueur du brut en mots séparés par des espaces. Les délimiteurs mathématiques, les relations par ligne de bloc et l’encodage UTF-8 ont été contrôlés. La lecture Markdown avec Pandoc reconnaît tous les blocs mathématiques et les tableaux.
