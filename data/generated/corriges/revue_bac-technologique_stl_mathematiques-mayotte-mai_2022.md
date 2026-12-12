# Revue — Bac technologique STL — Mathématiques — Mayotte mai 2022

Relecture du corrigé (brut et guidé) contre le sujet `data/sources/annales/bac-technologique_stl_mathematiques-mayotte-mai_2022/sujet.txt`. Aucun rapport de jury disponible pour cette session (épreuve de baccalauréat technologique, session de Mayotte) : aucun bloc `[!JURY]` ne cite ni n'attribue de propos ; ceux qui figurent dans le guidé énoncent des exigences générales de rédaction, sans guillemets ni attribution.

## Couverture du sujet

| Partie | Questions | Traitées |
|---|---|---|
| Exercice 1 (4 pts, PC et maths) | Q1 à Q7 | oui, 7/7 |
| Exercice 2 (6 pts, PC), parties A et B | Q1 à Q10 | oui, 10/10 |
| Exercice 3 (4 pts, maths, 4 questions au choix sur 6) | Q1 à Q6 | oui, 6/6 (les six, avec le rappel de la consigne « 4 parmi 6 ») |
| Exercice 4-A (6 pts, PC) | Q1 à Q8 | oui, 8/8 |
| Exercice 4-B (6 pts, PC) | Q1 à Q10 | oui, 10/10 |

Les deux options de l'exercice 4 sont traitées ; le brut les sépare par des titres distincts, la méta du sujet ne comporte pas de `meta.json` (consigne de la session : pas de meta.json).

## Vérifications de calcul effectuées

- **Ex1 Q2/Q3** : $k = \ln 2/20 \approx 3{,}5 \times 10^{-2}$ min⁻¹, cohérent avec le coefficient 0,035 du modèle $C(t)$ ; $v(10) = 1{,}05 \times 10^{-2}\,\mathrm{e}^{-0{,}35} \approx 7{,}4 \times 10^{-3}$ mol·L⁻¹·min⁻¹.
- **Ex1 Q6** : contrôle du signe — $v = -C'$ et $v' = -C'' = -3{,}675 \times 10^{-4}\,\mathrm{e}^{-0{,}035t} < 0$ : vitesse strictement décroissante, en accord avec les deux valeurs expérimentales de la Q4 (piège signalé dans le guidé, la donnée $C''(t) > 0$ pouvant faire conclure à tort « croissante »).
- **Ex1 Q7** : $t = \ln 10/0{,}035 \approx 65{,}8$ min → 66 min. **Nuance signalée dans le corrigé** : la date est hors de l'intervalle de modélisation $[0\,;\,50]$ (il reste ≈ 17 % du MTS à $t = 50$ min) ; la question de l'énoncé demandant néanmoins la valeur, elle est donnée comme extrapolation du modèle.
- **Ex2** : $m = 5{,}70$ kg, $P = 55{,}9$ N ; $F_A = 1{,}22 \times 9{,}0 \times 9{,}81 = 107{,}7$ N ; $v_{\lim} = \sqrt{51{,}8/0{,}31} \approx 12{,}9$ m·s⁻¹ ≈ 46 km·h⁻¹ ; 200 km·h⁻¹ = 55,6 m·s⁻¹. Tous les chiffres significatifs revérifiés.
- **Ex3** : tangente $y = -2x - 8$ ; $f(x) = 80\,\mathrm{e}^{-0{,}04x} + 20$ (contrôle en reportant dans (E)) ; $f'(x) = -x\,\mathrm{e}^{-x}$ ; 70 dB ; 10 W·m⁻² ; $I' = I/10$.
- **Ex4-A** : demi-équations équilibrées (H : $8 = 8$ ; O : $2 = 2$ ; charges $+6 = +6$), équation bilan retrouvée identique à $R$ ; $n = 1{,}44 \times 10^{-6}$ mol, $m_{\text{éthanol}} \approx 0{,}10$ mg (cohérent avec les 0,1 mg·L⁻¹ de l'introduction et le sachet de 1,0 L) ; $T = 10{,}2/56 \approx 0{,}18$ g·L⁻¹ ; $m_{\text{air}} = 46/116 \times 0{,}39 \approx 0{,}15$ mg·L⁻¹ → taux ≈ 0,31 g·L⁻¹ > 0,18 g·L⁻¹ déclaré : conclusion « le conducteur ne dit pas la vérité » justifiée et cohérente avec le seuil de 0,2 g·L⁻¹.
- **Ex4-B** : $pK_a = -\log(2{,}57 \times 10^{-9}) \approx 8{,}59$ ; pH sanguin 7,4 < pKa → forme $\mathrm{AH_2^+}$ prédominante ; $m = 5{,}46 \times 10^{-3} \times 0{,}5 \times 10^{-3} \times 183 \approx 0{,}50$ mg ; besoin pour 60 kg = 0,60 mg > 0,50 mg → deux injections (1,0 mg cumulé). Chaîne cohérente Q9 → Q10.

## Limites de la source (figures non lisibles dans le texte extrait)

Le sujet extrait en texte ne contient ni graphique ni schéma. Les questions concernées sont traitées par la méthode, avec la réponse déductible du texte ou du modèle ; aucune valeur n'a été inventée. Gravité : mineure (méthode complète, réponse chiffrée déductible) sauf mention contraire.

| Question | Élément manquant | Traitement | Gravité |
|---|---|---|---|
| Ex1 Q1 | Graphe de $C(t)$ | Lecture à $C(0)/2 = 0{,}15$ mol·L⁻¹, $C(0) = 0{,}30$ confirmé par le modèle de la Q5 ; $t_{1/2} = \ln 2/0{,}035 \approx 19{,}8$ min donne la valeur | mineure |
| Ex1 Q3 | Graphe de $C(t)$ | Méthode de la tangente + valeur recalculée par le modèle ($\approx 7{,}4 \times 10^{-3}$) | mineure |
| Ex2 Q2 (A) | Trois schémas de bilan de forces | Critères de choix énoncés ($F_A > P + f$, frottement vers le bas) ; schéma non reproduit | mineure |
| Ex2 Q9 (B) | Graphe de $v(t)$ | Méthode (comparaison à la droite $v = g\,t$) et ordre de grandeur « quelques secondes, ≈ 5 s » : **estimation indicative**, la valeur exacte dépend du graphe | moyenne (estimation non vérifiable) |
| Ex2 Q10 (B) | Graphe de $v(t)$ | Palier ≈ 55 m·s⁻¹, cohérent avec les 200 km·h⁻¹ = 55,6 m·s⁻¹ annoncés par l'énoncé | mineure |
| Ex3 Q2 | Courbe $c_h$ | Méthode complète (signe de $h$ ↔ sens de variation de $H$) ; les intervalles exacts ne sont pas donnés car non lisibles | moyenne (réponse partielle assumée) |
| Ex4-A Q4–Q5 | Schéma de la pile (annexe 15/15) | Justification par la demi-équation de réduction de $\mathrm{O_2}$ et les conventions de la pile (anode − / cathode +) ; annotations décrites en texte | mineure |
| Ex4-B Q1–Q3 | Formules topologiques de l'adrénaline | Groupes caractéristiques et classement CIP donnés d'après la structure usuelle de l'adrénaline (formule $\mathrm{C_9H_{13}NO_3}$ fournie dans l'énoncé) ; la configuration R/S du stéréoisomère B n'est **pas** affirmée (impossible à lire sans la figure) | moyenne (réponse partielle assumée) |

## Points de forme contrôlés

- En-tête, avertissement et signature identiques dans le brut et le guidé, conformes à la consigne.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers.
- Numérotation `### Q<n>` + `#### Solution` pour chaque question ; épreuve à questions (pas de gabarit rédactionnel).
- Guidé : indication avant chaque solution, rappels de cours en tête de chaque exercice, encadrés `[!METHODE]`, `[!PIEGE]`, `[!JURY]` non systématiques ; taille du guidé supérieure à 1,2 fois celle du brut.
- LaTeX : pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ ; `$$` appariés, une relation par bloc, décimales en `{,}`, pas de matrices (aucune nécessaire) ; pas de caractère de contrôle ; UTF-8, français, sans emoji ; aucune marque ni nom de site dans le contenu.
- Aucun `meta.json` produit (consigne de la session).

## Corrections apportées pendant la rédaction

Aucune erreur majeure détectée après relecture ; deux points de vigilance corrigés au fil de la rédaction :

1. **Ex1 Q6** : première rédaction risquait de conclure « vitesse croissante » à partir de $C''(t) > 0$ ; corrigé en dérivant explicitement la vitesse ($v' = -C'' < 0$), avec un `[!PIEGE]` dédié dans le guidé.
2. **Ex4-A Q8** : la conversion air → sang passe par la proportionnalité explicite (0,1 mg·L⁻¹ ↔ 0,2 g·L⁻¹) ; la valeur intermédiaire exacte 0,155 mg·L⁻¹ a été gardée dans le calcul pour donner ≈ 0,31 g·L⁻¹ (et non un arrondi prématuré à 0,30).

## Synthèse

- Erreurs majeures : 0.
- Erreurs mineures : 0 (les limites listées ci-dessus sont des réponses partielles assumées dues à la source, signalées dans le corrigé lui-même).
- Questions non traitées : 0 (sur 41 questions du sujet, les deux options de l'exercice 4 comprises).
- Estimations graphiques non vérifiables : Ex2 Q9 (durée de validité de la chute libre, ≈ 5 s), lectures graphiques indicatives en Ex1 Q1/Q3 et Ex2 Q10.
