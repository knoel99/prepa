# CCINP MP — Physique-chimie 2017 · Revue du corrigé

*Relecture du corrigé rédigé par IA (brut et guidé) — session mistral-large-4 high, vitesse non renseignée.*

## Périmètre

Relecture des deux fichiers publiés pour l'épreuve CCINP MP Physique-chimie 2017 (slug `ccinp_mp_physique-chimie_2017`) : `corrige-brut_ccinp_mp_physique-chimie_2017.md` et `corrige-guide_ccinp_mp_physique-chimie_2017.md`, 48 questions (Q1–Q48), quatre parties indépendantes. Aucun `meta.json` n'est produit dans ce lot. Aucun rapport de jury de la session 2017 n'a été consulté : aucun bloc `[!JURY]` n'est cité, et aucun bloc `[!JURY]` n'apparaît dans le guidé.

## Limites de la source (extraction texte sans OCR fiable)

Le sujet `data/sources/annales/ccinp_mp_physique-chimie_2017/sujet.txt` est une extraction texte où vecteurs, exposants et fractions sont dégradés et où les figures 1 à 7 (trajectoire, portrait de Tartaglia, angle optimal, trajectoires de plombs, diagramme E-pH, système diphasé, courbe de solidification) sont des images sans texte. Conséquences, traitées sans rien inventer :

| Question | Élément illisible ou dégradé | Traitement retenu |
|---|---|---|
| Q14 | « distance pour atteindre une vitesse 10 $v_\infty$ » : le « 10 » est incohérent avec les valeurs du tableau (275 m et 140 m). | Interprété comme $d = D\ln(v_0/v_\infty)$, distance au bout de laquelle $v = v_\infty$ : on retrouve 273 m ≈ 275 m (n° 1) et 140 m (n° 10). L'artefact est signalé dans le corrigé (piège du guidé) et ici. |
| Q22 | Formule de $\theta_{max}$ partiellement dégradée ; figure 3 (courbe $\theta_{max}$/log$(v_0/v_\infty)$) image sans texte. | Formule interprétée sous la forme standard $\theta_{max} \approx \arctan\sqrt{\frac{2\sqrt{2}(v_0/v_\infty)^2}{[1+2\sqrt{2}(v_0/v_\infty)^2]\ln[1+2\sqrt{2}(v_0/v_\infty)^2]}}$ ; valeurs 22°/22°/21°, cohérentes avec le maximum direct de la formule de portée de Q21 (~22–23°). Aucune valeur lue « sur la figure » n'est annoncée comme telle. |
| Q23 | Figure 4 (trajectoires des plombs n° 1, 5, 10) image sans texte. | Portées maximales évaluées par la formule de Q21 à $\theta_0 = \theta_{max}$ : ≈ 270, 220, 140 m ; la figure n'est pas reproduite et aucune coordonnée graphique n'est inventée. |
| Q34 | Figure 5 (diagramme E-pH) image ; les valeurs 1,33 V et –0,25 V sont lisibles mais les frontières exactes non. | Réactions déduites des couples standard usuels ($E^\circ(\mathrm{Pb^{2+}/Pb}) \approx -0{,}13$ V, $E^\circ(\mathrm{H^+/H_2}) = 0$ V, $E^\circ(\mathrm{O_2/H_2O}) = +1{,}23$ V), cohérentes avec la position du domaine de Pb sur le diagramme. |
| Q48 | Figure 7 (courbe de solidification) image sans texte. | Commentaire qualitatif standard (palier à 323 °C, surfusion, récalescence), sans valeur chiffrée lue sur la figure. |
| Q1–Q3, Q11, Q19, Q24, Q40–Q45 | Notations vectorielles et fractions dégradées dans l'extraction. | Formules rétablies dans leur forme standard (traînée $-\frac{1}{2}\rho_a S C_D v\vec{v}$, $v_\infty = \sqrt{2mg/(\rho_a\pi R^2 C_D)}$, $D = v_\infty^2/g$, $G(r)$ à termes en $r^3$ et $r^2$) ; chaque forme est cohérente avec les valeurs numériques du sujet (tableaux 1 et 2). |

## Choix de rédaction assumés

- **Q8** : portées et hauteurs du tableau 1 évaluées à $\theta_0 = 45°$ (angle de portée maximale, Q7) : $X_M = v_0^2/g \approx 15$ km et $H_M = v_0^2/(4g) \approx 3{,}7$ km, identiques pour les trois plombs dans le modèle gravitaire.
- **Q16** : l'énergie de référence est celle de deux plombs n° 1 à 40 m ($2 \times 13{,}5$ J = 27 J), d'où ≈ 6 plombs n° 5 et ≈ 60 plombs n° 10 ; la portée utile est reliée à $D$ via $E_c(x) = E_c(0)\mathrm{e}^{-2x/D}$.
- **Q24** : pour $T > 1\,161$ K, on a pris PbS solide et PbO liquide (grillage à 1 273 K < 1 387 K), avec le saut de fusion de PbO ; les valeurs pour $T < 1\,161$ K sont aussi données à titre de comparaison.
- **Q32** : le bilan adiabatique fait intervenir les $C_p^\circ$ à 1 273 K ; le diazote, inerte et présent des deux côtés, se compense exactement.
- **Q36** : solubilité exprimée en mol/L puis convertie avec $M(\mathrm{Pb}) = 207{,}2\ \mathrm{g\cdot mol^{-1}}$ ; le minimum ($pH \approx 9{,}8$, $s_{min} \approx 7{,}2\times 10^2\ \mu\mathrm{g\cdot L^{-1}}$) dépasse la norme de potabilité (10 µg/L) : c'est le résultat du calcul avec les seuls équilibres donnés, signalé comme tel.
- **Q42, Q46** : $T_f = 323\ °\mathrm{C} = 596$ K (cohérent avec les 596 K de la partie II) ; enthalpie de fusion massique $\Delta_{fus}H^\circ/M = 4\,810/0{,}2072 \approx 23\,215\ \mathrm{J\cdot kg^{-1}}$.

## Vérifications effectuées

- **Numériques recalculés** : tableau 1 — $m_5 = 0{,}16$ g, $v_\infty = 33/29/22\ \mathrm{m\cdot s^{-1}}$, $X_M = 14{,}7$ km, $H_M = 3{,}68$ km ; tableau 2 — $D = 112/84/49$ m, $v_0/v_\infty = 11{,}5/13{,}2/17{,}4$, $d = 273/217/140$ m, $v_u = 266/236/168\ \mathrm{m\cdot s^{-1}}$, $E_c = 13{,}4/4{,}5/0{,}45$ J (les cases données 110, 50, 11, 17, 275, 140, 270, 170, 13,5, 0,45 sont retrouvées aux arrondis près) ; Q21 — $X_M(16°) = 268/213/137$ m ; Q22 — $\theta_{max} = 22{,}3/21{,}9/21{,}1°$ ; Q28 — $\Delta_r G^\circ(1\,273) = -289$ kJ/mol, $K_1^\circ = 7{,}5\times 10^{11}$ ; Q33 — $\Delta_r G_2^\circ(873) = -138{,}8$ kJ/mol, $K_2^\circ = 2{,}0\times 10^8$ ; Q32 — $\Delta C_p = -7{,}9\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$, $T_f \approx 5{,}0\times 10^4$ K ; Q36 — $pH_{min} = 9{,}77$, $s_{min} = 3{,}49\times 10^{-6}$ mol/L = 724 µg/L ; Q41 — $\Delta_{fus}S^\circ = 8{,}07\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ ; Q46 — $r_c = 54{,}8/90{,}5$ nm à 285/300 °C, $+\infty$ à 323 °C.
- **Cohérence Q2/Q19** : la même $v_\infty$ sert de seuil poids/traînée (Q2, Q10) et de vitesse limite de chute (Q19) — vérifié.
- **Cohérence Q43–Q45** : signe de $g_s^\circ - g_l^\circ$ négatif sous $T_f$ (phase solide stable), d'où un maximum de $G(r)$ en $r_c$ et le critère $r \geq r_c$ — vérifié.
- **Forme** : en-têtes conformes (`# CCINP MP — Physique-chimie 2017 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; numérotation `### Q1` … `### Q48` complète, chaque question suivie de `#### Solution` ; `> [!INDICATION]` avant chaque solution du guidé ; aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ, matrices en `pmatrix` (aucune matrice utilisée ici), blocs `$$` par paires avec une seule relation par ligne, aucun caractère de contrôle ; taille du guidé = 1,27 × celle du brut (33 441 octets contre 26 354).

## Erreurs trouvées à la relecture et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q14 | Lecture initiale « 10 $v_\infty$ » incohérente avec le tableau | mineure | Interprétation retenue $d = D\ln(v_0/v_\infty)$ (vérifiée sur les deux valeurs données), artefact signalé dans le guidé et ici. |
| Q22 | Formule de $\theta_{max}$ dégradée dans l'extraction | mineure | Forme standard retenue, valeurs cohérentes avec le maximum de la formule de Q21 ; limite signalée. |
| Q42 | Risque d'erreur de signe sur $g_s^\circ - g_l^\circ$ sous $T_f$ | majeure (potentielle) | Signe vérifié : sous $T_f$, $g_l > g_s$ (solide stable), donc $g_s^\circ - g_l^\circ < 0$ ; la barrière de germination de Q44–Q45 repose sur ce signe. |
| Q8, Q14 | Risque d'inventer des différences de portée entre plombs (tableau gravitaire) | mineure | $X_M$ et $H_M$ laissées identiques pour les trois n° (indépendance en $R$ dans le modèle gravitaire), notée explicitement. |
| Forme | Vérification des règles LaTeX et de la taille | — | Voir ci-dessus ; ratio guidé/brut = 1,27 ≥ 1,2. |

## Questions non traitées ou traitées avec limite

Aucune question n'est sautée (48/48 dans le brut et dans le guidé). Les questions appuyées sur des éléments illisibles de la source (Q14 partiellement, Q22, Q23, Q34, Q48, et les figures 1–7) sont traitées par la méthode avec la réponse déductible des formules ou des données de l'énoncé ; aucune valeur chiffrée tirée d'une figure non OCRisée n'a été inventée.

**Décompte.** erreurs_majeures : 0 ; erreurs_mineures : 2 (artefacts de l'extraction signalés, aucune erreur de calcul) ; questions_non_traitees_source : 0.
