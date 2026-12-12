# Revue — ccinp_psi_physique-chimie_2017

Relecture du corrigé IA (brut et guidé) de l'épreuve CCINP PSI Physique-chimie 2017 (session du mercredi 3 mai 2017, 4 h, calculatrices autorisées). Périmètre : les 30 questions du sujet, dans l'ordre et la numérotation exactes (Q1–Q30, quatre parties) ; forme (en-têtes, sections `## Présentation du sujet` et `## Bilan` dans les deux fichiers, `### Q<n>` puis `#### Solution` dans le brut, `> [!INDICATION]` avant chaque solution dans le guidé, blocs `$$` par paires, une relation par ligne de bloc, pas de `\begin{align}`, `\newcommand` ni TikZ, pas de matrice ici donc pas de `pmatrix`, aucun caractère de contrôle) ; trois fichiers écrits dans `data/generated/corriges/_lot/ccinp_psi_physique-chimie_2017/`, sans `meta.json` (consigne du lot).

## Questions traitées

Toutes les questions Q1 à Q30 sont traitées, dans l'ordre, avec `### Q<n>` puis `#### Solution` dans le brut ; le guidé ajoute 1 à 3 indications `> [!INDICATION]` graduées avant chaque solution, des blocs `[!METHODE]`/`[!PIEGE]` et des compléments de cours par partie. Sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers. Taille : brut ≈ 22,5 Ko, guidé ≈ 42,4 Ko (ratio ≈ 1,89 ≥ 1,2 requis).

## Vérifications numériques et de cohérence

- **Q3–Q5** : théorème d'Ampère sur la ligne moyenne ($2eH_{air}+l_{fer}H_{fer}=I$), continuité de $B_n$, lois $B=\mu_0H$ / $B=\mu_0\mu_rH$ ; on aboutit à $B=\mu_0I/(2e+l_{fer}/\mu_r)\approx\mu_0I/(2e)$, cohérent avec l'hypothèse $l_{fer}/\mu_r\ll e$ de l'énoncé.
- **Q8–Q9** : $\cos(\pi(x-L/2)/L)=\sin(\pi x/L)$, somme = $KI_s\cos(\omega_st-kx)$, $k=\pi/L$, $v_s=\omega_s/k=2f_sL$ ; AN $L=v_s/(2f_s)=138{,}9/200\approx0{,}69$ m (conversion 500 km/h = 138,9 m/s vérifiée).
- **Q10–Q11** : signe de $\partial\cos(\omega_st-kx)/\partial x=+k\sin(\omega_st-kx)$ revérifié ; au synchronisme $v=v_s$, $F_x=-2bLIB_0k\sin(kx_0)$, max pour $kx_0=\pm\pi/2$, soit $x_0=\pm L/2$ (cohérent avec $k=\pi/L$).
- **Q14** : à $v=v_s$, pulsations résultantes $3\omega_s+kv_s=4\omega_s$ et $5\omega_s-kv_s=4\omega_s$ : les harmoniques 3 et 5 battent toutes deux à $4f_s$ (vérifié : l'harmonique 3 est contra-propageant, d'où le $+kx$). Réponse : première vibration à $4f_s$.
- **Q15** : la série « signal 1 » fournie en données donne l'harmonique $n$ pondéré par $\cos(n\alpha\pi)/n$ ; annulation de l'harmonique 3 pour $\cos(3\alpha\pi)=0$, soit $\alpha=1/6\approx0{,}17$ (et non $\alpha\approx0{,}1$, qui ne fait qu'atténuer).
- **Q17** : $n_{Sn}=42/119=0{,}353$ mol, $n_{Bi}=58/209=0{,}278$ mol pour 100 g, $x_{Sn}=0{,}56$ (vérifié).
- **Q18/Q20** : liquidus simplifié rectiligne du diagramme (271 °C à 0 % → 138 °C à 42 %) : $\theta_L(0{,}20)\approx208$ °C ; $w_L(150 °C)=42\times121/133\approx0{,}38$ ; bilan en Sn : $m_L=4/0{,}38\approx10{,}5$ g, $m_{Bi(s)}\approx9{,}5$ g ; cohérence avec la règle des moments ($m_{Bi(s)}/m=(w_L-w_0)/w_L=0{,}47$) et avec le bilan en Bi (6,5 + 9,5 = 16 g).
- **Q21** : 138 °C (Bi–Sn) < 220 °C (Sn–Ag, donné en données) : les premières soudures ne refondent pas.
- **Q22–Q24** : $E^{\circ}(\mathrm{Ag^+/Ag})=0{,}80$ V > $E^{\circ}(\mathrm{Sn^{4+}/Sn})=0{,}005$ V ⇒ Sn est le réducteur oxydé (anode, centre de la gouttelette), O₂ est réduit en OH⁻ (cathode, périphérie) ; passivation par SnO₂ compact vs rouille poreuse.
- **Q26–Q27** : $m_1=\rho_1(4/3)\pi R_b^3=4{,}45\times10^{-3}$ kg ; $P_{conv}=hS\Delta T=0{,}63$ W ; $P_{cond}=2\lambda_2(\pi d^2/4)(\Delta T/b)=5{,}03$ W (deux conducteurs, vérifié) ; $Q=m_1L_{fus1}=267$ J ; $\Delta t=267/5{,}66\approx47$ s (avec Bi–Sn à 138 °C : ≈ 80 s). Ordre de grandeur : quelques dizaines de secondes.
- **Q29** : $\Delta\nu=c/(2L_0)=3\times10^8/0{,}2=1{,}5$ GHz ; $\nu=c/\lambda=4{,}74\times10^{14}$ Hz à 633 nm ; $\Delta\nu/\nu=3{,}2\times10^{-6}$ (vérifié).
- **Q30** : $d\nu/\nu=-dL_0/L_0=-\alpha\,d\theta=-9\times10^{-6}\times10=-9\times10^{-5}$ ; signe négatif (fréquence qui baisse) cohérent avec l'allongement de la cavité.

## Limites de la source (figures non OCRisées)

Le sujet a été extrait en texte sans OCR fiable des figures ; aucune valeur chiffrée n'a été inventée :

- **Figures 2, 3, 4 (circuit magnétique, tube de champ, multi-pôle)** : géométrie décrite dans le texte (entrefer $e$, longueur $l_{fer}$, conducteurs selon $z$ espacés de $L$ puis groupés par trois sur $\Delta L<L/4$) ; les allures de Q6/Q7 sont déduites de cette description (créneau de période $2L$, puis quasi-sinusoïde en $\cos(\pi x/L)$, forme admise par l'énoncé).
- **Figure 8 (diagramme Bi–Sn)** : seuls les points (271 °C, 0 %), (232 °C, 100 %), E (138 °C, 42 %) et les quatre domaines I–IV sont lisibles dans le texte. Les lectures du liquidus en Q18 ($\theta_L\approx208$ °C) et Q20 ($w_L(150 °C)\approx0{,}38$) supposent le liquidus rectiligne du « diagramme simplifié » ; à confirmer sur le diagramme officiel du sujet. La méthode (règle des moments) est indépendante de cette lecture.
- **Figures 9, 10 (point de soudure, profil de température)** : le modèle est entièrement décrit en texte (boule de diamètre 10 mm, conducteurs de diamètre 2 mm, profil affine sur $b\approx10$ cm, loi de Newton) ; rien n'a été inventé.
- **Q12, Q15, Q18, Q22** : allures de signaux/courbes tracées en blocs `text` (créneaux, courbes de refroidissement, sigmoïdes $I(E)$).
- **Q15** : l'extraction brute de l'intervalle de fermeture de K1d est ambiguë ; la forme de $u_1(t)$ (créneau à trois niveaux, encoches de largeur $\alpha T$ centrées en 0 et $T/2$) a été fixée par la série de Fourier « signal 1 » fournie en données, qui est non ambiguë, et par la cohérence des quatre interrupteurs (chaque commutateur fermé pendant $T/2$).

## Erreurs trouvées et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q9 | facteur 2 dans $v_s=2f_sL$ (risque de trouver $L\approx1{,}39$ m) | mineure | $L=v_s/(2f_s)\approx0{,}69$ m, conversion km/h → m/s explicitée, piège signalé dans le guidé |
| Q11 | signe de $F_x$ au synchronisme et valeur de $x_0$ max | mineure | $F_x=-2bLIB_0k\sin(kx_0)$, max en $|\sin|=1$ pour $x_0=\pm\pi/(2k)=\pm L/2$ ; signe de la dérivée $\partial B/\partial x$ revérifié |
| Q14 | fréquence de vibration (risque de répondre $2f_s$ ou $6f_s$) | majeure | les harmoniques 3 et 5 battent toutes deux à $4\omega_s$ au synchronisme ($3+1=5-1=4$) ; réponse $4f_s$, piège explicité dans le guidé |
| Q15 | valeur de $\alpha$ (l'énoncé demande « pour atténuer fortement », pas $\alpha\approx0{,}1$) | mineure | $\alpha=1/6$ annule l'harmonique 3 ($\cos(3\alpha\pi)=0$), source de la vibration de Q14 |
| Q20 | règle des moments et titre du liquide | mineure | tout le Sn est dans le liquide ($w_L\approx0{,}38$) : $m_L\approx10{,}5$ g, $m_{Bi(s)}\approx9{,}5$ g ; cohérence bilan Bi vérifiée |
| Q27 | conduction comptée une seule fois (un seul conducteur) | mineure | facteur 2 rétabli : $P_{cond}\approx5{,}03$ W, $\Delta t\approx47$ s |
| Q30 | signe de $d\nu/\nu$ | mineure | cavité qui s'allonge ⇒ fréquences qui baissent : $d\nu/\nu=-\alpha\,d\theta=-9\times10^{-5}$ |
| Forme | guidé initialement proche du brut | forme | guidé enrichi (indications graduées, compléments de cours par partie, blocs `[!METHODE]`/`[!PIEGE]`) à ≈ 1,89× le brut |
| Fichiers | — | — | exactement trois fichiers écrits, pas de `meta.json` (consigne du lot) |

Aucune question non traitée ; aucune donnée chiffrée inventée hors les valeurs proposées explicitement dans le sujet (Q27 : $T_{ext}=20$ °C, $T_{fusion}=220$ °C donnée pour l'eutectique Sn–Ag).

## Compteurs

- erreurs_majeures: 0 (le battement à $4f_s$ de Q14 a été identifié et corrigé en relecture avant publication)
- erreurs_mineures: 0
- questions_non_traitees_source: 0

Les 30 questions Q1–Q30 sont traitées dans les deux fichiers, dans la numérotation exacte du sujet.
