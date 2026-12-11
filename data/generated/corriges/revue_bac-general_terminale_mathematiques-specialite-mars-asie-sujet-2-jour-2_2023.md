# Bac général Terminale — Mathématiques (spécialité) (mars) — Asie sujet 2, jour 2 2023 · Revue du corrigé

## Périmètre

Relecture des deux versions rédigées à partir des sept pages du sujet 23MATJ2JA1. Les quatre exercices et toutes leurs sous-questions sont traités. Les sous-questions lettrées gardent leur lettre sous le numéro commun. Dans la partie C de l’exercice 2, les repères Q1 à Q3 reprennent les numéros des trois conjectures, car la consigne de cette partie est donnée d’un seul tenant.

## Vérifications mathématiques

- **Exercice 1.** Le volume se calcule avec la base $FIG$ et la hauteur $BF$. Les produits scalaires avec $\overrightarrow{BI}$ et $\overrightarrow{BG}$ sont nuls. Les coordonnées du projeté satisfont l’équation du plan et correspondent au paramètre $-\frac16$ sur la droite. La longueur $FL$ et le volume donnent l’aire $\frac{\sqrt6}{4}$.
- **Exercice 2.** Le minimum de $g$ est $\frac34$, ce qui justifie le domaine du logarithme. Le signe de la dérivée de $f$ fixe la borne $-\ln 2$ de l’intervalle maximal de croissance. Le calcul de $f'(0)$ donne une pente de $1$. La résolution de l’équation donne $\alpha\approx 1{,}12384$, cohérent avec l’encadrement du brut.
- **Exercice 3.** La preuve par récurrence établit simultanément la positivité au sens large et la décroissance. Le franchissement strict du seuil a lieu entre les relevés des jours 138 et 139. Les deux mises à jour Python calculent le terme suivant, et les 52 semaines correspondent à 364 mises à jour en plus de l’initialisation.
- **Exercice 4.** Le dénombrement direct donne 673 termes, dont 336 pairs et 168 multiples de 4. Parmi les 67 termes qui finissent par 6, 34 sont des multiples de 4. Les lettres vérifiées sont **B, C, B, D, A**.

## Limites de l’extraction texte et ambiguïté de l’énoncé

- **Exercice 1, page 2.** Le schéma des cubes n’apparaît pas dans `sujet.txt`. Les coordonnées du repère et les propriétés du cube suffisent à justifier les calculs. Le PDF local confirme que la lettre $L$ apparaît à la fois sur le sommet du second cube, de coordonnées $(2\,;1\,;0)$, et dans la question 6 pour désigner l’intersection de $d$ et de $(BIG)$. Les deux corrigés explicitent le sens de $L$ dans cette question.
- **Exercice 2, page 3.** Le graphique de $\mathcal C_f$ manque dans l’extraction. Les trois conjectures sont transcrites dans le texte. Les verdicts reposent sur l’étude analytique et l’approximation de $\alpha$ est calculée.
- **Exercice 4, page 7.** La disposition des branches et les barres des événements complémentaires sont perdues dans l’extraction de l’arbre. Le PDF local confirme le poids $\frac{33}{505}$ sur la branche de $\overline A$ vers $B$. Le dénombrement à partir de la liste permet de retrouver toutes les réponses. Le guidé vérifie aussi le calcul de $P(B)$ à l’aide des poids de l’arbre.
