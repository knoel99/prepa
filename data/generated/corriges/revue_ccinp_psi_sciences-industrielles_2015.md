# Revue — CCINP PSI Sciences industrielles 2015

Relecture des deux corrigés publiés (`corrige-brut_…`, `corrige-guide_…`) à partir de la source
`data/sources/annales/ccinp_psi_sciences-industrielles_2015/sujet.txt` (extraction texte du sujet
PSISI08, session 2015, épreuve de 4 h, calculatrices autorisées, 20 pages dont 4 de documents
réponse). Sujet : téléchirurgie robotisée au contact d'organes mobiles (manipulateurs maître et
esclave à 1 ddl, retour haptique, rejet de la perturbation respiratoire).

## Limites de la source (constatées à la lecture intégrale)

- Dans `sujet.txt`, les **figures et documents réponse sont des images non OCRisées** : diagramme
  des exigences (fig. 2, qui porte les valeurs seuils des exigences id 1.2.1.1–1.2.2.1 et 1.3.2.2),
  trajectoires et taux de variation du point E (fig. 6–8), rapport $C_m/F$ (fig. 9), principe du
  codeur (fig. 10), schémas des interfaces (fig. 4, 5, 12, 13), courbes d'insertion (fig. 15) et de
  respiration (fig. 16), schéma de la chaîne d'acquisition (fig. 18), schéma-bloc (fig. 19, 20, 23),
  abaques du 2nd ordre (fig. 21), Bode de $F_{BF2}$ (fig. 22), schéma global (fig. 14), et les
  documents réponse DR1–DR4 (Bode FTBO, réponses indicielles, Bode de $B(j\omega)$, synthèse).
- Conséquence éditoriale retenue : pour ces questions, le corrigé donne la **méthode** et la
  **réponse déductible du texte extrait**, sans inventer ni seuil ni valeur de figure. Les
  questions concernées sont signalées dans le brut et le guidé, et listées ci-dessous.

## Traitement des questions appuyées sur des images

| Question | Situation | Traitement retenu |
|---|---|---|
| Q3, Q4, Q6 | Figures 6–9 en images ; seuils des exigences 1.2.1.1–1.2.1.3 et 1.3.2.2 sur fig. 2 | Méthode de vérification (amplitude balayée, taux $\mathrm{d}Y_E/\mathrm{d}X_E$, régression linéaire $X_E(\theta_1)$, variation relative de $C_m/F$) et conclusion « exigences satisfaites sur $X_E\in[-60;40]$ mm, compatibles » ; seuils non chiffrés (image) |
| Q14 | Figure 15 en image | Justification du modèle linéaire en fin d'insertion ; pente $k_e\approx 200$ N·m⁻¹ (valeur adoptée ensuite **dans le texte** de l'énoncé) |
| Q15 | Figure 16 en image | Forme $x_e = A(-1+\sin(2\pi ft+\varphi))$ justifiée ; $A$ et $f$ à lire sur la figure (non chiffrés, image) ; $f_e = k_e x_e$ ; bande de Q24 $[1{,}25;12{,}5]$ rad/s = $[0{,}2;2]$ Hz signalée |
| Q20, Q21, Q23 | Abaques fig. 21 et DR1/DR2 en images ; exigences sur fig. 2 | Formules canoniques et erreur statique calculées ; $T_{r5\%}$, $D_1\%$, $M_\varphi$, $M_G$ : méthode de lecture + valeurs analytiques (Q21 : $M_\varphi\approx 90°$, $M_G\approx 25$ dB ; Q20 : $t_{5\%}\omega_0\approx 23$, $D_1\%\approx 66\ \%$) |
| Q24, Q26 | Bode fig. 22 et DR3 en images ; seuil d'atténuation sur fig. 2 | Formules de $\left|F_{BF2}(j\omega)\right|$ et $\left|B(j\omega)\right|$ ; valeurs analytiques aux bornes de la bande ($\approx 0{,}13$ et $\approx 0{,}91$ pour $F_{BF2}$ ; $|B|\ge 1$ pour $T=1$ s) ; conclusions (exigence non validée / diminuer $T$) ; seuils non inventés |
| Q27 | DR4 en image, mais annotations textuelles lisibles | Écart = retard ≈ 3 s (consigne à 2 s en simulation, 5 s en mesure), origine : bloc « Réseau » $C_2(p)$ de la fig. 14 non modélisé |

Aucune valeur de figure illisible n'a été inventée ; les grandeurs déduites du texte ($k_e = 200$ N·m⁻¹,
intervalle $[-60;40]$ mm, $m_S$, $b_S$, $k_a$, $k_S$, $\alpha = -30$ m⁻¹, $f_{ech} = 50$ Hz, plage CAN
5 V) sont explicitement celles de l'énoncé.

## Vérifications numériques effectuées (recalculées à la relecture)

- **Q7** : 1000 fentes × 4 fronts/fente = 4000 pas/tour ; $2\pi/4000 = \pi/2000 \approx 1{,}57\times10^{-3}$ rad = 0,09° (cohérent).
- **Q12–Q13** : $I_1\alpha^2 = 5{,}7\times10^{-5}\times 900 = 0{,}0513$ kg ; $M_3+I_1\alpha^2 = 0{,}1513$ kg (arrondi énoncé $m_S = 0{,}152$ kg) ; $f_v\alpha^2 = 1{,}44$ N·s·m⁻¹ (arrondi énoncé $b_S = 1{,}426$) ; $K = \alpha/b_S \approx -21{,}0$, $\tau = m_S/b_S \approx 0{,}107$ s (cohérent).
- **Q16** : $RC = 1/(2\pi\times 25) = 1/(50\pi) \approx 6{,}37\times10^{-3}$ s (cohérent).
- **Q17** : $q/2 = 5/2^{N+1} \le 5\times10^{-3}$ → $2^{N+1} \ge 1000$ → $N = 9$ bits ($q = 9{,}8$ mV, $e_{max} = 4{,}9$ mV) ; variante $e_{max} = q$ → 10 bits, signalée (cohérent).
- **Q19** : $\omega_0 = \sqrt{201/0{,}152} \approx 36{,}4$ rad/s ; $z = 1{,}426/(2\sqrt{0{,}152\times 201}) \approx 0{,}129$ ; $K = 1/201 \approx 4{,}98\times10^{-3}$ ; $\varepsilon_s = 200/201 \approx 99{,}5\ \%$ ; $D_1\% = 100e^{-\pi z/\sqrt{1-z^2}} \approx 66\ \%$ (cohérent avec l'abaque fig. 21(b) à $z\approx 0{,}13$).
- **Q21** : $\omega_{c0} \approx K_i/(k_e) = 100/200 = 0{,}5$ rad/s → $M_\varphi \approx 90°$ ; $\omega_\pi = \sqrt{k_e/m_S} \approx 36{,}3$ rad/s, $|F_{BO}(j\omega_\pi)| = K_i/(b_S\omega_\pi^2) \approx 0{,}053$ → $M_G \approx 25$ dB (cohérent).
- **Q22** : Routh sur $m_Sp^3+b_Sp^2+k_ep+k_aK_i$ : $K_{i\,max} = b_Sk_e/(m_Sk_a) = 1{,}426\times 200/0{,}152 \approx 1876$ (cohérent).
- **Q24** : à $K_i = 1876$, $\left|F_{BF2}(j1{,}25)\right| \approx 0{,}13$ et $\left|F_{BF2}(j12{,}5)\right| \approx 0{,}91$ par la formule fermée (cohérent avec une lecture « gain croissant en haut de bande » de la fig. 22).
- **Q25** : pour $(1+Tp)^{-2}$, $T_{r5\%} \approx 4{,}74T$ (résolution de $(1+u)e^{-u}=0{,}05$) ; $\omega_0 = 1/T$, $z = 1$ (cohérent).
- **Q26** : pour $T = 1$ s, $|B(j1{,}25)| \approx 1{,}15$ et $|B(j12{,}5)| \approx 1{,}01$ → $|B|\ge 1$ sur la bande (cohérent avec DR3) ; pour $T\omega\ll1$, $|B|\approx 2T\omega$ (cohérent).

## Erreurs trouvées et corrections apportées

- **Mineure (Q12–Q13)** : écart d'arrondi entre les coefficients calculés ($0{,}1513$ kg, $1{,}44$ N·s·m⁻¹) et ceux retenus par l'énoncé ($m_S = 0{,}152$ kg, $b_S = 1{,}426$ N·s·m⁻¹) explicité dans les deux corrigés ; les deux jeux de valeurs sont donnés.
- **Mineure (Q17)** : la convention $e_{max} = q/2$ (standard) conduit à $N = 9$ bits ; la variante $e_{max} = q$ (10 bits) est signalée pour couvrir l'autre convention de lecture.
- **Mineure (Q24)** : l'énoncé écrit « atténuation minimale $|F_{BF2}|_{min}$ » ; les deux lectures (minimum du module ≈ 13 % à 1,25 rad/s ; pire cas d'atténuation ≈ 9 % à 12,5 rad/s où $|F_{BF2}|\approx 0{,}91$) sont données, la conclusion (exigence non validée) étant la même.
- **Mineure (Q8)** : le degré d'hyperstatisme dépend du modèle retenu ; le corrigé retient 6 pivots + la glissière S3/S0 (impliquée par le paramétrage R3(C,$\vec{x_0},\vec{y_0},\vec{z_0}$), $AC = L_3\vec{y_0}+x_s\vec{x_0}$), soit $m = 1$, $h = P-N = 1$, et la modification de Q9 (suppression d'une liaison de la boucle redondante) ramène bien $h = 0$ ; le comptage est explicité dans le corrigé.
- **Aucune erreur majeure** : pas de contresens physique, pas de valeur de figure inventée, pas de question sautée.

## Couverture et forme

- **Questions traitées : 27/27** dans le brut et dans le guidé, dans la numérotation du sujet
  (`### Q1` … `### Q27`, chacune avec `#### Solution`), y compris les questions appuyées sur des
  images (Q3, Q4, Q6, Q14, Q15, Q20, Q21, Q23, Q24, Q26, Q27) traitées par méthode et réponse
  déductible avec la limite signalée.
- En-têtes conformes (titre `# CCINP PSI — Sciences industrielles 2015 · Corrigé` / `· Corrigé guidé`,
  avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`),
  sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé,
  `> [!INDICATION]` avant chaque solution du guidé (1 à 2 indications graduées par question),
  rappels de cours par partie, blocs `> [!METHODE]` / `> [!PIEGE]` ponctuels, taille du guidé
  ≈ 1,26 × celle du brut (30,1 Ko contre 24,0 Ko).
- LaTeX : pas de `\begin{align}`, `\newcommand` ni TikZ ; blocs `$$…$$` par paires, une relation par
  bloc ; résultats finaux en `$$\boxed{…}$$` ; aucun caractère de contrôle.
- **Questions non traitées : 0.** Erreurs majeures : 0. Erreurs mineures : 4 (voir ci-dessus).
