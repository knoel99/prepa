# Revue — DNB Professionnelle, Mathématiques (septembre) 2023

Relecture du corrigé (brut et guidé) contre le sujet source `data/sources/annales/dnb_professionnelle_mathematiques-septembre_2023/sujet.pdf` (lisible en entier, annexes 1 à 3 comprises).

## Couverture du sujet

23 questions traitées, dans la numérotation du sujet : exercice 1 (QCM, 5 items), exercice 2 (5 questions), exercice 3 (questions 1 à 5, dont 4.a/4.b/4.c), exercice 4 (2 questions), exercice 5 (questions 1 à 3, dont 3.a/3.b). Aucune question sautée.

## Vérifications des calculs

- Q1 à Q5 (QCM) : $28/64$ ; produit en croix $17x = 40 \Rightarrow x = 8 \times 5 \div 17$ ; $40 \div 5 = 8$ ; $V = 4{,}2 \times 15 \times 86{,}49 = 5\,448{,}87 \approx 5\,449$ cm³ ; $76 \times 0{,}80 = 60{,}80$ €. Réponses confirmées contre les quatre choix de chaque item.
- Q7 : somme des sept barres du diagramme $= 5\,162\,000$, conforme au total annoncé par l'énoncé.
- Q8 : $5\,162\,000 \div 7 = 737\,428{,}571\ldots$, arrondi à l'unité 737 429 : l'affirmation est exacte **au sens de l'arrondi** ; la solution le précise explicitement.
- Q9 : $286\,000 / 5\,162\,000 \times 100 \approx 5{,}54\,\%$.
- Q10 : $8\,\% \times 5\,162\,000 = 412\,960$ ; $412\,960 - 286\,000 = 126\,960$.
- Q11 à Q17 : $20 \times 80 = 1\,600$ ; lecture graphique 1 900 € (cohérente avec le tarif B affine $900 + 50x$ : ordonnée à l'origine 900 lue sur le graphique de l'annexe 2, pente 50 € par maillot) ; point de bascule $80x = 50x + 900 \Rightarrow x = 30$ ; tableau $80 \times x$ (0, 1 600, 2 400, 4 800 — la valeur 4 800 donnée par le sujet pour 60 maillots est cohérente).
- Q20 à Q23 : $BD = 35 - 15 = 20$ ; $OC = 50 - 22 - 10 = 18$ (conforme au « montrer que » de l'énoncé) ; $OD = 50 - 10 = 40$ ; $AC = 18 \times 20 / 40 = 9$. Contre-vérification par coordonnées : avec B(0 ; 35), O(40 ; 15), la droite (BO) a une pente de $-0{,}5$, d'où A(22 ; 24) et $AC = 24 - 15 = 9$ m. Cohérent.
- Égalité de Thalès (Q22) : la première proposition $\dfrac{OC}{OD} = \dfrac{AC}{BD}$ est la seule des quatre compatible avec la configuration décrite par l'énoncé (A sur [OB], C sur [OD], (AC) ∥ (BD)) ; les trois autres ont été écartées une à une.

## Limites de la source et choix de rédaction

1. **Exercice 4 (Scratch), sens de rotation des blocs « tourner »** : les icônes des blocs du PDF ne sont pas distinguables au rendu (↻ horaire ou ↺ antihoraire). Le sens a été reconstitué à partir de l'annexe 3 : avec l'orientation initiale 90 (vers la droite) et une rotation alternée gauche/droite, les extrémités des programmes 1 et 3 tombent **exactement** sur des croix de la capture (160 ; 80) et (200 ; 120), et le programme 2 entre dans la zone grisée ($y \geq 180$) sans toucher aucune croix. Cette triple coïncidence rend la reconstruction très probable, mais elle reste une interprétation : si les blocs du sujet réel diffèrent, seuls Q18 et Q19 sont à revoir (le reste de l'épreuve est indépendant).
2. **Tracés non fournis en image** : traits de lecture de Q12, droite de Q16, chemins Scratch de Q18 et Q19. Ils sont décrits par les coordonnées de tous les sommets ; aucune figure SVG n'a été produite (le lot demande exactement trois fichiers).
3. **Échelle du diagramme de l'exercice 2** : les valeurs utilisées sont les étiquettes numériques portées sous chaque barre (l'échelle graphique seule ne permettrait pas une lecture aussi précise) ; cela ne change rien aux résultats.
4. **Aucun rapport de jury** n'est disponible pour cette session : le corrigé guidé ne contient aucune citation attribuée au jury ; les blocs `[!JURY]` formulés portent des exigences générales de rédaction, sans guillemets ni attribution.

## Défauts constatés et corrections apportées

- **Bloquants** : aucun.
- **Majeurs** : aucun.
- **Mineurs, corrigés avant écriture** : la moyenne de Q8 n'est pas un entier exact (737 428,571…) — la rédaction distingue quotient exact, arrondi à l'unité et portée de l'affirmation ; la question Q19 aurait pu être rédigée sans les coordonnées des extrémités des programmes 1 et 3 — elles ont été conservées car elles justifient le rejet de ces deux programmes par les croix de l'annexe 3.
- **Questions non traitées de la source** : 0.
