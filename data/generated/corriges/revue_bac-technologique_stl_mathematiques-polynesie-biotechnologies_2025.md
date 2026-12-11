# Revue — Bac technologique STL — Mathématiques — Polynésie Biotechnologies 2025

Relecture du corrigé brut et du corrigé guidé contre le sujet (`data/sources/annales/bac-technologique_stl_mathematiques-polynesie-biotechnologies_2025/sujet.txt`), lu en entier. Aucun rapport de jury de cette épreuve n'est disponible : aucun bloc `[!JURY]` ne cite ni n'attribue de phrase à un rapport ; les attentes formulées sont générales, sans guillemets.

## Contrôles effectués

- **Numérotation** : les 20 questions du sujet (Q1 à Q19, Q20) sont traitées dans l'ordre, avec les titres de parties et sous-parties (1.1 à 1.4, 2.1, 2.2) et les compétences (C1–C6) recopiées ; les deux corrigés comptent 20 `#### Solution`.
- **Q2** : comptes de l'amorce sens 5'-ATGGGGGTGCGCGTCCCAC-3' revérifiés (19 nt ; nA = 2, nT = 3, nG = 8, nC = 6) ; $T_m = 2{\times}5 + 4{\times}14 = 66$ °C, cohérent avec la donnée $T_m$(anti-sens) = 66 °C (recalculée : 2 nt A, 1 nt T, 3 nt G, 12 nt C → 66 °C).
- **Q3** : $T_h = 61$ °C des deux amorces, écart 0 °C ≤ 2 °C : conforme aux formules du document 1.
- **Q15** : inversion de la droite d'étalonnage revérifiée : $(0{,}508 + 0{,}0294)/0{,}0117 = 45{,}93 \approx 46$ mUI·mL⁻¹.
- **Q18** : raisonnement conforme au document 6 (pH du dépôt 4 < pHi 5 → charge positive → cathode → focalisation à pH 5) ; la règle de charge est citée telle quelle du document.
- **Forme** : titre, avertissement, signature identiques dans les deux fichiers ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux ; `### Q<n>` puis `#### Solution` ; indications `[!INDICATION]` avant chaque solution du guidé ; pas de `\begin{align}`, de `\newcommand`, de TikZ ni de matrice ; une seule relation par bloc `$$…$$` ; encodage UTF-8, pas de caractère de contrôle.

## Limites liées à la source

Le sujet extrait en texte ne contient pas le contenu des documents-images. Les lectures suivantes sont des lectures graphiques, avec la méthode donnée dans le corrigé et la limite rappelée en présentation comme en bilan :

| Question | Document | Limite |
|---|---|---|
| Q4 | Document 2 (électrophorégramme) | Le résultat conclu « puits 2 sans bande, puits 3 bande unique à 742 pb » est le résultat attendu par le sujet ; l'image n'est pas lisible en texte. |
| Q6–Q7 | Document 3 (carte du plasmide) | La taille du pcDNA3.1+ (≈ 5 400 pb) se lit sur la carte ; la valeur retenue est celle du vecteur usuel, l'addition avec l'insert (742 pb) est certaine. |
| Q10, Q12 | Document 4 (graphique) | Variations lues ≈ +10 % (érythrocytes) et ≈ +5 % (VO2 max) au jour 28 ; valeurs de lecture graphique, l'équation aux grandeurs du document est appliquée telle quelle. |
| Q17, Q19 | Document 6 (profil FIE) | pHi ≈ 3 (isoforme A endogène) et ≈ 5 (isoforme B recombinante) lus sur l'échelle de pH du profil ; la justification biologique (chaînes sialiques, charges) est indépendante de la lecture. |

Le document 5 (courbe d'étalonnage) fournit son équation en texte : le calcul de Q15 ne dépend d'aucune lecture graphique.

## Erreurs constatées

- **Bloquantes** : aucune.
- **Majeures** : aucune.
- **Mineures** : les quatre lectures graphiques signalées ci-dessus ; le titre d'en-tête retient « Mathématiques » (libellé du slug) alors que la page de garde du sujet porte « Sciences et Technologies de Laboratoire — Biochimie, Biologie et Biotechnologies » ; l'en-tête imposé pour ce lot est conservé tel quel.
