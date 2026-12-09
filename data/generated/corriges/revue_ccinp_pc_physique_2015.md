# CCINP PC — Physique 2015 · Revue du corrigé

Relecture du corrigé rédigé par IA (brut et guidé) à partir de `data/sources/annales/ccinp_pc_physique_2015/sujet.txt`.

## Source et limites de lecture

- Le sujet a été extrait en **texte sans OCR** : les 16 figures (schémas de la plaque, profils proposés figure 3, conduitte, champs électriques figures 12–14, principe du condensateur figure 15, transducteur électromagnétique figure 16, schémas optiques figures 7–9, modèle masse-ressort figure 11) sont des **images sans texte**.
- Conséquence appliquée partout : pour les questions appuyées sur une figure, la **méthode est donnée** et la **réponse déductible du texte** est fournie ; aucune valeur de figure n'est inventée. C'est signalé dans la présentation du brut et du guidé.

## Questions traitées

**37/37 questions traitées**, dans la numérotation du sujet : Q1–Q16 (A.1.1–A.3.5.f), Q17–Q21 (B.1.1–B.4), Q22–Q37 (C.1.1–C.4). Aucune question sautée.

## Points de vigilance liés à l'extraction (résolus explicitement)

- **Figure 3 (Q5, A.2.1)** : les quatre profils proposés sont des images. Corrigé : classement par critère physique (continuité en $x=e_1$, rapport des pentes $\lambda_A/\lambda_B$, pas de saut) ; un profil rectiligne n'est possible que si $\lambda_A=\lambda_B$, un profil avec saut est impossible. La température d'interface est donnée par les résistances thermiques en série. La lecture individuelle de chaque profil de la figure n'est pas possible : la règle de décision livrée couvre les quatre cas.
- **Figures 7–9 (Q18, Q20, B)** : schémas optiques non OCRisés. Corrigé : description textuelle du trajet des rayons (convergence en B1 dans le plan focal image de O1, $F_1'B_1 = -f_1'\tan\theta$, émergence parallèle sous $\theta'$), vérification du caractère afocal, grossissement $G = 50$, pupille de sortie $D = D_1/G = 2{,}0$ mm, champ limité par l'oculaire ($\theta_{max} \approx (D_2/2)/f_2' \approx 8{,}6°$, ordre de grandeur).
- **Figure 11 (Q24, C)** : modèle masse-ressort. La fonction de transfert affichée dans le texte ($H = \omega_0^2/(\omega_0^2-\omega^2+j\omega\omega_0/Q)$) est reprise telle quelle ; le PFD de Q27 est écrit de manière cohérente avec cette forme (filtre passe-bas d'ordre 2).
- **C.2.4** : l'expression OCRée du facteur de qualité ($N = \lambda/(k\cdot m)$) est incohérente dimensionnellement. Corrigé : on retient la forme standard $Q = m\omega_0/\lambda = \sqrt{km}/\lambda$, cohérente avec la forme canonique affichée en C.2.
- **A.3.5.b** : la « valeur de $G$ » est calculée avec le débit $D_m = 1$ kg·s$^{-1}$ imposé en A.3.3 (texte : « nous considérerons désormais un débit massique de 1 kg·s$^{-1}$ »).

## Cohérences vérifiées

- $\phi_L = 150$ kW·m$^{-1}$ (donné en A.3.2) = $P_{th}/H = 150$ kW / 1 m : le canal reçoit toute la puissance de la plaque — cohérent.
- $h_s = h_e + \phi_L H/D_m = 872 + 150 = 1022$ kJ/kg $< h' = 1260$ kJ/kg à 6,89 MPa : écoulement monophasé liquide (Q9) ; $T_{sat} = 558$ K non atteinte.
- Pertes de charge à $D_m = 1$ kg·s$^{-1}$ : $G = 2{,}67\times10^3$ kg·m$^{-2}$·s$^{-1}$, $\Delta P_{acc} \approx 0{,}53$ kPa, $\Delta P_{grav} \approx 8{,}2$ kPa, $D_H = 2d = 10$ mm, $Re \approx 2{,}0\times10^5 > 2500$ (Blasius, $f \approx 1{,}5\times10^{-2}$), $\Delta P_{frott} \approx 6{,}4$ kPa, total $\Delta P_t \approx 15{,}1$ kPa. Cohérence pompe : $(D_m/\bar\rho)\Delta P_t \approx 18{,}2$ W $\approx W_{pompe} = 18$ W, et $\Delta P_t \ll 6{,}89$ MPa (0,2 %) : l'hypothèse de pression constante est validée a posteriori.
- Q3/Q4 : $T_{max} = 540 + \phi_v e^2/(2\lambda) \approx 814$ K (cas symétrique) ; cas 580/540 K : $x_{max} = -73$ µm, $T_{max} \approx 834$ K — le sommet se rapproche de la paroi la plus chaude, cohérent avec le signe de $T_2-T_1$.
- Q25 : $Z_{vib} = a_{max}/\omega^2 = 5/(2\pi\times200)^2 \approx 3{,}2$ µm (l'énoncé annonce 3 µm) ; $E = \frac{1}{2}m a_{max}^2/\omega^2 \approx 8$ nJ pour 1 g.

## Erreurs trouvées et corrections

- **Aucune erreur majeure** (pas de contresens physique, pas de question non traitée, pas de résultat numérique aberrant).
- Erreurs mineures / arrondis : valeurs numériques arrondies au niveau des données ($T_{max}$ à 1 K près, $\Delta P$ à 0,1 kPa près) ; $\theta_{max}$ du problème B donné comme ordre de grandeur (figure 9 illisible) ; classification des profils de la figure 3 livrée comme règle de décision (figure illisible).
- Formulation : dans le guidé, la forme canonique du 2nd ordre est écrite $1/(1-r^2+jr/Q)$ avec $r = \omega/\omega_0$, équivalente à la forme affichée du sujet ; signalé pour éviter toute confusion de lecture.

## Conformité de forme

- En-têtes conformes (`· Corrigé` / `· Corrigé guidé`), avertissement non officiel, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; 37 questions `### Q<n>` avec `#### Solution` dans les deux fichiers ; `> [!INDICATION]` avant chaque solution du guidé ; taille du guidé \> 1,2 × celle du brut.
- LaTeX : pas de `\begin{align}`, `\newcommand` ni TikZ ; pas de matrice ; blocs `$$` par paires, une seule relation par bloc ; aucun caractère de contrôle.
- Trois fichiers exactement dans `data/generated/corriges/_lot/ccinp_pc_physique_2015/` (brut, guidé, revue) ; pas de `meta.json`.
