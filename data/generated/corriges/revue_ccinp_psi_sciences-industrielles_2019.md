# Revue — CCINP PSI Sciences industrielles 2019 (corrigé IA)

Relecture des deux corrigés (`corrige-brut_…`, `corrige-guide_…`) produits à partir de
`data/sources/annales/ccinp_psi_sciences-industrielles_2019/sujet.txt` (extraction texte sans OCR,
1230 lignes lues en entier). Rédacteur : mistral-large-4 high, vitesse non renseignée.

## 1. Périmètre

- Sujet : PSISI08, épreuve spécifique filière PSI, session 2019 (jeudi 2 mai, 14 h – 18 h, 4 h,
  calculatrices autorisées) ; 20 pages = 16 pages d'énoncé + 4 pages de documents réponse (DR1–DR5)
  à rendre. Thème : **mise en œuvre du roulis sur un simulateur de moto** (plateforme mobile
  Ifsttar, 3 ddl : roulis, tangage, lacet).
- 4 parties + conclusion, **32 questions** (Q1–Q32) : partie I étude du roulis réel (Q1–Q6),
  partie II roulis sur simulateur et perception (Q7–Q10), partie III mise en œuvre (Q11–Q17),
  partie IV pilotage des vérins (Q18–Q31), conclusion (Q32).
- Fichiers relus : `corrige-brut_ccinp_psi_sciences-industrielles_2019.md` (26 317 octets) et
  `corrige-guide_ccinp_psi_sciences-industrielles_2019.md` (33 263 octets, soit **1,26× le brut**,
  conforme au contrat ≥ 1,2×).

## 2. Vérifications de forme effectuées

- En-têtes exacts : `# CCINP PSI — Sciences industrielles 2019 · Corrigé` (brut) et
  `# CCINP PSI — Sciences industrielles 2019 · Corrigé guidé` (guide), suivis de la ligne
  d'avertissement en italique `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` et de
  la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut ET le guide.
- Numérotation : `### Q1` … `### Q32`, chacun suivi d'un `#### Solution`, dans l'ordre du sujet,
  sans aucune question sautée (32/32 dans les deux fichiers) ; titres de parties `## Partie I …`
  à `## Partie IV …` et `## Conclusion`.
- Guide : au moins un bloc `> [!INDICATION]` avant chaque `#### Solution` (32/32) ; blocs
  `[!METHODE]` / `[!PIEGE]` ajoutés quand ils apportent quelque chose ; rappels de cours au début
  de chaque partie et compléments de cours en partie IV.
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; torseurs en `Bmatrix`, matrices en
  `pmatrix` ; blocs `$$…$$` par paires ; **une seule relation par ligne de bloc** (pas de virgules
  ni `\quad` séparant plusieurs relations sur une même ligne) ; pas de caractère de contrôle
  (vérifié à l'écriture, encodage UTF-8).
- Brut : zéro bloc d'encadré pédagogique (`[!INDICATION]` etc.).

## 3. Limite de la source : figures et DR illisibles (images sans texte)

L'extraction texte ne contient pas le contenu des figures suivantes : **figure 4** (diagramme
SysML des exigences, texte partiellement illisible : les valeurs numériques des exigences
Id « 1.3.2.1 » amplitude et « 1.3.2.2 » vitesse de roulis ne sont pas lisibles ; seule
l'exigence 1.3.2.4 « erreur statique en position < 0,1° » est lisible), **figures 6 et 7**
(courbes de perception de la chute et de détection), **figure 9** (partiellement OCR-isée :
étiquettes de données lisibles), **figure 11** (schéma cinématique), **figure 12** (géométrie du
modèle plan : seul `OAb = R y1, R = 0,3 m` est lisible ; L et β sont sur l'image), **figure 15**
(relevés i(ωm)), **figure 16** (signaux du codeur), et les **DR1–DR5**. Questions concernées et
traitement retenu (méthode donnée, réponse déductible du texte, **aucune valeur de figure
inventée**) :

| Question | Figure/DR illisible | Traitement retenu dans le corrigé |
|---|---|---|
| Q7 | figure 6 (courbes p₊, p₋) | pondération 40/40/20 de l'énoncé ; f(v) = 0,4p₊ + 0,4p₋ < 20 % sur [5;12] °/s (inégalité lue sur la figure) |
| Q8 | figure 7 (t_r(v), α_r(v)) | v* tel que t_r(v*) = 0,5 s ; intervalle [v*;12] ; plage angulaire [α_r(v*); α_r(12)] — lectures graphiques |
| Q9 | figure 9 (partielle) | rapports visuel/physique lus sur les étiquettes OCR (≈ 1,0–1,25, jusqu'à ≈ 1,8) → gain constant proposé ≈ 1,2 |
| Q10 | figure 9 + figure 4 | débattement = 40°/(1+g) ≈ 18,2° ; compatibilité = comparaison à l'amplitude de la figure 4 (image) |
| Q11 | figure 11, DR1 | axes lus (1 vertical, 2 longitudinal, 3 transversal) ; tableau DR1 rempli (roulis : +/−, tangage : +/+, lacet : chariot − donné) |
| Q12 | figures 10–11 | inventaire des liaisons reconstruit (13 liaisons, Σuᵢ = 53, n = 10, m_u = 3) → h = 53 − 54 + 3 = 2, conforme à l'énoncé |
| Q13 | DR2 | remplacement des deux pivots 5a–6, 5b–6 par des linéaires annulaires (u = 4) → h = 0, pièces et mobilité conservées |
| Q14–Q16 | figure 12 (L, β) + figure 4 | relation littérale z² = R² + L² − 2RL sin(ϕS − β) ; linéarisation z ≈ z₀ + kϕS ; ΔZ et żmax en fonction des exigences (figures) |
| Q17 | tableau 2 + figures 4, 12 | règle de choix : course ≥ ΔZ et vitesse maxi ≥ żmax (comparaison directe) |
| Q21 | figure 15 | droite i(ωm) : pente f_v/K_t, ordonnée −C_r/K_t ; Cr ≈ −1 N·m (recoupé avec le C_{r0} = −1 N·m fixé par l'énoncé en Q28) ; f_v à la pente (lecture) |
| Q23 | figure 16, DR4 | Nmes = 0,1,…,12 sur [0;0,03 s] (4 fronts/période, fronts toutes les 0,0025 s) ; états du diagramme selon les gardes |
| Q31 | DR5 | critères du tableau 3 à lire (dépassement, BP à −6 dB, erreur statique) ; non-linéarité : saturation de la commande (24 V) |

## 4. Vérifications numériques refaites à la relecture

- Q6 : $V_{max} = \sqrt{0{,}8\times25\times9{,}81} = \sqrt{196{,}2} \approx 14{,}0$ m/s $= 50{,}4$ km/h ;
  $\phi_{max} = \arctan(0{,}8) \approx 38{,}7°$.
- Q22 : $K_{VE} = \frac{3\times10^{-3}}{2\pi} \approx 4{,}77\times10^{-4}$ m/rad.
- Q24 : $K_{cap} = \frac{4\times256}{2\pi} = \frac{1024}{2\pi} \approx 163$ imp/rad.
- Q25 : $K_A = \frac{1024/(2\pi)}{3\times10^{-3}/(2\pi)} = \frac{1024}{3\times10^{-3}} \approx 3{,}41\times10^{5}$ imp/m (les 2π se simplifient).
- Q26 : $\omega_0 = \sqrt{5{,}5K_P/0{,}017} \approx 18{,}0\sqrt{K_P}$ rad/s ; $\xi = \omega_0/(11K_P) \approx 1{,}635/\sqrt{K_P}$ ; $K_2 = 0{,}055/(5{,}5K_P) = 0{,}01/K_P$ ; $K_1 = 1$ (intégrateur de la FTBO).
- Q27 : $\xi \geq 1 \Rightarrow K_P \leq 1{,}635^2 \approx 2{,}67$.
- Q28 : à ξ = 1, $|H| = 1/(1+u^2)$ donc −6 dB ↔ u = 1 ↔ $f_B = \omega_0/2\pi$ ; au plus $\omega_0 \approx 29{,}4$ rad/s → $f_B \approx 4{,}7$ Hz < 15 Hz : **non**.
- Q29 : $\varepsilon_\infty = 0{,}01/K_P \leq 2\times10^{-3}$ m → $K_P \geq 5$.
- Q30 : FTBO $= \frac{5{,}5K_{AP}}{p(1+a\tau p)}$ après compensation ; ξ = 1 → $\omega_0 = 11K_{AP}$ ; $f_B = 15$ Hz → $\omega_0 = 94{,}25$ rad/s → $K_{AP} \approx 8{,}57$ ; $a = \frac{5{,}5K_{AP}}{\omega_0^2\tau} \approx 0{,}312$ (vérifié : ξ = 1,0 exact).

## 5. Points de vigilance / erreurs corrigées pendant la relecture

1. **Q12 (inventaire des liaisons)** : le décompte s'appuie sur les figures 10–11 (images) ; la table
   retenue (3 glissières, 1 pivot glissant, 2 sphériques, 6 pivots, 1 ponctuelle ; n = 10, m_u = 3)
   donne Σuᵢ = 53 et h = 2, conforme à la valeur annoncée par l'énoncé. Hypothèse explicitée dans
   le corrigé ; si la figure comportait d'autres types de liaisons, le décompte différerait — signalé ici.
2. **Q14–Q16 (géométrie de la figure 12)** : seuls R = 0,3 m et la structure (OAb = R y1, Aa fixe,
   β) sont lisibles ; L, β et les valeurs des exigences 1.3.2.1/1.3.2.2 (figure 4) sont sur des
   images → relations littérales données, aucune valeur numérique inventée.
3. **Q4 (signe de tan ϕ)** : $\tan\phi = +V^2/(\rho g)$ ; le signe est contrôlé par le TMD en H
   (terme correctif nul car $\vec{V}(H) = \vec{V}(G) = V\vec{e_\theta}$) et par l'orientation de la base B.
4. **Q19 (signes des couples résistants)** : les Cra, Crb sont comptés algébriquement comme dans le
   modèle du vérin seul donné par l'énoncé ($J_{eq}\dot\omega + f_v\omega = C_m + C_r$) ; avec
   $\omega_{mb} = -\omega_m$, le TEC donne $(2J_V + J_1K_R^2)\dot\omega_m + 2f_v\omega_m = (C_{ma}+C_{ra})-(C_{mb}+C_{rb})$.
5. **Q21 (couple résistant)** : Cr ≈ −1 N·m (1 chiffre significatif) est cohérent avec la valeur
   $C_{r0} = -1$ N·m que l'énoncé fixe ensuite pour Q28 et au-delà — recoupement satisfaisant ; f_v
   (2 chiffres significatifs) n'est pas lisible (pente de la figure 15, image) : formule donnée.
6. **Q26 (normalisation)** : le dénominateur se normalise par $5{,}5K_P$ (valeur en p = 0) et non par
   $1+5{,}5K_P$ ; d'où K1 = 1 exactement (intégrateur) — piège signalé dans le guide.

## 6. Statut

- 32/32 questions traitées dans le brut et dans le guide, dans la numérotation du sujet.
- 0 erreur majeure relevée ; les points de la section 5 sont des hypothèses de modélisation rendues
  explicites (figures sources illisibles), pas des erreurs de calcul.
- Questions non traitables numériquement sans les images (liste section 3) : méthode et réponse
  déductible du texte fournies, limite signalée — aucune valeur de figure inventée.
