# Revue — mines-ponts_mp_sciences-industrielles_2018

Relecture du corrigé rédigé par IA (brut + guidé) pour l'épreuve Mines-Ponts MP « Sciences industrielles », session 2018
(A2018 SI-MP, « Stabilisateur d'image mécanique » CAM-GYR). Pas de copie IA source dans ce lot : la revue documente
la lecture de la source, les vérifications refaites et les limites, conformément à `docs/CORRIGES.md`.

## 1. Sources et périmètre

- `data/sources/annales/mines-ponts_mp_sciences-industrielles_2018/sujet.txt` : lu en entier (1150 lignes, 11 pages de
  texte + documents D1 à D6 + document-réponse de 12 pages ; épreuve de 3 h, calculatrice interdite).
- Sujet : stabilisateur d'image mécanique — 4 parties, **30 questions** (Q1 à Q30, sous-questions de Q1 et Q2
  traitées dans la question correspondante).
- Épreuve à questions → gabarit `### Q<n>` + `#### Solution` dans les deux corrigés ; sections
  `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé. Aucun bloc `[!INDICATION]` dans le
  brut ; au moins une indication graduée avant chaque `#### Solution` dans le guidé. Pas de `meta.json` (consigne
  explicite de ce lot). En-tête et signature conformes (titre `· Corrigé` / `· Corrigé guidé`, mention non officielle,
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée`).
- Taille : brut ≈ 25,0 Ko, guidé ≈ 31,1 Ko (ratio ≈ 1,24, dans la plage 1,2–2 visée).
- LaTeX : pas de `\begin{align}`, pas de `\newcommand`, pas de tikz ; matrices en `pmatrix` ; `$$` par paires ;
  une seule relation par bloc `$$…$$` ; aucun caractère de contrôle.

## 2. Questions traitées

Les 30 questions sont traitées dans l'ordre, avec la numérotation du sujet, dans le brut et dans le guidé :
Partie I (Q1–Q8), Partie II (Q9–Q15), Partie III (Q16–Q26), Partie IV (Q27–Q30). Aucune question sautée.

## 3. Vérifications refaites (indépendantes)

- **Q1** : composition $\{\mathcal{V}(2/0)\} = \{\mathcal{V}(2/1)\} + \{\mathcal{V}(1/0)\}$ redérivée terme à terme ✓ ;
  maintien d'attitude ⟺ $w_x(2/0)=w_y(2/0)=0$ ✓ ; cardan si $w_z(2/0)=w_z(1/0)$, rotule sinon ✓.
- **Q2/Q3** : TMS en O ; condition $\overrightarrow{OG_c}\parallel\vec{Z_0}$ ✓ ; stabilité = G sous O ✓ ;
  $\overrightarrow{OG} = (m_cL_c - m_{cp}L_{cp})/(m_c+m_{cp})\vec{Z_2}$ ✓ ; condition $m_{cp}L_{cp} > m_cL_c$ ✓ (cohérente avec
  $Q_3 > 0$ en Q4).
- **Q4** : $2T = (m_cL_c^2 + m_{cp}L_{cp}^2)\dot\jmath^2$ ✓ ; $P_{ext} = (m_cL_c-m_{cp}L_{cp})g\sin\jmath\,\dot\jmath - r\dot\jmath^2$ ✓
  (signe vérifié par projection de $\vec{Z_0}\cdot\vec{X_2} = -\sin\jmath$) ; TEP puis linéarisation :
  $Q_1 = m_cL_c^2+m_{cp}L_{cp}^2$, $Q_2 = r$, $Q_3 = (m_{cp}L_{cp}-m_cL_c)g$ ✓.
- **Q5/Q6** : $\omega_0^2 = Q_3/Q_1$ ✓ ; exigence 2.1.1 « sans oscillations » → $\zeta = 1$, $t_{5\%}\omega_0 = 4{,}7$
  (table de l'énoncé) → $\omega_0 \geq 4{,}7/3 \approx 1{,}57$ rad/s ✓ ; équation en $L_{cp}$ écrite ✓.
- **Q9/Q10** : produit $R_z(\psi)R_x(\theta)R_y(\varphi)$ redéveloppé et vérifié terme à terme ✓.
- **Q11** : $[a]_{B_4} = -g\times(3^e\ ligne\ de\ P) = (g\cos\theta\sin\varphi, -g\sin\theta, -g\cos\theta\cos\varphi)$ ✓ ;
  $a_X^2+a_Y^2+a_Z^2 = g^2$ ✓ (2 équations indépendantes, $\psi$ inobservable) ✓.
- **Q12** : $[m]_{B_4} = P^T(M\cos\gamma,0,-M\sin\gamma)$ ✓ ; une composante (ex. $m_Y$) détermine $\psi$ une fois
  $\theta,\varphi$ connus ✓.
- **Q13/Q14** : à attitude nulle, X↔roulis, Y↔tangage, Z↔lacet ✓ ; dernière rotation = tangage selon $\vec{Y_3}=\vec{Y_4}$
  → Y du gyromètre toujours colinéaire à l'axe de tangage ✓.
- **Q15** : $\vec\omega = \dot\psi\vec{Z_1}+\dot\theta\vec{X_2}+\dot\varphi\vec{Y_4}$ projeté sur $B_4$ :
  $\omega_x = \dot\theta\cos\varphi - \dot\psi\cos\theta\sin\varphi$, $\omega_y = \dot\varphi+\dot\psi\sin\theta$,
  $\omega_z = \dot\theta\sin\varphi+\dot\psi\cos\theta\cos\varphi$ ✓ ; inversion vérifiée (à $\varphi=\theta=0$ : $\omega_x=\dot\theta$,
  $\omega_y=\dot\varphi$, $\omega_z=\dot\psi$, cohérent avec Q13) ✓.
- **Q17/Q18** : élimination des sommateurs refaite : $FTBF = K_PA_i/(\tau_mp^2+(1-K_D)p+K_P)$ ✓ ;
  $FTBO = (K_P-K_Dp)/(p(1+\tau_mp))$ ✓ (avec $K_mA=1$).
- **Q19** : Hurwitz sur $\tau_mp^2+(1-K_D)p+K_P$ → $K_D < 1$ ✓ ($K_D=1$ : pôles $\pm j\sqrt{K_P/\tau_m}$) ✓.
- **Q20** : $\omega_0=\sqrt{50}$, $\zeta = 0{,}5/(2\sqrt2) \approx 0{,}177$ ✓ ; $D\% = 100e^{-\pi\zeta/\sqrt{1-\zeta^2}} \approx 57\%$ ✓.
- **Q22–Q25** : algèbre des blocs refaite ($e_1 = P_e + e_3/(1+\tau_mp)$, $e_2 = -e_1/p$, $e_3 = (K_D-K_P/p)e_1$) :
  $Stab = (K_Dp-K_P)(1+\tau_mp)/D$ ✓, $Stab(0) = -1$ ✓ ; $Pert = (1+\tau_mp)/D$ ✓, $Pert(0) = 1/K_P = 0{,}1$ rad
  ≈ 5,73° ✓ (converti en degrés : $0{,}1\times180/\pi \approx 5{,}7°$) ✓ ; comparaison à 0,1° ✓.
- **Q28** : plan de symétrie $(O',\vec{X_4},\vec{Z_4})$ → $F_4=D_4=0$ ✓ ; forme de $I(O',4)$ ✓.
- **Q29** : barycentre projeté sur $\vec{X_4}$ : $-m_4a_4 + m_c(x_c+a_c) = 0$ → $x_c = 350\times24/1000 - 16 = -7{,}6$ mm ✓
  (unités mm·g cohérentes) ✓.
- **Q30** : $\delta(O',S/0) = I\dot{\vec\omega} + \vec\omega\wedge I\vec\omega$ avec $[\vec{Z_0}]_{B_4}=(-\sin\varphi,0,\cos\varphi)$ (roulis nul) ;
  terme gyroscopique projeté $(C_{4c}-A_{4c})\sin\varphi\cos\varphi - E_{4c}\cos2\varphi$ en $\omega_z^2$ ✓ ; terme d'inertie
  $\dot\omega_z(F_{4c}\sin\varphi - D_{4c}\cos\varphi)$ ✓ ; moment du poids selon $\vec{Y_4}$ :
  $Mg[(\overrightarrow{O'G_{4c}}\cdot\vec{X_4})\cos\varphi + (\overrightarrow{O'G_{4c}}\cdot\vec{Z_4})\sin\varphi]$, réduit par Q29 à
  $Mg(\overrightarrow{O'G_{4c}}\cdot\vec{Z_4})\sin\varphi$ ✓.

## 4. Limites de la source et traitement retenu (rien d'inventé)

| Élément | Limite | Traitement dans les corrigés |
|---|---|---|
| Documents D1, D2, D4 (figures nacelle, carte NAVEOL, schémas blocs) | images non OCRisées | vocabulaire repris du texte (nacelle, AHRS, CoT/KmT/KdαT) ; schéma-bloc du modèle 1 repris tel quel du texte |
| Document D3 (définition des angles de Cardan) | image non OCRisée | **convention assumée et explicitée** : lacet $\psi$ selon $\vec{Z_1}$, roulis $\theta$ selon $\vec{X_2}$, tangage $\varphi$ selon $\vec{Y_3}$ (ordre mécanique, cohérent avec O/O' du D6 et Q13/Q14) ; la méthode (matrices, projection) est indépendante de ce choix |
| Figure 8 (stabilisateur passif) | image | position « caméra au-dessus de O » déduite de la cinématique du produit (poignée en O, contrepoids en bas) ; stabilité discutée dans les deux cas (G au-dessus → instable) |
| $L_c$ (distance OGc après réglage) et abaque Q5/Q6 | figures DR non OCRisées | méthode complète + équation en $L_{cp}$ donnée ; **aucune valeur numérique de $L_{cp}$ inventée** |
| Valeurs numériques de D6 pour la caméra ($x_c, y_c, z_c$, matrice $I(O_c,cam)$) | image | seules les valeurs textuelles utilisées ($m_2,m_3,m_4,m_c$, $a_3,b_2,c_2,a_4,c_4,a_c,b_c,c_c$) ; $x_c = -7{,}6$ mm **déduit** de Q29, pas lu |
| Tracés DR : réponse à échelon Q20/Q21, sinusoïde Q26, $C_{M34}(\varphi)$ Q30 | images non OCRisées | méthode d'analyse donnée (gain de $Pert(j\omega)$, dépassement, comparaison à 0,1° et à 16 N·cm) ; conclusions conditionnelles formulées, aucune amplitude inventée |
| Signe du retour $K_D$ au second sommateur (schéma en texte) | lecture du schéma : « + » | la lecture retenue donne le polynôme $\tau_mp^2+(1-K_D)p+K_P$, seule lecture rendant la Q19 (« valeur maximale de $K_D$ ») non triviale ($K_D<1$) ; cohérente avec le retour dérivé sur la vitesse du gyromètre |

## 5. Erreurs et corrections

- Lors de la rédaction, la matrice de passage de Q10 avait d'abord été écrite avec des signes incohérents sur les
  termes en $s_\psi s_\theta s_\varphi$ : produit $R_zR_xR_y$ recalculé et corrigé dans les deux fichiers.
- Le terme gyroscopique de Q30 ($\vec\omega\wedge I\vec\omega$ projeté) a été recalculé deux fois (piège du signe sur
  $E\cos2\varphi$) : version finale $(C_{4c}-A_{4c})\sin\varphi\cos\varphi - E_{4c}\cos2\varphi$ vérifiée par le produit triple.
- La conversion $0{,}1$ rad → $5{,}7°$ (Q25) a été ajoutée pour rendre la comparaison à l'exigence 1.13 (±0,1°)
  immédiate.
- Aucun bloc `[!JURY]` : aucun rapport de jury de cette épreuve n'est disponible dans le dépôt ; aucune citation de
  rapport n'a été inventée.

## 6. Incertitudes restantes

- Convention d'angles de Cardan (document D3 image) : la convention Z-X-Y retenue est cohérente avec tout le texte
  lisible, mais l'ordre/nommage exact des angles du document original n'est pas vérifiable dans l'extraction ; les
  formules de Q10–Q12 et Q15 dépendent de ce choix (la méthode, elle, est robuste).
- Valeur de $L_c$ et lectures d'abaque (Q5/Q6) : non extractibles ; les réponses numériques de $L_{cp}$ sont donc
  remplacées par l'équation à résoudre et la condition de validité.
- Valeurs numériques de la caméra ($z_c$, inerties) et tracés du DR (Q20/Q21, Q26, Q30) : non extractibles ; les
  validations des exigences 1.11, 1.12, 1.13 sont données comme méthode + critère de comparaison, sans valeur lue
  inventée.
