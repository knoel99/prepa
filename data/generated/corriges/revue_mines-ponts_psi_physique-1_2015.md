# Mines-Ponts PSI — Physique 1 2015 · Revue du corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Portée et méthode de relecture

Relecture des deux corrigés (brut et guidé) de l'épreuve Mines-Ponts PSI — Physique 1 2015, « Aspects de la propulsion spatiale », produits à partir de `data/sources/annales/mines-ponts_psi_physique-1_2015/sujet.txt` (extraction texte du PDF de 6 pages, **sans OCR**). Les 30 questions ont été revérifiées une à une : cohérence physique, signes, unités, applications numériques recalculées à 3 chiffres significatifs (consigne de l'énoncé), et conformité aux règles de forme (en-têtes, sections, numérotation, blocs `$$` à une relation par ligne, aucun caractère de contrôle).

## Limites de la source

- Le fichier `sujet.txt` est une extraction texte sans OCR. Les deux figures de l'énoncé — figure 1 (schéma de la fusée au décollage) et figure 2 (schéma du moteur ionique à grille accélératrice) — n'ont aucun contenu textuel exploitable. Ce sont des **schémas de principe** : aucune question ne demande d'y lire une valeur, un graphe ou un tableau. **Aucune réponse du corrigé ne dépend d'une figure** ; rien n'a été inventé pour compenser.
- Les notations de l'énoncé ont été reprises telles quelles (vecteurs en flèche, complexes soulignés, $D_m$, $u$, $I_s$, $V_a$, $\omega_p$, $\omega_c$). Parmi les constantes de la liste de données, seule $h$ est utilisée (Q22) ; $k$ (Boltzmann) ne sert à aucune question. Aucune donnée de l'énoncé n'est contradictoire avec les réponses.

## Erreurs trouvées et corrections apportées

| Question | Nature | Gravité | Correction apportée |
|---|---|---|---|
| Q2 | Signe de $dm$ dans le bilan de quantité de mouvement | majeure (si $dm>0$, la poussée change de signe) | $dm = -D_m dt < 0$ explicité dès la Q1 ; équation (1) retrouvée avec $+D_m u$ |
| Q7 | Masse de départ du second étage (34 t au lieu de 24 t si l'on oublie le largage) | majeure (12,7 km/s vs 9,04 km/s inversés) | largage des 10 t de structure de l'étage 1 explicité entre les deux combustions ; piège signalé dans le guidé |
| Q10 | Forme de $\eta$ | mineure | vérification du passage $\eta = x/(x+\frac12(x-1)^2) = 2x/(1+x^2)$, $x = v/u$ |
| Q14 | Masse molaire du gaz éjecté | majeure si autre valeur | réaction stœchiométrique H₂ + ½O₂ → H₂O, donc $M = 18$ g/mol justifié explicitement |
| Q16 | Signe de la conductivité complexe | mineure | convention $e^{+i\omega t}$ de l'énoncé → $\sigma = -i\,ne^2/(m_e\omega)$ ; piège noté dans le guidé |
| Q17 | Signe dans la relation de dispersion | majeure si faux | re-vérifié : $k^2c^2 = \omega^2 - \omega_p^2$ (propagation si $\omega>\omega_p$) |
| Q21 | Expression de $n_{max}$ | mineure | $\omega_p = \omega_c$ avec $\omega_c = eB_0/m_e$ donne $n_{max} = \varepsilon_0 B_0^2/m_e$ |
| Q25–Q26 | Unités (mm vs m) dans Child-Langmuir | majeure si non converti | conversion SI imposée avant tout calcul ; $F \approx 4{,}26\times10^{-3}$ N |
| Q26 | Cohérence croisée $P = IV_a$ | mineure | $P = \frac12 D_m v_s^2 = IV_a \approx 68{,}4$ W, utilisée comme contrôle |
| Q29 | Signe de $\Delta E_m$ | majeure si positif | $E_m(r)$ croissante, $dr = -\Delta h < 0$ → $\Delta E_m < 0$ ; piège noté dans le guidé |
| Q30 | Comparaison des forces | majeure si inversée | $F_f \approx 5{,}34\times10^{-4}$ N $\ll F_{moteur} \approx 4{,}26\times10^{-3}$ N (rapport ~8) |

Aucune erreur majeure restante après relecture ; **questions non traitées : 0** (les 30 questions ont une `#### Solution` dans le brut et dans le guidé).

## Vérifications numériques recalculées (3 chiffres significatifs)

- Q4 : $I_s = u/g = 4000/9{,}81 \approx 408$ s (chimique).
- Q7 : $\Delta V_1 = 4{,}00\ln(134/34) \approx 5{,}49$ km/s ; $\Delta V_2 = 4{,}00\ln 6 \approx 7{,}17$ km/s ; total $12{,}7$ km/s ; mono-étage $4{,}00\ln(134/14) \approx 9{,}04$ km/s.
- Q8 : $m_{c1} = 500(e^{1{,}25}-1) \approx 1{,}25\times10^3$ kg ; $m_{c2} = 500(e^{0{,}25}-1) \approx 142$ kg.
- Q14 : $v_{max} = \sqrt{7\times8{,}31\times3{,}0\times10^3/0{,}018} \approx 3{,}11\times10^3$ m/s ; $I_s \approx 317$ s.
- Q19 : $\omega_c = 1{,}60\times10^{-19}\times0{,}20/9{,}11\times10^{-31} \approx 3{,}51\times10^{10}$ rad/s ($f_c \approx 5{,}59$ GHz).
- Q21 : $n_{max} = 8{,}85\times10^{-12}\times0{,}04/9{,}11\times10^{-31} \approx 3{,}89\times10^{17}$ m⁻³.
- Q22 : $E_{ph} = h\omega_c/2\pi \approx 3{,}70\times10^{-24}$ J $\approx 2{,}3\times10^{-5}$ eV $\ll 12{,}0$ eV.
- Q26 : $\mu = 0{,}131/6{,}02\times10^{23} \approx 2{,}18\times10^{-25}$ kg ; $F \approx 4{,}26\times10^{-3}$ N ; $v_s \approx 3{,}21\times10^4$ m/s ; $I \approx 97{,}7$ mA ; $D_m \approx 1{,}33\times10^{-7}$ kg/s ; $m_{Xe}(90\ \text{j}) \approx 1{,}03$ kg ; $P = IV_a \approx 68{,}4$ W.
- Q29 : $\Delta E_m \approx -2{,}24\times10^4$ J par révolution (pour $\Delta h = 20$ m, $r = 6{,}67\times10^6$ m).
- Q30 : $v \approx 7{,}73\times10^3$ m/s, $T \approx 5{,}42\times10^3$ s, $P_{frottement} \approx 4{,}12$ W, $F_f \approx 5{,}34\times10^{-4}$ N ; rapport $F_{moteur}/F_f \approx 8$.

## Contrôle de forme

- Trois fichiers exactement dans `data/generated/corriges/_lot/mines-ponts_psi_physique-1_2015/` (brut, guidé, revue), pas de `meta.json`.
- En-têtes conformes (`# Mines-Ponts PSI — Physique 1 2015 · Corrigé` / `· Corrigé guidé`, avertissement en italique, ligne `**Rédaction** · mistral-large-4 high · vitesse non renseignée`).
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ; 30 questions `### Q1` à `### Q30`, chacune suivie de `#### Solution` dans les deux fichiers ; dans le guidé, au moins un bloc `> [!INDICATION]` avant chaque solution, rappels de cours (« Compléments de cours ») après chaque partie, blocs `[!METHODE]`/`[!PIEGE]` non systématiques.
- Taille du guidé (28,7 Ko) ≥ 1,2 × taille du brut (22,1 Ko) : rapport 1,30.
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, pas de TikZ ; pas de matrice (aucun `pmatrix` nécessaire) ; `$$` par paires, une seule relation par ligne de bloc (pas de virgules ni `\quad` enchaînant plusieurs relations) ; aucun caractère de contrôle ; UTF-8, français soigné, sans emoji.

## Conclusion

Corrigé complet des 30 questions, physiquement cohérent et numériquement vérifié. Les seules limites sont celles de la source (extraction texte sans OCR, figures schématiques non annotées) : elles n'affectent aucune réponse et ont été signalées ci-dessus plutôt que comblées par invention.
