# Revue — CCINP MP — Sciences industrielles 2022

## Périmètre

Les 42 questions du sujet (Q1 à Q42) figurent dans les deux versions (brut et guidé), dans la numérotation exacte du sujet, avec les titres de parties. La source disponible est l’extraction textuelle du sujet (16 pages) et du document réponse (DR1 à DR5, D6). Aucun rapport de jury ni corrigé officiel n’est fourni. L’épreuve est une épreuve à questions (gabarit « questions ») : pas de méta produite ici, le brut contient les réponses seules et le guidé les indications repliées avant chaque `#### Solution`.

## Questions limitées par la source

| Questions | Élément manquant (image non OCRisée) | Méthode et résultat conservés |
|---|---|---|
| Q1 | Schéma du DR1 (cases à compléter) | Chaîne structurelle déduite de l’IBD figure 4 et du bdd figure 3 : composants et flux I/E/M |
| Q5 | Diagrammes d’états figures 6–7 (gardes, transitions, actions) | Chronogramme rejoué événement par événement à partir du texte (événements, actions, after(1 s)/after(3 s), calcul moyenne Pu) ; table t = 0…14 s ; lecture littérale : `défaut` remis à 0 seulement sur ON |
| Q10–Q13 | Tracés des figures 9, 11 (points, courbes n = 20/100/1000) | Code `plt.plot(P,u,'o')` + droite ; formule de la moyenne glissante appliquée en Q11 ; influence de n décrite qualitativement (lissage vs retard) |
| Q16 | Courbes de la figure 12 (f = 20/100/300 Hz) | Influence de f via τ = 1/(2πf) décrite qualitativement |
| Q22 | Schéma-bloc du DR4 (blocs grisés) | Blocs déduits des équations du moteur et de la charge ramenée : 1/(Rm+Lm p), Kc, Ke, 1/(Jeq p), Rg λ, Cr = Rgλ(Pex+Pu−Fu→ec) |
| Q28 | Grille vierge du DR5 (axes −80…−140 dB, 90…−180°, 10⁰…10⁴ rad/s) | Tracés caractérisés analytiquement : palier −95,4 dB, cassures à ω0 = 218 et ωz ≈ 286 rad/s, pentes −40 puis −20 dB/déc, gain réel −97,7 dB à ω0, phase −180° → −270° (≡ +90°) ; courbes réelles données par les formules de GdB et φ |
| Q39, Q41 | Courbes de la figure 17 (échelle, graduations du zoom) | Justification du contre-poids (T_mou ≈ 0 ⇒ adhérence impossible) ; Ptot ≈ 1393 N ; lecture α_min ≈ 230–232° pour T_mou = 40 N, validation du choix 232° ; valeur f ≈ 0,87 extraite des courbes à titre indicatif |

## Points vérifiés et réserves d’interprétation

- **Q4 :** la forme proposée dans l’énoncé (`v(Fm) = vmax·u(Fm − 0,05Pu) ± …`) est incohérente avec la figure 5 (v = vmax pour Fm faible) ; on a retenu la combinaison linéaire cohérente avec la figure 5, en notant l’équivalence $u(0{,}05P_u-F_m)=1-u(F_m-0{,}05P_u)$. Vérification par morceaux incluse.
- **Q5 :** deux interprétations possibles du diagramme d’états (do de l’état « pesée » vs do des phases ; remise à zéro de `défaut`). Lecture retenue : leds des phases pendant la mesure, leds 2,3,4 vert en attente, toutes les leds rouge en défaut / vert en bonne pesée, `défaut=1` conservé jusqu’au prochain ON. La pesée de [8 s, 11 s] est bonne (utilisateur suspendu depuis t = 5 s), la première est en défaut (remonté à t = 2 s ⇒ Pu < Fmin).
- **Q21–Q27 (cohérence numérique contrôlée) :** avec Je ≈ 2,11×10⁻⁴ kg·m² et m_u = 130 kg, Jeq ≈ 3,5×10⁻⁴ kg·m², d’où ω0 = √(KeKc/(LmJeq)) ≈ 218 rad/s et z ≈ 0,65 : on retrouve exactement l’expression numérique de Hpert donnée par l’énoncé (K ≈ 1,7×10⁻⁵, τz ≈ 3,5×10⁻³ s). Le signe − de Hpert (définition −V/Fu→ec) est conservé et signalé pour la phase de Bode.
- **Q23 :** Jg = 62,628 kg·mm² converti en 62,628×10⁻⁶ kg·m² ; Jr est déjà ramené à l’arbre de sortie, d’où Je = Jm + (Jr + Jg)λ².
- **Q29–Q30 :** la sollicitation « barreaux » est modélisée comme une perturbation périodique de fréquence v/e = 1 Hz ; l’amplitude de fluctuation Δv = |H|ΔF est calculée pour ΔF = Pu ≈ 1275 N (cas le plus défavorable), ce qui borne la réponse.
- **Q31–Q38 :** signes discutés et fixés — T décroît du brin tendu vers le brin mou (dT = −fT dθ), d’où T(θ) = Ptot·e^{−f(θ−θmin)} et Ct = Rg·Ptot(1−e^{−fα}), cohérents avec la figure 17 (T_mou < T_tendu).
- **Q40–Q41 :** masse du contre-poids = 4 kg + 2 m × 0,07 kg/m = 4,14 kg ⇒ T_mou ≈ 40,6 N ≈ 40 N (cohérent avec la figure 17) ; Ptot = (130 + 12) × 9,81 ≈ 1393 N (la Q41 annonce m_e = 12 kg, arrondi des 11,5 kg de la partie III — valeur de la Q41 retenue).
- **Q42 :** justification qualitative (irréversibilité = blocage en cas de perte d’alimentation), conforme à l’exigence 1.3.

## Compteurs

Le compteur de source dénombre les questions dont au moins un résultat demandé ne peut pas être restitué fidèlement avec l’extraction texte seule (méthode et réponse déductible du texte données, lecture graphique ou schéma image non remplaçable) : Q1, Q5, Q10–Q13, Q16, Q22, Q28, Q39, Q41. Il ne s’agit pas de questions omises — les 42 questions sont traitées dans les deux corrigés.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 9
