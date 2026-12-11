# Revue — bac-technologique_stl_mathematiques-metropole-la-reunion-biotechnologies_2021

## Contexte

Corrigé **original** : il n'existe pas de copie IA source pour cette épreuve (aucun `copie_*.md` ni `.meta.json` dans `data/generated/copies/`). La présente revue est donc l'auto-vérification du corrigé rédigé, menée contre le sujet `data/sources/annales/bac-technologique_stl_mathematiques-metropole-la-reunion-biotechnologies_2021/sujet.txt` (extraction texte, sans OCR) lu en entier. Aucun rapport de jury de cette session n'était disponible ; aucun bloc `[!JURY]` ne cite donc un rapport — les deux encadrés `[!JURY]` du guidé ne formulent que des exigences générales de rédaction, sans guillemets ni attribution.

## Décisions éditoriales

- **Deux sujets au choix** : le sujet impose de traiter l'intégralité d'un seul des deux sujets. Les deux options sont corrigées, chacune dans la numérotation de son propre sujet (`### Q1` à `### Q14` pour le sujet 1, `### Q1` à `### Q13` pour le sujet 2), la Présentation et le Bilan étant communs. La présentation précise que le candidat n'en traite qu'un, pour ne pas laisser croire que les deux s'additionnent.
- **Épreuve à questions** : gabarit à questions (pas de gabarit rédactionnel) ; les questions de synthèse (Q14 du sujet 1, Q13 du sujet 2) sont traitées comme réponses argumentées complètes dans les deux versions.
- **Schémas** : aucun SVG produit (aucune figure du sujet n'était indispensable au raisonnement) ; les deux schémas demandés (Q9 du sujet 1 : édifice moléculaire sur le cône ; Q12 du sujet 2 : cycle de l'azote) sont restitués en blocs `text` que le lecteur reproduit sur sa copie.

## Vérifications par question

| Question | Résultat du corrigé | Contrôle |
|---|---|---|
| S1 Q1 | 3 équations dans l'ordre (libération, réduction, complexation) ; réducteur = acide ascorbique, chromogène = Ferène-S | Conforme au principe du doc 1 ; bilan redox équilibré (charges et atomes) |
| S1 Q3 | $\mathrm{2\,Fe^{3+}+C_6H_8O_6 \rightarrow 2\,Fe^{2+}+C_6H_6O_6+2\,H^+}$ | 2 e⁻ échangés, équilibré |
| S1 Q4 | 81,2 µmol·L⁻¹ | $\frac{0,458}{0,202}\times 35{,}8 = 81{,}17$ ; 3 chiffres significatifs comme les données |
| S1 Q5 | 4,53 mg·L⁻¹ | $81{,}17\times10^{-6}\times 55{,}8 = 4{,}53\times10^{-3}$ g·L⁻¹ — **retombe exactement sur la valeur donnée par l'énoncé**, ce qui valide l'équation aux grandeurs reconstruite |
| S1 Q6 | ~2,7 × la limite supérieure homme | $4{,}53/1{,}67 = 2{,}71$ |
| S2 Q1–Q2 | Bilan $\mathrm{NO_2^- + \tfrac12 O_2 \rightarrow NO_3^-}$ | 2 e⁻ ; cohérent avec le doc 1 (donneur = nitrite, accepteur = O₂) |
| S2 Q3 | $\Delta_r G'° = -77$ kJ·mol⁻¹ | $-2\times 96\,500\times 0{,}40 = -77\,200$ J·mol⁻¹ |
| S2 Q4 | Couplage possible : 77 > 30 (et > 60 pour 2 ATP) | Inégalité vérifiée par le calcul |
| S2 Q7 | $3{,}8\times10^{7}$ microalgues·mL⁻¹ | $\frac{380}{10\times10^{-5}}\times10$ ; 0,01 µL = 10⁻⁵ mL ; arrondi à 2 chiffres significatifs comme l'exige le doc 4 ; dans l'intervalle [3,6 ; 4,4]×10⁷ de l'étiquette |
| S2 Q8 | ≈ 1,1 mL | $\frac{4\times10^4\times1000}{3{,}8\times10^7} = 1{,}05$ mL, arrondi à 2 chiffres significatifs |
| S2 Q9 | Besoins 3 000 L couverts ; 4 000 L non (lipides 84 > 68 g) | $650\times0{,}105 = 68{,}25$ g ; $650\times0{,}027 = 17{,}55$ g |
| S2 Q11 | 96 mg·L⁻¹, dans [40 ; 120] | $(0{,}383+0{,}001)/0{,}004 = 96$ exact |

Aucune question n'a été sautée ; chaque question est traitée dans le brut comme dans le guidé.

## Limites de la source (extraction texte sans OCR)

1. **Document 1 (sujet 1), équation aux grandeurs** : illisible dans l'extraction. Reconstruite sous la forme $c_{\text{éch}} = \frac{\Delta A_{\text{éch}}}{\Delta A_{\text{ét}}}\times c_{\text{ét}}$ à partir de la procédure (blanc, étalon, dosage traités identiquement) et des données. **Contrôle décisif** : le calcul Q4 → Q5 retombe exactement sur le 4,53 mg·L⁻¹ fourni par l'énoncé, et le Q4 donne 81,2 µmol·L⁻¹, physiologiquement cohérent avec une surcharge martiale. La reconstruction est donc certaine.
2. **Document 3 (cône ELFA)** : le schéma du cône est une image ; seule sa légende est exploitable (rôles des puits 1, 5, 6–8, 10). Les questions Q7–Q11 ne dépendent que de cette légende : aucune limite de fond. La convention retenue (anticorps de capture immobilisés sur le cône, conjugué marqué au puits 5) est celle décrite par la légende et par le texte du principe.
3. **Document 4 (PCR)** : schéma image sans texte. Les trois étapes demandées en Q12 sont restituées de connaissances de programme (dénaturation ~95 °C, hybridation des amorces, élongation par l'ADN polymérase thermostable) ; aucune donnée chiffrée du schéma n'était nécessaire.
4. **Document 5 (séquence HFE)** : la séquence est une image, mais les positions des ponts disulfures (C124–C187, C225–C282) sont données en texte dans le document : la Q13 ne dépend que de cette donnée, pleinement exploitable.
5. **Documents 6 et 7** : textes complets, exploités en entier pour les synthèses (Q14 du sujet 1, Q13 du sujet 2).

## Défauts relevés et traitement

- **Aucune erreur de fond détectée** lors de la relecture croisée brut/guidé/sujet (calculs revérifiés ci-dessus).
- Chiffres significatifs : Q4 et Q5 (sujet 1) donnés à 3 chiffres (données à 3 chiffres) ; Q7 et Q8 (sujet 2) à 2 chiffres, comme l'exige explicitement le document 4.
- Vocabulaire contrôlé : « réducteur » appliqué à l'acide ascorbique (espèce qui réduit, s'oxyde) — le piège est signalé dans le guidé ; « antigène » réservé à la ferritine ; « chromogène » au Ferène-S.
- Les seules marges d'interprétation (puits 1 du témoin négatif : eau déminéralisée ou tampon ; nom du genre nitrosant : *Nitrosomonas*) sont des choix standard de programme, signalés comme tels dans le corrigé.

## Conclusion

Défauts bloquants : 0 · défauts majeurs : 0 · défauts mineurs : 0 · questions non traitées : 0 (sur les deux options). Les limites sont uniquement documentaires (schémas images, équation aux grandeurs reconstruite et contrôlée) et toutes sont signalées dans les corrigés eux-mêmes. Publication possible en l'état.
