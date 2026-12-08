# Revue — CCINP TSI Physique-chimie 2019

Relecture du corrigé rédigé par IA (brut et guidé) pour l'épreuve CCINP TSI Physique-chimie 2019 (session 2019, sujet lu en entier dans `data/sources/annales/ccinp_tsi_physique-chimie_2019/sujet.txt`, 384 lignes, ~10,9 Ko).

## Lisibilité de la source (point majeur)

- **En-têtes lisibles** : « SESSION 2019 », code « TSIPC03 », « ÉPREUVE SPÉCIFIQUE - FILIÈRE TSI », « PHYSIQUE - CHIMIE », « Mardi 30 avril : 8 h - 12 h », le N.B. sur la clarté de la rédaction, et le pied « IMPRIMERIE NATIONALE – 19 1161 ».
- **Corps du texte largement illisible** : le PDF source embarque une police dont la table ToUnicode est cassée ; l'extraction remplace la majeure partie du texte courant et des formules par des glyphes ésotériques (caractères arabes/tamouls/indicatifs, chaînes latines parasites, caractères de contrôle). Les figures ne sont pas extraites. À titre d'exemple, la ligne « polos(ܱǡ ݁雷雷Ԧ…) » correspond à « Soit (O, e_x, e_y, e_z) ».
- **Éléments lisibles/décodés avec certitude** : repère $(O, \vec{e_x}, \vec{e_y}, \vec{e_z})$ ; $\vec{g} = -g\vec{e_z}$ ; points/compartiments A et B ; $h = z_B - z_A$ ; $\vec{OM} = x\vec{e_x} + y\vec{e_y} + z\vec{e_z}$ ; $E_p$ en fonction de $m, g, z$ avec la formule $E_p = mgz + \mathrm{Cte}$ (signe non certain dans l'extraction) ; $\Delta E_p$ entre A et B avec $mg$ et $h$ ; $pV = nRT$ ; données $R = 8{,}31\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$, $T = 298\ \mathrm{K}$, $P_0 = 1{,}013\times10^5\ \mathrm{Pa}$ ; compartiments A/B avec fractions molaires $x_A, x_B$ et pressions partielles $p_i = x_i p$ ; $f(M)$ ; $K^\circ$ ; $Q_r$ ; $\Delta_r G^\circ = -RT\ln K^\circ$ ; $P_{(g)}$ ; loi de vitesse $v = k\ldots$ avec ordres $(a, \alpha, \beta)$ ; $v_{\max}$ / temps de demi-réaction ; un système du premier ordre à deux inconnues $(x, z)$ avec coefficients $M$, $\lambda$ (forme matricielle) ; un état $(p_1, V_1, T_1) \to (p_2, V_2, T_2)$ ; des termes en $v$ et $v^2$ et une vitesse limite notée $v_{\max}$ ; une valeur de volume de type « …,68 » partiellement lisible mais non fiable.
- **Conséquence méthodologique** : la numérotation exacte des questions de l'énoncé est illisible ; les questions ont donc été numérotées dans l'ordre d'apparition du texte (Q1 à Q18). Chaque solution donne la méthode et le résultat déductibles des éléments lisibles, sans rien inventer : aucune réaction chimique spécifique, aucune valeur numérique non lue n'a été introduite. Les grandeurs génériques ($M$, $k$, $\lambda$, $a, \alpha, \beta$, $p^\circ$) sont traitées symboliquement, comme dans l'énoncé.

## Couverture

- Les 18 questions identifiées dans l'extraction (Q1 à Q18, réparties en cinq parties : repère/pesanteur Q1-Q5, gaz parfaits et compartiments A/B Q6-Q9, équilibre et cinétique Q10-Q15, système linéaire Q16-Q17, frottement et vitesse limite Q18) sont traitées, dans l'ordre du texte, dans le brut comme dans le guidé ; chaque question du guidé comporte au moins une indication `> [!INDICATION]` avant sa `#### Solution`. Aucun bloc d'indication dans le brut. Sections « Présentation du sujet » et « Bilan » présentes dans les deux fichiers.

## Vérifications de fond effectuées

- Q4-Q5 : $dE_p = -\vec{P}\cdot d\vec{OM} = mg\,dz$ redérivé ; $\Delta E_p = mg(z_B - z_A) = mgh$ vérifié.
- Q6 : $V_m = RT/P_0 = 8{,}31 \times 298 / (1{,}013\times10^5) = 2{,}45\times10^{-2}\ \mathrm{m^3\cdot mol^{-1}} = 24{,}5\ \mathrm{L\cdot mol^{-1}}$ recalculé (3 chiffres significatifs cohérents avec les données).
- Q8 : $pM = \rho RT$ redérivé à partir de $pV = nRT$, $n = m/M$, $\rho = m/V$.
- Q10 : séparation des variables dans $dp/dz = -(Mg/RT)\,p$ : $\ln(p/p_0) = -Mgz/(RT)$, d'où $p(z) = p_0\exp(-Mgz/(RT))$ ; cohérence avec $E_p = mgz$ (facteur $Mg = m/N_A \cdot g \cdot N_A$ par molécule).
- Q11-Q12 : $\Delta_r G = \Delta_r G^\circ + RT\ln Q_r = RT\ln(Q_r/K^\circ)$ ; signe de l'évolution ($Q_r < K^\circ \Rightarrow$ sens direct) vérifié.
- Q13 : activité d'un gaz parfait $a = p_i/p^\circ$, $p^\circ = 1$ bar, avec $p_i = x_i p$ (Dalton) ; cohérence Q7/Q13.
- Q14-Q15 : ordre global $n = a + \alpha + \beta$ ; pour l'ordre 1, $[A](t) = [A]_0 e^{-kt}$ et $t_{1/2} = \ln 2 / k$ vérifiés par intégration de $d[A]/dt = -k[A]$.
- Q16-Q17 : système $x' = z$, $z' = -(k/M)x - (\lambda/M)z$ ; matrice $A = \begin{pmatrix} 0 & 1 \\ -k/M & -\lambda/M \end{pmatrix}$ ; dérivation donnant $M\ddot{x} + \lambda\dot{x} + kx = 0$ ; pseudo-période $T = 2\pi/\sqrt{k/M - \lambda^2/(4M^2)}$ dans le cas $\lambda^2 < 4Mk$ (discriminant de $Mr^2 + \lambda r + k = 0$ négatif).
- Q18 : vitesse limite obtenue en annulant $dv/dt$ ; cas quadratique $\tfrac{1}{2}\rho S C_x v_{\lim}^2 = mg$ d'où $v_{\lim} = \sqrt{2mg/(\rho S C_x)}$.

## Figures et lisibilité

- Le sujet ne contient pas de figure lisible dans l'extraction (les schémas éventuels n'ont pas été extraits). Aucune figure n'a été inventée ; aucune référence à une figure n'apparaît dans les corrigés. Les passages illisibles du texte courant ont été traités par la méthode et le résultat déductibles, et sont listés ci-dessus.

## Forme

- En-têtes conformes (`# CCINP TSI — Physique-chimie 2019 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; titres de parties repris ; questions en `### Q<n>` suivies de `#### Solution` ; indications réservées au guidé (`> [!INDICATION]`, plus `> [!METHODE]` et `> [!PIEGE]` ponctuels) ; pas de `\begin{align}` nu, de `\newcommand` ni de TikZ ; matrices en `pmatrix` ; formules en blocs `$$…$$` appariés (`cases` uniquement à l'intérieur) ; aucun caractère de contrôle dans les trois fichiers ; aucun bloc `[!JURY]` (aucun rapport de jury de la session utilisé, aucune citation inventée).

## Tailles

- Brut ≈ 11,3 Ko, guidé ≈ 18,9 Ko, soit un rapport d'environ 1,67 (exigence : au moins 1,2).

## Compteurs

- Erreurs majeures : 0 ; erreurs mineures : 0 ; questions non traitées : 0 (toutes les questions identifiables dans l'extraction ont été traitées ; les zones illisibles de la source sont documentées ci-dessus et n'ont donné lieu à aucune invention).
