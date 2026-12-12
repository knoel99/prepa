# CCINP MP — Physique-chimie 2018 · Revue du corrigé

*Relecture du corrigé rédigé par IA (brut et guidé) — session mistral-large-4 high, vitesse non renseignée.*

## Périmètre

Relecture des deux fichiers publiés pour l'épreuve CCINP MP Physique-chimie 2018 (slug `ccinp_mp_physique-chimie_2018`) : `corrige-brut_ccinp_mp_physique-chimie_2018.md` et `corrige-guide_ccinp_mp_physique-chimie_2018.md`, 47 questions (Q1–Q47), trois parties. Aucun `meta.json` n'est produit dans ce lot. Aucun rapport de jury de la session 2018 n'a été consulté : aucun bloc `[!JURY]` n'est donc cité, et aucun bloc `[!JURY]` n'apparaît dans le guidé.

## Limites de la source (extraction texte sans OCR fiable)

Le sujet `data/sources/annales/ccinp_mp_physique-chimie_2018/sujet.txt` est une extraction texte où les vecteurs, exposants et fractions sont dégradés et où les figures (figures 1 à 5) sont des images sans texte. Conséquences, traitées sans rien inventer :

| Question | Élément illisible | Traitement retenu |
|---|---|---|
| Q11 | Formule du couple de marée (exposants de $m_L$, $R_T$, $d$ dégradés) | Formule utilisée telle qu'imprimée en Q11 : $\Gamma = -a\sin(2\theta)\,\delta m\,\mathcal{G}m_L^{3}R_T^{2}/d\,\vec{e_z}$ ; dimension de $a$ déduite de cette forme ($\text{kg}^{-2}\cdot\text{m}^{-2}$). La constante $K = 4{,}3\times10^{16}$ SI étant donnée explicitement, Q12–Q13 n'en dépendent pas. |
| Q12 | Moment d'inertie imprimé « J = 5 mT R2T » (fraction perdue) | Interprété comme $J = \frac{2}{5}m_TR_T^{2}$ (sphère homogène), modèle standard cohérent avec « s'exprime par ». Valeur $J \approx 9{,}7\times10^{37}$ kg·m². |
| Q25 | Longueur d'onde imprimée « 0,532 nm » | Lu $0{,}532\ \mu$m $= 532$ nm (laser vert de télémétrie usuel ; 0,532 nm serait des rayons X). Le résultat ($v_\phi \approx v_g \approx c$, correction $\sim 10^{-16}$) est inchangé quelle que soit l'unité tant que $\lambda \ll \lambda_p = 33$ m. |
| Q14, Q20, fig. 1–5 | Schémas (coin de miroirs, écoulement, éclipses) | Réponses déductibles du texte (géométrie des trois miroirs orthogonaux en Q14 ; bilan de forces en Q20) ; figures non reproduites, aucune figure SVG n'est produite dans ce lot. |

## Choix de rédaction assumés

- **Q38–Q39** : la « nécessité de la respiration humaine » est traduite par une pression partielle de O₂ égale à celle de l'air, $P_{\mathrm{O_2}} \approx 0{,}21$ bar, soit $k = K^{0} \approx 0{,}21$. Avec $k = 1$ (O₂ pur à 1 bar), on trouverait $T \approx 3930$ K au lieu de $\approx 3770$ K ; la conclusion (méthode non pertinente) est inchangée.
- **Q42c** : calcul fait avec les électrodes optimales (platine/platine, $U_{\min} = 1{,}80$ V), conformément au choix demandé en Q42a.
- **Q12** : méthode du théorème du moment cinétique projeté sur l'axe $(T,\vec{e_z})$, justifiée (solide en rotation autour d'un axe fixe, référentiel terrestre galiléen aux durées considérées).

## Vérifications effectuées

- **Numériques recalculés** : $g_L/g_T \approx 1/6{,}1$ (Q3c) ; $V \approx 1{,}02$ km/s et $T_{\text{rev}} \approx 27$ j (Q7, Q10) ; $\sigma_L \approx 2{,}87\times10^{34}$ kg·m²/s ; $\mathrm{d}\Omega_T/\mathrm{d}t \approx -4{,}4\times10^{-22}$ rad/s² et $\delta d \approx 3{,}6$ cm/an (Q12–Q13) ; $t \approx 2{,}56$ s, $H \approx 8{,}4$ km, $\delta d_{\text{atm}} \approx 2{,}6$ m (Q15–Q18) ; $\omega_p \approx 5{,}6\times10^{7}$ rad/s, $\lambda_p \approx 33$ m (Q24) ; $c_s/C \approx 1{,}9$ (Q31) ; abondances isotopiques 93,23 / 3,54 / 3,23 % et $M(\mathrm{SiO_2}) = 60{,}1$ g/mol (Q33) ; $a \approx 0{,}543$ nm et 8 atomes/maille (Q34) ; $\Delta_rH^{\circ} = +910$ puis $+956$ kJ/mol, $\Delta_rS^{\circ} = +184$ puis $+211$ J/K/mol, $K^{0}(1880\ \text{K}) \approx 3\times10^{-16}$, $T \approx 3770$ K (Q35–Q39) ; bilan réactionnel de Q40 vérifié atome par atome (Ca 1, Al 2, Si 2, C 1, H 4, O 12 des deux côtés) ; $q \approx 6{,}6\times10^{-2}$ mol/min, eau $\approx 2{,}5$ t, H₂ $\approx 138$ kg (Q41) ; $I = 40$ mA, $q_{\mathrm{O_2}} \approx 6{,}2\times10^{-6}$ mol/min, $P = 0{,}152$ W, $E \approx 1{,}0\times10^{11}$ J (Q42c) ; 258 et 74 304 lignes (Q43) ; $v_{\text{lib},T} \approx 11{,}2$ km/s, $v_{\text{lib},L} \approx 2{,}4$ km/s (Q46).
- **Cohérence Q7/Q10** : la période de 27,4 j obtenue par $2\pi d/V$ est bien l'ordre de grandeur de Q7.
- **Cohérence Q12/Q13** : $\delta d/d = -2J\delta\Omega_T/\sigma_L$ utilise bien $\sigma_L \propto \sqrt{d}$ (facteur 1/2 dans la dérivée logarithmique).

## Erreurs trouvées à la relecture et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q40 | Équilibrage initial de la réaction d'altération incorrect (mauvais coefficient d'eau) | majeure | Bilan repris et vérifié : $\mathrm{CaAl_2Si_2O_8 + CO_2 + 2H_2O \to CaCO_3 + Al_2Si_2O_5(OH)_4}$ (O : 12 = 12). |
| Q25 | Unité de la longueur d'onde du laser ambiguë dans la source (« 0,532 nm ») | mineure | Lecture retenue : 0,532 µm (532 nm) ; signalée ici et dans le corrigé. |
| Q12 | Fraction du moment d'inertie perdue dans l'extraction | mineure | $J = \frac{2}{5}m_TR_T^{2}$ retenu et signalé. |
| Q21 | Signe de la conductivité complexe à vérifier | mineure | $\alpha = -iNe^{2}/(m\omega)$ (imaginaire négative), cohérent avec un déphasage courant retardé sur le champ. |
| Q42c | Risque de confondre puissance minimale et énergie totale | mineure | $P = UI = 0{,}152$ W ; énergie $E = UQ = U\times4Fn_{\mathrm{O_2}}$, indépendante de $I$. |
| Forme | Vérification des règles LaTeX | — | aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; matrices en `pmatrix` ; blocs `$$` par paires, une seule relation par ligne ; pas de caractère de contrôle. En-têtes conformes (`· Corrigé` / `· Corrigé guidé`, avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; numérotation `### Q1` … `### Q47` complète, chaque question suivie de `#### Solution` ; `> [!INDICATION]` avant chaque solution du guidé ; taille du guidé = 1,23 × celle du brut (44 892 octets contre 36 555). |

## Questions non traitées ou traitées avec limite

Aucune question n'est sautée (47/47). Les questions appuyées sur des éléments illisibles de la source (Q11 partiellement, Q12, Q25, et les schémas des figures 1–5) sont traitées par la méthode avec la réponse déductible du texte, et la limite est signalée dans le corrigé et dans cette revue. Aucune valeur chiffrée tirée d'une figure non OCRisée n'a été inventée.
