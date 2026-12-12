# CCINP TPC — Physique 2022 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre de la relecture

- Sujet lu en entier : `data/sources/annales/ccinp_tpc_physique_2022/sujet.txt` (748 lignes, 15 pages, deux problèmes indépendants, **Q1–Q61**).
- Documents relus : `corrige-brut_ccinp_tpc_physique_2022.md` et `corrige-guide_ccinp_tpc_physique_2022.md` (ce répertoire `_lot/ccinp_tpc_physique_2022/`).
- **61/61 questions traitées** dans le brut et dans le guide, dans la numérotation exacte du sujet (Q1–Q24 problème 1 « Igloo », Q25–Q61 problème 2 « Prospection électromagnétique en Antarctique ») ; aucune question sautée.
- Le document 2 (ionosphère) est du texte lisible ; les figures 1 à 17 sont des images sans texte (voir « Limites de la source »).

## Vérifications question par question

| Questions | Point revérifié | Résultat |
|---|---|---|
| Q1–Q2 | Signe de la loi de Fourier ; bilan sur tranche $[x,x+dx]$, premier principe | $\rho c\,\partial_t T = \lambda\,\partial_x^2 T$ |
| Q3 | Homogénéité de $\rho cL^2/\lambda$ | unité s ; temps caractéristique de diffusion sur $L$ |
| Q4 | Renversement du temps dans l'équation de la chaleur (ordre 1 en temps) | irréversible (production d'entropie) |
| Q5–Q7 | Stationnaire : $T(x)$ linéaire ; flux $\Phi_{12} = \lambda S(T_1-T_2)/L$ indépendant de $x$ ; $T_1-T_2 = R_{th}\Phi_{12}$ | $R_{th} = L/(\lambda S)$ |
| Q8 | Analogie $V\leftrightarrow T$, $I\leftrightarrow\Phi$, $R\leftrightarrow R_{th}$, $\sigma\leftrightarrow\lambda$ | tableau complété |
| Q9 | $T_s-T_f = R_{cc}\Phi_{sf}$ avec $\Phi_{sf}=h(T_s-T_f)S'$ | $R_{cc} = 1/(hS')$ |
| Q10–Q11 | Sens de $\lambda(\rho)$ sur la figure 4 (image) ; $R_{th} = L/(2\pi\lambda r_i(r_i+L))$ avec $r_i=1{,}5$ m, $L=0{,}30$ m, $\lambda\approx 0{,}25$ | tasser dégrade l'isolation ; $R_{th}\approx 0{,}071$ K/W (lecture graphique) |
| Q12–Q14 | Même flux traversant convection/conduction/convection → série ; rayonnement en parallèle des conducto-convectives | modèle série ; $R_{igloo} = \sum$ des trois résistances |
| Q15–Q17 | Loi des nœuds au nœud $T_{int}$ (Millman avec source de courant $P$) | formule de l'énoncé retrouvée ; Q16 : $3{,}5/1{,}45 = 2{,}41\ ^\circ$C ; Q17 : $R_{igloo}'=1{,}5\times0{,}15=0{,}225$, $31{,}25/1{,}525 = 20{,}49\ ^\circ$C, gain $\approx 18\ ^\circ$C ≈ « presque 20 °C » |
| Q18 | $Re = \mu vD/\eta$, $D=3$ m : $Re_1\approx 4{,}0\times10^6$ (70 km/h), $Re_2\approx 1{,}1\times10^7$ (200 km/h) ; $R_{cc,ext}\ll R_{igloo}$ | rafales sans effet significatif sur $T_{int}$ |
| Q19–Q22 | Point d'arrêt $v_A=0$ ; $\operatorname{div}\vec{v}=0$ → flux conservé dans un tube de champ ; $v_A<v_C<v_B$ ; Bernoulli entre B et C | $p_B<p_C$ |
| Q23–Q24 | Gaz parfait $pV=(m/M)RT$ → $\mu=pM/(RT)$ ; fosse à froid ; ouverture en C car $p_C>p_B$ | air froid dense en bas, aération basse sans refroidir le couchage |
| Q25–Q26 | $\partial_t\mu+\operatorname{div}\vec{j}=0$ → $\operatorname{div}\vec{j}=0$ ; flux à travers l'hémisphère $2\pi r^2$ (demi-espace) | $j(r)=I/(2\pi r^2)$ |
| Q27–Q29 | Loi d'Ohm locale $\vec{j}=\gamma\vec{E}$ ; $E_r=-dV/dr$ ; $V(\infty)=0$ ; puits $-I$ en B | $\vec{E}=\rho I\vec{u_r}/(2\pi r^2)$ ; $V_A=\rho I/(2\pi r)$ ; $V(M)=\rho I(1/r_A-1/r_B)/(2\pi)$ |
| Q30–Q31 | $\Delta V = V(M)-V(N)$ factorisé ; plan médiateur $r_A=r_B$ | $\rho=2\pi\Delta V/(fI)$, $f=1/AM-1/BM-1/AN+1/BN$ ; $V=0$ sur le plan médiateur |
| Q32 | Méthode : M sur +0,02 V, N sur −0,02 V, $\Delta V=0{,}04$ V, $I=0{,}1$ A, $f$ lu sur la figure 14 | $\rho=2{,}51/f\ \Omega\cdot$m ; valeur numérique non déductible (figure image) — limite signalée |
| Q33 | Profondeur sondée croissante avec AB (fig. 15) | grande distance AB pour la profondeur ; non, AB petit pour la surface |
| Q34–Q37 | Document 2 (texte lisible) : pression décroissante, recombinaison d'autant plus lente que $p$ est faible ; couche D (2 Pa, ions polyatomiques) à recombinaison immédiate ; F2 au-dessus du pic (diffusion ambipolaire) | explications conformes au document |
| Q38–Q39 | $[\lambda]$ : $-\lambda\vec{v}$ force → kg·s⁻¹ ; termes identifiés ; $evB/eE\sim v/c\ll 1$ | $[\lambda]=\text{kg}\cdot\text{s}^{-1}$ ; termes frottement et magnétique négligeables |
| Q40–Q43 | $d/dt\to i\omega$ ; $\vec{v}=ie\vec{E}/(m\omega)$ ; $\vec{V_i}=-(m/M_i)\vec{v}$ ; $M_{air}=28{,}8$ g/mol, $m_p\approx 2000m$ → $|V_i/v|\approx 1{,}7\times10^{-5}$ ; $\vec{j}=-ne\vec{v}$ | $\sigma=-ine^2/(m\omega)$ |
| Q44–Q45 | Analogie loi d'Ohm locale ; $p_v=\frac12\operatorname{Re}(\sigma)|\vec{E}|^2$ | conductivité complexe ; $p_v=0$ (pas de pertes sans collisions) |
| Q46–Q48 | Maxwell dans le plasma ; rot rot + quasi-neutralité $\rho=0$ + $\vec{j}=\sigma\vec{E}$ ; OPPH | $k^2=(\omega^2-\omega_P^2)/c^2$, $\omega_P=\sqrt{ne^2/(m\varepsilon_0)}$ : relation de dispersion, pulsation de plasma |
| Q49–Q50 | $k^2>0$ ssi $\omega>\omega_P$ ; $k$ imaginaire pur sinon ; $v_p=\omega/k$, $v_g=d\omega/dk=c^2/v_p$ | filtre passe-haut, onde évanescente si $\omega<\omega_P$ ; $v_p>c$ mais $v_g<c$ |
| Q51 | $n_{max}=\varepsilon_0 m\omega^2/e^2$, $\omega=2\pi/30\approx0{,}209$ rad/s (T=30 s, cas le plus contraignant) | $n_{max}\approx1{,}4\times10^{-5}$ m⁻³ ; $n_{D,E,F}=10^{10}$–$10^{12}$ m⁻³ ≫ $n_{max}$ → ondes évanescentes, courants telluriques engendrés localement |
| Q52–Q54 | Structure OPPH $\vec{B}=(\vec{k}\wedge\vec{E})/\omega$ (fig. 16 : $\vec{E}\parallel\vec{u_x}$, $\vec{k}\parallel-\vec{u_y}$) ; $h\ll\lambda,\delta$ ; loi de Lenz | $\vec{B}\parallel\vec{u_z}$ ; $B$ uniforme sur la spire ; courants de Foucault s'opposant à la pénétration de l'onde |
| Q55–Q58 | Spire = maille $e+R+L$ ; $e=-d\Phi/dt-L\,di/dt$, $\Phi=B_0ah\cos\omega t$ ; loi des mailles ; amplitude complexe | $di/dt+i/\tau=(B_0ah\omega/L)\sin\omega t$, $\tau=L/R$ ; $I_m=B_0ah\omega/\sqrt{R^2+L^2\omega^2}$ |
| Q59–Q60 | $R\approx 2a/(\gamma d^2)=10^9\ \Omega$ (avec $\gamma=20$ mS·m⁻¹ = 2,0×10⁻² S·m⁻¹), $L\omega=6{,}3\times10^{-4}\ \Omega\ll R$ | $I_m\simeq B_0h\omega\gamma d^2/2$ ; $J_m=B_0h\omega\gamma/2\approx6{,}3\times10^{-7}$ A·m⁻² ≈ 0,63 A·km⁻², même ordre que 2 A·km⁻² |
| Q61 | Champ secondaire des courants induits mesurable en surface ; station fixe = référence, station mobile = cartographie | cartes de conductance apparente des sols |

## Erreurs trouvées et corrigées pendant la rédaction/relecture

1. **Q49 (brut)** : un caractère de contrôle (octet 0x0E, venue d'une séquence d'échappement indue) s'était glissé dans la phrase introductive ; la ligne a été réécrite et le fichier relu en entier : plus aucun caractère de contrôle dans les trois fichiers.
2. **Q17 (guide, bloc PIEGE)** : coquille de rédaction (« Relire lüll_enum… ») remplacée par une phrase propre.
3. **Calculs numériques refaits à la main** : Q16 ($3{,}5/1{,}45=2{,}41$), Q17 ($31{,}25/1{,}525=20{,}49$, gain $18{,}1\ ^\circ$C), Q18 ($Re_1\approx4{,}0\times10^6$, $Re_2\approx1{,}1\times10^7$), Q42 ($1/(28{,}8\times2000)\approx1{,}7\times10^{-5}$), Q51 ($n_{max}\approx1{,}4\times10^{-5}$ m⁻³), Q59 ($R=2\times1000/(2{,}0\times10^{-2}\times10^{-4})=10^9\ \Omega$), Q60 ($J_m\approx6{,}3\times10^{-7}$ A·m⁻²). Aucun écart.
4. **Pièges d'énoncé tranchés après relecture** : Q17 « augmente de moitié » lu comme ×1,5 (et non ÷2) — cohérent avec le « presque 20 °C » de Wikipédia ; Q26 le sol est un demi-espace (hémisphère $2\pi r^2$, facteur 2) ; Q51 la période la plus contraignante est $T=30$ s (plus basse fréquence) ; Q59 $\gamma = 20$ mS·m⁻¹ et non 20 S·m⁻¹ (d'où $R\approx10^9\ \Omega$ et $L\omega\ll R$).
5. Aucune erreur de physique relevée après relecture des 61 solutions.

## Limites de la source (figures)

- Les **figures 1 à 17** du sujet sont des images dans le PDF ; l'extraction texte (`sujet.txt`) n'en conserve pas le contenu. Le document 2 (ionosphère) est en revanche entièrement en texte.
- **Figure 4 (Q10–Q11)** : courbe $\lambda(\rho)$ image ; le sens croissant de $\lambda(\rho)$ (neige d'autant meilleure conductrice qu'elle est tassée) et la lecture $\lambda(200\ \text{kg/m}^3)\approx0{,}25$ W·m⁻¹·K⁻¹ sont des lectures graphiques usuelles, signalées comme telles dans les solutions ; $R_{th}\approx0{,}07$ K/W en dépend.
- **Figure 7 (Q18)** : courbe $h(Re)$ image ; l'argument retenu (mêmes grands $Re$ pour 70 et 200 km/h, et $R_{cc,ext}\ll R_{igloo}$) est un ordre de grandeur indépendant de la lecture fine.
- **Figure 8 (Q19–Q21)** : lignes de champ image ; $v_A=0$ (point d'arrêt) est déductible de la position de A, et le classement $v_C<v_B$ est confirmé par Q22 ($p_B<p_C$ impose $v_B>v_C$).
- **Figure 14 (Q32)** : carte des équipotentielles image ; les distances AM, BM, AN, BN ne sont pas lisibles dans le texte → la **valeur numérique de $\rho$ n'est pas déductible du texte seul** : méthode complète et formule $\rho = 2\pi\Delta V/(fI) = 2{,}51/f\ \Omega\cdot$m données, avec la variante $\rho\approx1{,}26\,r\ \Omega\cdot$m si les équipotentielles sont des cercles de rayon $r\ll AB$ ; la conclusion sur la nature du milieu se fait alors par le tableau de l'énoncé. Rien n'a été inventé.
- **Figure 15 (Q33)** : pénétration des lignes de courant image ; la règle physique (profondeur sondée croissante avec AB) est donnée.
- **Figure 16 (Q52)** : directions de $\vec{E}$, $\vec{k}$ et des axes déductibles du texte (E horizontal, k vertical vers le sol) → $\vec{B}\parallel\vec{u_z}$ par la relation de structure.
- Les quelques artefacts d'extraction du `sujet.txt` (« stimer », « onclure », « quer ») ont été lus comme « estimer », « conclure », « que ».

## Cohérence de forme (contrat éditorial)

- En-têtes conformes : `# CCINP TPC — Physique 2022 · Corrigé` (brut), `· Corrigé guidé` (guide), `· Revue` (revue) ; avertissement en italique ; ligne `**Rédaction** · mistral-large-4 high · vitesse non renseignée` ; pas de `meta.json` produit (hors périmètre demandé).
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guide ; questions en `### Q<n>` suivies de `#### Solution` dans les deux fichiers (61 questions dans chacun).
- Guide : au moins une indication `> [!INDICATION]` avant **chaque** `#### Solution` (1 à 2 indications graduées par question) ; blocs `> [!METHODE]` / `> [!PIEGE]` ajoutés seulement quand ils apportent quelque chose ; rappels/compléments de cours en tête de chaque partie ; aucun bloc d'encadré dans le brut.
- Tailles : brut ≈ 36,2 Ko, guide ≈ 61,1 Ko, soit un ratio ≈ **1,69 ≥ 1,2**.
- LaTeX : aucun `\begin{align}`, `\newcommand` ou TikZ ; aucune matrice (donc pas de `pmatrix` nécessaire) ; une seule relation par bloc `$$…$$` ; `$$` toujours par paires.
- UTF-8 sans emoji ; aucun caractère de contrôle (vérifié après la correction du point 1 ci-dessus).

## Points de vigilance laissés au lecteur

- **Q10–Q11, Q32** : les valeurs numériques dépendent de lectures graphiques sur des figures images (4 et 14) ; si le PDF original différait de l'extraction, seules ces lectures changent, pas les méthodes.
- **Q17** : le sens « augmente de moitié » = ×1,5 est retenu ; il est cohérent avec le gain calculé (≈ 18 °C) et l'extrait de Wikipédia cité dans l'énoncé.
- **Q51** : le choix de $T=30$ s (fréquence la plus basse de la gamme 10–30 s) est le cas le plus contraignant pour laisser passer toute la gamme ; avec $T=10$ s, $n_{max}\approx1{,}2\times10^{-4}$ m⁻³, la conclusion est inchangée.
- **Q59** : la simplification $I_m\simeq B_0h\omega\gamma d^2/2$ repose sur $R\approx10^9\ \Omega \gg L\omega = 6{,}3\times10^{-4}\ \Omega$ ; elle a été vérifiée numériquement avec $\gamma = 20$ mS·m⁻¹.
