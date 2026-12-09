# Mines-Ponts PSI — Chimie 2018 · Revue du corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

Relecture des deux versions publiées (`corrige-brut_mines-ponts_psi_chimie_2018.md`, `corrige-guide_mines-ponts_psi_chimie_2018.md`) après rédaction. Aucun méta.json n'est produit pour ce lot (consigne explicite).

## Questions traitées

**23/23 questions traitées, dans l'ordre et la numérotation du sujet** (énoncé numéroté 1 à 23 → Q1 à Q23), chacune avec sa `#### Solution` dans le brut et dans le guidé. Aucune question sautée. `questions_non_traitees_source : 0`.

## Vérifications numériques refaites à la relecture

| Question | Résultat | Recalcul de contrôle |
|---|---|---|
| Q3 | ΔfH°(glucose) = −1000 kJ/mol ; ΔrH°(1) = −342 kJ/mol | 6×(−394) + 6×(−242) + 2816 = −1000 ; 2×(−277) + 2×(−394) + 1000 = −342. OK |
| Q5 | ΔcombU° ≈ −1,28×10³ kJ/mol ; ΔcombH° ≈ −1284 kJ/mol (≈ −1,28×10³) | Q = 1000×4,18×20,0 = 83,6 kJ ; n = 3/46 = 6,52×10⁻² mol ; ΔU = −83,6/0,0652 = −1282 kJ/mol ; ΔH = ΔU + (−1)·RT = −1282 − 2,47 = −1284. OK |
| Q6 | ΔcombH° = −1369 kJ/mol | 2×(−394) + 3×(−286) + 277 = −1369. Écart relatif avec Q5 : (1369−1284)/1369 ≈ 6 %. OK |
| Q8 | pH frontière Mn²⁺/Mn(OH)2 = 8,65 | pOH = (12,7 − 2)/2 = 5,35 ; pH = 14 − 5,35 = 8,65. OK |
| Q9 | pH = pKa = 4,8 ; E = 0,037 − 0,06 pH | Nernst : (0,06/4)×4 = 0,06 V/pH. OK |
| Q10 | E°(MnO2/Mn²⁺) ≈ 1,2 V | E(pH=0) lu ≈ 1,3 V ; E° = E − (0,06/2)log(1/C) = 1,3 − 0,06 ≈ 1,2 V (valeur usuelle 1,23 V). OK |
| Q13, Q14 | équations équilibrées | Q13 : H 42 = 42, O 21 = 21, charge +8 = +8. Q14 : charge +3 = +3, O 12 = 12. OK |
| Q16 | n2 ≈ 1,875×10⁻² mol ; C2 = 0,375 mol/L ; C1 = 3,75 mol/L | n(Fe²⁺) = 2,0×10⁻³ ; n(MnO4⁻) restant = 4,0×10⁻⁴ ; consommé = 6,0×10⁻⁴ ; éthanol (2 mL) = 7,5×10⁻⁴ ; C2 = 0,375 ; n2 = 0,375×0,050 = 1,875×10⁻² ; C1 = 3,75. OK |
| Q21 | f.e.m. standard ≈ 1,19 V | 1,23 − 0,037 = 1,193 V. OK |
| Q23 | a ≈ 381 pm ; r ≈ 135 pm | a³ = 412/(6,0×10²³×12,4) = 5,54×10⁻²³ cm³ → a = 3,81×10⁻⁸ cm ; r = a√2/4 ≈ 1,34×10⁻⁸ cm. OK |

## Erreurs trouvées et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q5 | Oubli initial de la conversion ΔU → ΔH (bombe = volume constant) | majeure | Ajout de ΔH = ΔU + Δn(gaz)RT avec Δn(gaz) = −1 (H2O liquide) ; valeur finale −1284 kJ/mol ≈ −1,28×10³ kJ/mol |
| Q6 | State de l'eau : risque de prendre ΔfH°(H2O(g)) = −242 au lieu de H2O(l) = −286 | majeure | Vérifié : −286 kJ/mol utilisé (eau liquide à 298 K dans la bombe) ; piège signalé dans le guidé |
| Q16 | Confusion possible entre la prise d'essai de 2,00 mL et les 50 mL de S2 pour n2 | mineure | n2 rapporté explicitement aux 50 mL de S2 (1,875×10⁻² mol) ; la prise de 2,00 mL ne sert qu'à obtenir C2 ; piège signalé dans le guidé |
| Q23 | Risque de confondre cubique simple (a = 2r) et CFC (√2·a = 4r) | mineure | Relation CFC vérifiée (√2·a = 4r, Z = 4) ; piège signalé dans le guidé |
| Q10 | Lecture graphique arrondie (figure peu lisible) | mineure | Valeur arrondie à E° ≈ 1,2 V avec la valeur usuelle 1,23 V indiquée entre parenthèses |

Bilan de la relecture : **0 erreur majeure restante, 0 erreur mineure restante** après corrections.

## Limites de la source (figures non OCRisées)

L'extraction texte du sujet contient le diagramme E-pH superposé (manganèse/éthanol) et le schéma de la pile sous forme d'images sans texte. Conséquences, traitées sans rien inventer :

- **Q7** : l'affectation des domaines du manganèse est donnée par la chimie standard des six espèces (D.O. de 0 à +VII, précipitation de Mn(OH)2 au-delà de pH ≈ 8,7, manganate stabilisé en milieu basique), déduite des conventions de tracé, et non lue pixel par pixel sur la figure ;
- **Q8** : la numérotation exacte des « espèces 4 et 5 » sur la figure n'est pas lisible ; la frontière verticale du diagramme du manganèse étant **unique** (précipitation Mn²⁺/Mn(OH)2), l'identification est certaine par l'unicité, et l'équation + le pH (8,65) sont calculés ;
- **Q10** : la lecture à pH = 0 est arrondie (E ≈ 1,3 V → E° ≈ 1,2 V, valeur usuelle 1,23 V) ; la méthode (demi-équation, Nernst, correction de concentration) est donnée en entier ;
- **Q17** : la comparaison des potentiels est faite à partir des E° et des pentes du diagramme (E(MnO4⁻/Mn²⁺) ≈ 1,5 V à pH ≈ 0 contre E ≈ 0 V pour CH3COOH/CH3CH2OH) ;
- **Q18** : le schéma de la pile est complété selon l'équation bilan donnée dans l'énoncé (combustion) et la convention électrolyte acide (H⁺ anode → cathode, e⁻ anode → cathode dans le circuit extérieur).

## Contrôle de forme

- En-têtes conformes : `# Mines-Ponts PSI — Chimie 2018 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` ;
- sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide ; questions `### Q1` à `### Q23`, chacune suivie de `#### Solution` ; aucun bloc `[!INDICATION]` dans le brut, au moins une indication `> [!INDICATION]` avant chaque solution du guidé, avec rappels de cours (`#### Compléments de cours`) ;
- taille : brut ≈ 23,0 Ko, guidé ≈ 30,9 Ko, soit **1,35×** le brut (≥ 1,2 requis) ;
- LaTeX : aucune macro interdite (`\begin{align}`, `\newcommand`, TikZ), une seule relation par bloc `$$…$$`, `$$` ouvrants et fermants par paires, pas de matrice hors `pmatrix` (aucune matrice utilisée), aucun caractère de contrôle, UTF-8 sans emoji ;
- exactement trois fichiers écrits dans `data/generated/corriges/_lot/mines-ponts_psi_chimie_2018/` ; **pas de meta.json** (consigne du lot).
