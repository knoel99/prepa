# Revue — CCINP PSI Sciences industrielles 2022 (corrigé IA)

Relecture des deux corrigés (`corrige-brut_…`, `corrige-guide_…`) produits à partir de
`data/sources/annales/ccinp_psi_sciences-industrielles_2022/sujet.txt` (extraction texte sans OCR,
1517 lignes lue en entier). Rédacteur : mistral-large-4 high, vitesse non renseignée.

## 1. Périmètre

- Sujet : PSI7SI 2022 (mutualisée E3A-Politech), 4 h, calculatrices interdites ; plateforme
  Quadmorphing (drone quadrirotor à géométrie variable) ; 3 parties, **38 questions** (Q1–Q38).
- Fichiers relus : `corrige-brut_ccinp_psi_sciences-industrielles_2022.md` (30 772 octets,
  377 lignes) et `corrige-guide_ccinp_psi_sciences-industrielles_2022.md` (37 974 octets,
  534 lignes, soit **1,23× le brut**, conforme au contrat ≥ 1,2×).

## 2. Vérifications de forme effectuées

- En-têtes exacts : `# CCINP PSI — Sciences industrielles 2022 · Corrigé` (brut) et
  `… · Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique et de la
  signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut ET le guide.
- Numérotation : `### Q1` … `### Q38`, chacun suivi d'un `#### Solution`, dans l'ordre du
  sujet, sans aucune question sautée (38/38 dans les deux fichiers).
- Guide : au moins un bloc `> [!INDICATION]` avant chaque `#### Solution` (38/38) ;
  blocs `[!METHODE]` / `[!PIEGE]` ajoutés quand ils apportent quelque chose ; rappels de
  cours (« Compléments de cours ») à chaque partie.
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; matrices en `pmatrix` ;
  blocs `$$…$$` par paires ; **une seule relation par ligne de bloc** (pas de virgules ni
  `\quad` séparant plusieurs relations sur une même ligne) ; pas de caractère de contrôle
  (vérifié à l'écriture, encodage UTF-8).

## 3. Limite de la source : figures et DR illisibles (images sans texte)

L'extraction texte ne contient pas le contenu des figures suivantes : figures 5, 7, 10,
12, 13, 14, 15, 20, 23, 25 et les figures du document réponse (Q13 cas, Q26, Q28, Q29, Q37).
Questions concernées et traitement retenu (méthode donnée, réponse déductible du texte,
**aucune valeur de figure inventée**) :

| Question | Figure/DR illisible | Traitement retenu dans le corrigé |
|---|---|---|
| Q3 | figure 5 (essai n°4) | méthode de lecture ; valeurs théoriques $\ell_{max}=268$ mm, $\ell_{min}=128$ mm ; conclusion Id 1 sur l'ouverture 200 mm |
| Q12 | figure 7 ($\Delta I_{\Sigma X}$, $\Delta I_{\Sigma Y}$) | expressions littérales $m_EL_1^2\sin^2\gamma_1$ / $m_EL_1^2\cos^2\gamma_1$ et bornes (≤ 100 % en roulis, ≤ 27 % en tangage) ; % exacts à lire sur la figure |
| Q23 | figure 12 ($f(R_2)$) | $R_2 \approx 23$ mm obtenu comme racine unique dans [10, 40] mm du système ⃝1 avec $L_{c2}^{init}\approx141$ mm et $\Delta\theta\approx1{,}74$ rad (recoupé par les deux équations) |
| Q24 | figures 13, 14 | critères Id 1.1.2 (300 ms, ±2°) et méthode de lecture donnés ; conclusion conditionnée à la lecture |
| Q26 | DR Q26 (réponse indicielle) | modèle 1er ordre justifié ; $K_m=\Delta\Omega/\Delta u$, $\tau=t_{63\%}$ : formules données, valeurs à lire sur le DR |
| Q28 | DR Q28 (courbes $T(\omega)$, $Q(\omega)$) | linéarisation exacte : $\Delta T = 2{,}8\cdot10^{-3}\Delta\omega_1$ N, $\Delta Q \approx 2{,}74\cdot10^{-2}\Delta\omega_1$ N·m (calculés, pas lus) |
| Q29 | DR Q29 (Bode de $H_S$) | forme du 2nd ordre justifiée ; $K_S$, $\omega_{0S}$, $z_S$ : méthode de lecture graphique donnée |
| Q30–Q32 | DR Q29/Q30 | tracés et formules en fonction de $K_S, z_S, \omega_{0S}, K_E$ ; $K_{P,max} = 10^{(M_G^{(1)}-10)/20}$ |
| Q37 | DR Q37 (simulation, Bode corrigée) | critères à vérifier ($t_{r5\%}<600$ ms, $|\Omega_R|\le100$°/s, marges) : méthode donnée |
| Q38 | figure 20 (essais en vol) | conclusion qualitative (roulis maîtrisé) + méthode de lecture |
| Q13 | DR Q13 (3 cas) | critère d'équilibre ($\sum\vec Q_i = 0$) donné ; les 3 cas à compléter sur le DR |

## 4. Vérifications numériques refaites à la relecture

- Q2 : $\ell_{max}=140+2\times64=268$ mm, $\ell_{min}=128$ mm, $A=1-128/268\approx52{,}2\ \% \geq 50\ \%$ (Id 1.1 OK).
- Q5 : $\omega_1 = 13\,400\times2\pi/60 \approx 1403$ rad/s ; $\dot\gamma_{1max}=(\pi/2)/0{,}3\approx5{,}24$ rad/s ;
  $r_h\omega_1\approx89{,}8$ m/s ; $V_{max}=\sqrt{(2{,}5+90{,}1)^2+0{,}37^2}\approx92{,}6$ m/s < 200 m/s (Id 4 OK).
- Q21 : $A=-a_1L_0=-11\,200$, $B=2a_1R_1=2\,400$, $C=(L_0/2)^2+a_1^2+R_1^2=22\,100$ mm² — **cohérents avec les valeurs données dans l'énoncé** (contrôle de signe de A réussi).
- Q22 : $L_{c1}^{init}=\sqrt{24\,500}\approx156{,}5$ mm, $L_{c1}^{final}=\sqrt{10\,900}\approx104{,}4$ mm,
  $\Delta\theta=52{,}1/30\approx1{,}74$ rad $\approx99{,}5°$.
- Q23 : $(40-R_2)^2=141^2-140^2=281 \Rightarrow R_2\approx23{,}2$ mm (racine dans [10, 40] ; l'autre racine 56,8 mm exclue) ; seconde équation vérifiée ($\approx181$ mm des deux côtés).
- Q28 : $2c_T\omega_0 = 2{,}8\cdot10^{-3}$ N/(rad/s) ; $2c_Q\omega_0 \approx 2{,}74\cdot10^{-2}$ N·m/(rad/s).
- Q34–Q35 : $\theta_R(\infty) = -P_0/(K_EK_PK_S) = -10/(150K_PK_S)$ deg ;
  critère $|\theta_R(\infty)|\le0{,}5° \Rightarrow K_P \ge 0{,}133/K_S$.

## 5. Points de vigilance / erreurs corrigées pendant la relecture

1. **Q17 (hyperstaticité)** : le décompte suppose les 7 liaisons du double 4 barres modélisées
   par des pivots d'axes parallèles à $\vec{z_0}$ (figure 10, image) : $h = 7\times5 - 6\times5 + 1 = 6$.
   Hypothèse explicitée dans le corrigé ; si la figure comportait des rotules, $h$ serait
   différent — signalé ici. Q19 : rotules aux 4 extrémités des bielles → $h = 27-30+1+2 = 0$.
2. **Q6–Q9 (moments dynamiques)** : la formule donnée pour H3+H4 (sans terme en $L_0$) impose
   la géométrie simplifiée de la figure 6 (pivots des bras sur l'axe $(O,\vec{z_0})$) ; c'est
   l'hypothèse retenue, cohérente avec la forme $2I_{eq}(\ddot\gamma_1+\ddot\gamma_2)$ demandée.
   La géométrie de l'annexe 2 ($\overrightarrow{OA_1} = \frac{L_0}{2}\vec{x_0}+\frac{h}{4}\vec{z_0}$)
   est utilisée pour I.1, I.2 et I.5 (Q15 et matrice $\Gamma$), conformément aux données de
   l'énoncé.
3. **Q5 (configuration de $V_{max}$)** : le maximum est obtenu pour $\gamma_1=0°$ et
   $\alpha=-90°$ (bout de pale avançant, $\vec{y_{H_1}}=\vec{x_0}$) ; l'écart avec $\gamma_1=90°$
   est inférieur à 0,5 % (terme en $\dot\gamma_1$ négligeable devant $r_h\omega_1$) — conclusion
   robuste à la configuration exacte.
4. **Q15** : vérification de cohérence avec la matrice $\Gamma(\gamma_1)$ de l'énoncé (termes en
   $\frac{L_1}{2}\sin\gamma_1$ et $\frac{L_0+L_1\cos\gamma_1}{2}$) — conforme.
5. **Signes** : Q20 (fermeture avec $\overrightarrow{B_1A_1}=+a_1\vec{x_1}$) contrôlée par les
   constantes A, B, C de l'énoncé ; Q14 (moment de tangage positif, nez qui plonge) cohérent
   avec poussée arrière > poussée avant.

## 6. Statut

- 38/38 questions traitées dans le brut et dans le guide, dans la numérotation du sujet.
- 0 erreur majeure relevée ; les points de la section 5 sont des hypothèses de modélisation
  rendues explicites (figures sources illisibles), pas des erreurs de calcul.
- Questions non traitables numériquement sans les images (liste section 3) : méthode et
  réponse déductible fournies, limite signalée — aucune valeur inventée.
