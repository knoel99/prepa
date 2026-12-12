# Revue — CCINP MP Physique 2015 (corrigés brut et guidé)

Relecture des deux corrigés rédigés pour `ccinp_mp_physique_2015` (source : `data/sources/annales/ccinp_mp_physique_2015/sujet.txt`, lu en entier, 15 pages + 3 annexes + document réponse).

## Couverture

- **73 questions traitées** dans le brut et dans le guidé (73 `#### Solution` chacun) : I.1.a–c, I.2.a–d, I.3.a–c, I.4.a–b, I.5.a–f, I.6.a–c, I.7.a–d, I.8.a–d, I.9.a–c, I.10.a–d (36) ; II.1–II.5, II.6–II.10, II.11.a–e, II.12.a–d, II.13.a–e, II.14, II.15.a–d, II.16.a–e, II.17.a–b, II.18 (37). Aucune question sautée.
- Les titres de questions suivent la **numérotation exacte du sujet** (`### I.1.a` … `### II.18`), le sujet n'ayant pas de numérotation « Qn » (même convention que le corrigé 2016 de la même épreuve).
- Sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; en-têtes conformes (`# CCINP MP — Physique 2015 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`). Pas de `meta.json` (hors périmètre demandé).
- Guide : blocs `> [!INDICATION]` avant chaque solution (1 à 2 par question, gradués, aucun ne donne le résultat), blocs `[!METHODE]`/`[!PIEGE]`, compléments de cours par partie ; taille 46 534 octets ≈ **1,31 × le brut** (35 465 octets), conforme au requis ≥ 1,2×.
- LaTeX : aucun `\begin{align}`, `\newcommand`, tikz, aucune matrice ; `$$` par paires, **une relation par bloc** ; résultats finaux en `\boxed{…}`. Aucun caractère de contrôle dans les trois fichiers (vérifié par balayage des plages `\x00–\x08`, `\x0b`, `\x0c`, `\x0e–\x1f`, `\x7f` : 0 occurrence).

## Limites de la source et hypothèses (principales)

Le `sujet.txt` est une extraction texte **sans OCR des figures 1 à 10** ni des documents réponse A1–F, et avec des formules partiellement perdues. Conséquences, traitées selon la règle « méthode + réponse déductible, limite signalée, rien d'inventé » :

1. **Figures 1–4, 6–10 (schémas)** : décrits textuellement ; les questions qui s'y appuient (I.2.a, I.7.a, II.3, II.4, II.9, II.11.a, II.13.a, II.15.a) donnent la méthode de tracé ou le schéma en bloc `text`.
2. **Documents réponse A1–F** : les questions de tracé (II.3, II.4, II.9, II.11.a, II.15.a) donnent la construction ; **figures E (interfrange) et F (spectre cannelé)** illisibles : en II.16.e et II.17.b, les relations sont établies et la procédure de mesure explicitée, mais **aucune valeur graphique n'est inventée** (pas de Δx, de p0, de λp chiffrés).
3. **Formule (3)** de II.15.c restituée sous la forme standard $\delta = 2e\sqrt{n^2-\sin^2 i} + \lambda/2$, cohérente avec le « n = 1 » et le « λ/2 » lisibles dans l'extraction.
4. **Relation II.16.d** partiellement illisible dans l'extraction (fraction/racine mal placées) : reconstruite par dérivation propre de (3) à $i = 45°$ et $x = f'\tan i$, ce qui donne $\Delta x = \frac{2\lambda f'\sqrt{n^2-1/2}}{e}$ ; la reconstruction est signalée dans le brut et le guidé.
5. **Géométrie de la figure 4** (problème I, partie IV) : interprétée comme un tronçon compressible de hauteur $H-h$ entre les rayons $r_b$ (électrode centrale fixe) et $R$ (liner mobile), en série avec un tronçon mort de hauteur $h$ entre $r_b$ et $r$. Cette lecture est la seule cohérente avec I.7.c (dépendance en $\mu_0, H, h, r_b, r, R_0$) et I.8.a (« compression optimale quand le liner atteint $R = r_b$ », ce qui annule l'inductance de compression). D'où $L_{\text{eq}0} = \frac{\mu_0}{2\pi}[(H-h)\ln(R_0/r_b) + h\ln(r/r_b)]$.
6. **Valeurs approchées de l'énoncé** utilisées telles quelles : $\ln 7{,}1 \cong 2{,}0$ pour $\ln(R_0/r_b) = \ln(5{,}0/0{,}70)$ et $\ln 1{,}1 \cong 0{,}13$ pour $\ln(r/r_b) = \ln(0{,}80/0{,}70)$.

## Vérifications de cohérence effectuées

- **I.2.c / I.2.d** : $L = 2\times10^{-7} l \ln(b/a)$ redonné en H ; 0,22 µH et ≈ 49 nH.
- **I.4.b** : $10^6/10^{-7} = 10^{13}$ W = 10 TW ; rapport $10^4$ avec ~1 GW nucléaire.
- **I.8.d** : gain $= 0{,}2626/0{,}0026 \approx 101$ ; $I_{\max} \approx 101 \times 1{,}2$ MA ≈ 120 MA.
- **I.9.c / I.10** : cohérence énergétique vérifiée — avec la configuration de I.8.d, $E_0 = \frac{1}{2}L_{\text{eq}0}I_{0\text{opt}}^2 \approx 2{,}0\times10^4$ J et $\alpha \approx 100$, donc $\Delta E = \alpha E_0 \approx 2$ MJ $= \Delta E_{\text{disp}}$ : l'optimum de I.10.c retombe bien sur toute l'énergie disponible ; $E_f = E_0 + \Delta E \approx 2$ MJ cohérent avec $E_f = \frac{1}{2}L_{\text{eq}f}I_{\max}^2$. $I_{0\text{opt}} \approx 8{,}7\times10^5$ A ≈ 0,87 MA < 1,2 MA, cohérent avec l'idée que 1,2 MA coûterait trop cher en énergie.
- **II.7 / II.8** : $\overline{O_2A} = -75$ mm, $\overline{O_2A'} = +150$ mm vérifient Descartes ($1/150 + 1/75 = 1/50$) et $\gamma = -2$ ; $O_2O_1 = 200$ mm.
- **II.11.c–d / II.12.a** : chaîne croisée — II.11.d ($O_3R = 150$ mm → $R'$ en $F_2$, $\overline{O_2R'} = -50$ mm) ; II.12.a : $R''$ sur Roc (+150 mm) exige $R'$ en $p = -25$ mm, soit $\overline{F_2R'} = -\overline{F_2A} = +25$ mm, d'où $d_0 = 9\times(-75) - 300 = -975$ mm ; vérification : $R'$ en −25 mm → image par le miroir en −75 mm → image par $\mathcal{L}_2$ en +150 mm (Descartes : $1/150 = 1/50 - 1/75$) = plan de Roc. Cohérent.
- **II.12.b / II.13.d–e** : $\varepsilon_2 = 18\,e(1-1/n)$ avec $e = 0{,}1$ mm et $\varepsilon_2 = 0{,}6$ mm donne $1-1/n = 1/3$, soit $n = 1{,}5$ : valeur usuelle de l'indice du verre, ce qui valide la chaîne de signes et de facteurs (facteur 2 de l'aller-retour, facteur $(f_3'/f_2')^2 = 9$).
- **II.16.b–d** : dérivée de (3) revérifiée : $\frac{d\delta}{di} = -\frac{2e\sin i\cos i}{\sqrt{n^2-\sin^2 i}} = -\frac{e}{\sqrt{n^2-1/2}}$ à 45° ; $dx = f'\,di/\cos^2 i = 2f'\,d\alpha$ ; interfrange $\Delta x = 2\lambda f'\sqrt{n^2-1/2}/e$. Cohérent avec II.17.a (même combinaison $e\sqrt{n^2-1/2}$), ce qui rend II.18 (combinaison avec l'ordre central $en$) bien posé.

## Erreurs trouvées et corrigées pendant la relecture

- **Caractères CJK parasites** (« 折り ») introduits par inadvertance dans la première version du brut (II.11.b) : corrigés (« une fois le trajet déplié par les deux miroirs à 45° ») ; balayage final : aucun caractère CJK ni de contrôle dans les trois fichiers.
- Aucune erreur de physique relevée sur les 73 solutions après relecture ; les points sensibles (signe de $\overline{F_2A} = f_2'/\gamma_{\text{ob}}$, facteur 2 de l'aller-retour dans l'autocollimation, saut de phase $\lambda/2$ sur la réflexion vers le milieu plus dense, signe de $d\delta/d\alpha$) sont explicités et signalés en `[!PIEGE]`/indications dans le guidé.

## Questions non traitées / non vérifiables

Aucune question non traitée. Non vérifiables sur la seule source texte : le contenu graphique des figures 1–10 et des documents réponse A1–F (décrits, non lus) ; les valeurs mesurables sur les figures E et F (II.16.e, II.17.b : relations fournies, mesures non inventées) ; la relation imprimée en II.16.d (reconstruite par le calcul, voir ci-dessus) ; la géométrie exacte de la figure 4 (interprétation argumentée en hypothèse 5).

## Bilan de la revue

- Erreurs majeures : 0. Erreurs mineures corrigées : artefacts d'encodage (caractères CJK) dans la première version du brut. Questions non traitées : 0.
- Hypothèses documentées : ln approchés de l'énoncé ; formule (3) et relation II.16.d restituées par le calcul ; géométrie de la figure 4 déduite de I.7.c/I.8.a ; figures E/F non chiffrées.
