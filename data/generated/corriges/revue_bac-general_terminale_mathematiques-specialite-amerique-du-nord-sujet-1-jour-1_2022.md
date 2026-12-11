# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord sujet 1, jour 1 2022 · Revue

## Périmètre

Les deux corrigés ont été rédigés directement à partir des cinq pages de `sujet.txt`, lues en entier. Les lacunes de la transcription ont été vérifiées dans `sujet.pdf`, le PDF local du même sujet, identifié par le code `22-MATJ1AN1`. Les quatre exercices fournissent respectivement 8, 9, 8 et 6 réponses lorsqu’on compte les sous-questions lettrées séparément. Chaque corrigé suit ces 31 repères dans l’ordre du sujet.

## Limites de la transcription

| Page | Éléments vérifiés dans le PDF local |
| --- | --- |
| 2 | La fraction attendue en Q1.b est $\frac7{150}$. Les deux probabilités binomiales des Q2.b et Q2.c sont à arrondir au millième. Les exposants qui précisent l’arrondi ont disparu du texte. |
| 3 | Plusieurs indices et signes manquent dans la définition de la suite et dans les consignes. Le PDF confirme le seuil inclusif $T_n\leq 120$ en Q2.d. Le cadre Python de Q3.b est absent du texte. Dans le PDF, la boucle continue tant que `T > x` et le programme renvoie le compteur `n`. La solution guidée reproduit ce code. |
| 4 | Les signes moins effacés changent les données. Le PDF donne $L(-2,-2,-2)$, $T(10,9,-6)$ et la normale de coordonnées $(6,3,-10)$. Le coefficient de la formule du volume est $\frac13$. |
| 5 | Les fractions, les exposants et les symboles de relation des six affirmations ont été lus sur le PDF. La dérivée seconde a notamment été calculée à partir de $h(x)=e^x(1-x^2)$, et la limite de l’affirmation 5 porte sur le quotient $\frac{e^x}{e^x+x}$ en $+\infty$. |

L’arbre pondéré demandé est donné sous forme textuelle à partir des probabilités de l’énoncé. Le PDF local a fourni toutes les données absentes de la transcription qui étaient nécessaires aux réponses.

## Vérifications mathématiques

- **Exercice 1.** Les deux chemins qui mènent à un train raté donnent la probabilité totale $\frac7{150}$. La probabilité conditionnelle est $\frac27$. Le recalcul des masses binomiales donne environ $0{,}054259$ pour exactement 10 trajets et $0{,}962363$ pour au moins 10 trajets. Le complément s’arrête à 9. L’espérance des durées pondérées est de $13{,}5$ minutes en voiture.
- **Exercice 2.** La division par $\ln(0{,}955)$ renverse l’inégalité. Le seuil est compris entre les rangs 10 et 11. Le calcul par récurrence confirme que $T_{10}$ est encore au-dessus de $120\,^\circ\mathrm{C}$ et que $T_{11}$ est en dessous. L’exécution locale de la fonction transcrite confirme que `temp(120)` renvoie `11`.
- **Exercice 3.** Le calcul de l’angle par le cosinus confirme l’arrondi à $67{,}5^\circ$ obtenu avec la tangente. Le point $H(4,6,4)$ satisfait l’équation du plan et le vecteur $\overrightarrow{TH}$ est l’opposé de la normale donnée. L’aire et la hauteur conduisent au volume exact de $\frac{145}{6}\,\mathrm{cm}^3$.
- **Exercice 4.** Les affirmations 1, 2, 3 et 6 sont vraies. Les affirmations 4 et 5 sont fausses. La tangence à l’axe exige à la fois une ordonnée et une pente nulles. La dérivée seconde de $h$ change de signe à ses deux zéros, et la limite par croissance comparée vaut $1$.
