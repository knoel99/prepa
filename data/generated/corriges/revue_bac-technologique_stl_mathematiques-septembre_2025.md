# Revue — Bac technologique STL, Mathématiques (septembre) 2025 (aquaponie)

Relecture du corrigé (brut et guidé) contre le sujet `data/sources/annales/bac-technologique_stl_mathematiques-septembre_2025/sujet.txt` (extraction texte, 9 pages). Pas de rapport de jury disponible pour cette épreuve : aucun bloc `[!JURY]` ne cite ou n'attribue de propos de jury, les deux blocs du guidé énoncent des exigences générales de rédaction sans attribution.

## Vérifications effectuées

- **Q9 (Tm)** : comptages de nucléotides refaits base à base ; amorce antisens A (18 nt : nA+T = 9, nG+C = 9) → Tm 54 °C ; amorce antisens B (21 nt : nA+T = 10, nG+C = 11) → Tm 64 °C. Contrôle de cohérence : la formule de Wallace appliquée à l'amorce sens redonne bien les 56 °C fournis par le document 5 — la méthode et les comptages sont validés par le sujet lui-même.
- **Q4–Q5 (redox)** : demi-équations équilibrées (atomes, charges) et bilan global de la nitrification recomposé (NH4+ + 2 O2 → NO3- + 2 H+ + H2O) : cohérent avec l'équation de nitritation donnée au document 2 et la neutralité protonique du bilan de nitratation. Conclusion pH : baisse, justifiée par la production nette de protons.
- **Q10–Q12 (protocole)** : fenêtre d'hybridation recomputée à partir des trois conditions du document 5 (T < Tm, écart ≤ 4 °C) → [52 ; 54[ °C, ce qui invalide les protocoles C et D (55 °C) et valide A et B ; temps d'élongation théorique 297/1000 min ≈ 18 s → 30 s suffisant, choix du protocole B fondé sur la durée minimale. Chaîne de dépendance Q9 → Q10 → Q11 → Q12 vérifiée.
- **Q1–Q3** : justifications appuyées exclusivement sur les données du document 1 (quantité importante de bactéries, toxicité de NH4+ et NO2-) et le cycle décrit ; aucun mécanisme extérieur ajouté.
- **Q17** : chaque argument est traçable dans le document 7 (texte FAO ou cas BioTech) ; aucune référence extérieure, aucun chiffre inventé (le « −50 % d'engrais » est une citation du texte BioTech, reproduite sans guillemets).
- **Forme** : en-tête, avertissement et signature conformes ; sections `Présentation du sujet` et `Bilan` présentes dans les deux fichiers ; 17 questions numérotées Q1–Q17, une `#### Solution` chacune, dans les deux corrigés ; une relation par ligne de bloc `$$…$$` ; pas de `\begin{align}`, `\newcommand`, tikz, ni de caractère de contrôle ; encadrés uniquement dans le guidé.

## Limites liées à la source (documents figure-only)

La source texte ne contient pas les figures ; les limites suivantes sont signalées dans les deux corrigés, à l'emplacement concerné :

| Question | Document | Limite | Traitement |
|---|---|---|---|
| Q1–Q3 | Document 1 (cycle de l'azote) | Schéma absent du texte | Les données textuelles du document (sulfate d'ammonium, quantité de bactéries, toxicité) suffisent aux justifications ; la lecture graphique du cycle n'est pas sollicitée. |
| Q6 | Document 3 (courbes biomasse/pH) | Courbes illisibles | Méthode de lecture donnée (seuil 25 % de l'optimum, bornes par intersections) ; valeurs numériques des bornes **non fournies**, à lire sur le sujet original. |
| Q7 | Document 3 | Courbes illisibles | Réponse donnée comme intersection des deux intervalles de Q6 ; le raisonnement est complet, les bornes chiffrées manquent. |
| Q8 | Document 4 (tableau, texte lisible) | Aucune | Choix argumenté depuis le tableau ; le pH de référence renvoie à l'intervalle de Q7, dont dépend le choix chiffré final. |
| Q13–Q14 | Document 6 (gel, bandelette) | Photographie du gel illisible ; le tableau de la bandelette, lui, est textuel et fiable | Lecture du gel donnée comme **lecture attendue** (puits 1 : bande à 297 pb ; puits 2 : absence ; puits 3 : absence ; puits 4–7 : présence précoce), cohérente avec le plan des dépôts et la logique du dispositif ; signalé en marge dans les deux corrigés. |

Aucune valeur graphique n'a été inventée : là où la lecture était nécessaire (Q6, Q7, puits 4–7), le corrigé donne la méthode et la lecture attendue, avec la limite signalée.

## Erreurs et points de vigilance

- **Mineur (Q14)** : la lecture « gène détecté dès J+0/J+7 » est une inférence de la conception du dispositif, pas une lecture directe de l'image ; le guidé et le brut le signalent. Si le gel original montrait une bande absente au puits 4, ajuster la chronologie, sans changer l'argument de la Q15 (le décalage avec J+21).
- **Mineur (Q8)** : le couple de souches proposé (*N. europaea* + *N. winogradskyi*) est une réponse parmi d'autres défendables ; une variante (*N. cryotolerans*) est indiquée et une contre-exemple (*N. stercoris* + *N. agilis*) écarté avec justification. Tout couple une-*Nitrosomonas* + un-*Nitrobacter* aux optima compatibles avec l'intervalle de Q7 est recevable.
- **Aucune erreur bloquante relevée** : calculs vérifiés (Tm, temps d'élongation, bilan redox), numérotation du sujet respectée, aucune question sautée.
