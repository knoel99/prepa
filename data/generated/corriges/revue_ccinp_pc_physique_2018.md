# Revue du corrigé — CCINP PC, Physique, 2018

- **Source et couverture.** La source est l'extraction textuelle `data/sources/annales/ccinp_pc_physique_2018/sujet.txt` (698 lignes, 42 339 octets), lue en entier : extraction propre et lisible (en-tête PCPH003, mercredi 2 mai 8 h – 12 h, problème « Procédés physiques de transmission d'un signal », parties I et II, sous-parties I.1, I.2, II.1 à II.5, questions Q1–Q50, pied de page de l'Imprimerie nationale 18 1059). Les **50 questions** sont traitées dans le brut et dans le guidé, dans la numérotation exacte du sujet, chacune avec sa section `### Q<n>` puis `#### Solution`. La question non numérotée « Quelle impédance mettre en bout de câble… » (page 4, après Q7) est traitée en conclusion de la solution de Q7. Aucune copie de candidat, aucun corrigé officiel ni rapport de jury n'a été fourni : aucun bloc `[!JURY]` n'est rédigé et aucune citation n'est attribuée au jury.
- **Figures illisibles.** Les figures 1 à 14 sont des images sans texte dans l'extraction. Aucune question n'est bloquée : les géométries utiles sont décrites dans le texte de l'énoncé (tronçon de ligne figures 1–3, demi-cylindre figure 4, fibre à saut d'indice figure 5, impulsion figure 6, fibre à gradient d'indice figures 7–8, WDM figure 9, impuretés figure 10, courbe d'atténuation figure 11, oscillateur HO⁻ figure 12, dioptre figure 13, courbure figure 14) et les schémas demandés (Q16, Q21, Q24, Q31, Q33, Q45, Q48, Q49) sont décrits en texte ou en blocs ` ```text `. Points signalés comme limites : **figure 11** (graduations de l'axe des longueurs d'onde non lisibles → Q37 retient le minimum usuel de la courbe de la silice, ≈ 1,55 µm, proche infrarouge, hors pic des ions HO⁻ ; la méthode — minimum hors pics d'absorption — est déductible du texte, la valeur exacte du minimum est une lecture de figure) ; **figure 14** (Q48 : géométrie retenue explicitée — rayon de courbure $r$ de la face externe de la gaine, rayon incident perpendiculaire à la section au bord inférieur du cœur, côté intérieur de la courbure — donnant $\sin i=(r-r_g-r_c)/(r-r_g+r_c)$ ; le résultat $r_{min}\approx10$ cm est robuste à cette lecture, cohérent avec les données $r_g+r_c=1{,}0$ mm, $r_c-r_g\approx0$) ; **figures 6 et 8** (allures décrites qualitativement, sans échelle). Aucune valeur non déductible n'a été inventée.

## Lectures qui ne pouvaient pas être achevées

- Les graduations des axes des figures 11 (atténuation en fonction de la longueur d'onde) : seule la légende (courbe expérimentale, limite théorique, pic dû aux ions HO⁻) est lisible. La réponse de Q37 donne la valeur usuelle associée (≈ 1,55 µm) en la signalant comme telle.
- Le détail des tracés des figures 6, 8, 14 : les questions correspondantes (Q21, Q26, Q48) donnent la méthode et la réponse déductible du texte.

## Vérifications numériques et de cohérence

- **Q17** : $\sin\theta_L=\sqrt{1{,}500^2-1{,}485^2}=\sqrt{0{,}044775}\approx0{,}2116$, $\theta_L\approx12{,}2°$ — OK.
- **Q18–Q20** ($L=10$ km) : $T_1=Ln_c/c=50\ \mu$s ; $T_2=Ln_c^2/(cn_g)\approx50{,}5\ \mu$s ; $\Delta=0{,}044775/4{,}5\approx9{,}95\times10^{-3}$ ; $\delta T\approx Ln_c\Delta/c\approx5{,}0\times10^{-7}$ s ≈ 0,50 µs — cohérent avec $T_2-T_1$ exact ($5{,}05\times10^{-7}$ s).
- **Q22–Q23** : $f_{max}=1/\delta T\approx2$ MHz ; $B=c/(n_c\Delta)\approx2{,}0\times10^{10}$ m·bit/s ; $L_{max}(100\ \mathrm{Mbit/s})=B/f\approx200$ m — OK.
- **Q28** : $\cos\theta_{0,max}=n_g/n_c=0{,}990$ ; parenthèse $\approx5{,}0\times10^{-5}$ ; $\delta T'=(n_cL/c)\times5{,}0\times10^{-5}\approx2{,}5$ ns, soit ≈ 200 fois moins que $\delta T$ — OK.
- **Q12–Q13** : $A=20\beta/\ln10$ ; pour $r\ll\Lambda\omega$, $\beta=(r/2)\sqrt{\Gamma/\Lambda}$ et $A=(10/\ln10)r\sqrt{\Gamma/\Lambda}$, conforme à l'énoncé ; limite $r\to0$ redonne $k=\omega\sqrt{\Lambda\Gamma}$ (Q4) — OK. Régime HF redonné en complément : $A=(10/\ln10)\sqrt{2r\Gamma\omega}$ (la racine, perdue dans l'extraction, est rétablie par le calcul $k\approx(1-j)\sqrt{r\Gamma\omega/2}$).
- **Q6–Q7** : $i_1=i_0e^{-2jkd}(Z_c-Z)/(Z_c+Z)$ ; $Z_l(x)=Z_c\frac{Z+jZ_c\tan k(d-x)}{Z_c+jZ\tan k(d-x)}$ vérifiée en $x=d$ ($Z_l=Z$) et pour $Z=Z_c$ ($Z_l=Z_c$, $i_1=0$) — OK.
- **Q34–Q36** : $P=P_0e^{-n_v\sigma x}$, $A=(10/\ln10)n_v\sigma$ ; seuil 1 % = 20 dB → 100 km (fibre, 0,2 dB/km) contre 2 km (coaxial, 10 dB/km) — OK.
- **Q42** : $\omega_0=\sqrt{770/1{,}7\times10^{-27}}\approx6{,}73\times10^{14}$ rad/s, $f_0\approx1{,}07\times10^{14}$ Hz, $\lambda_{OH}=c/f_0\approx2{,}8\ \mu$m — OK.
- **Q45–Q47** : $\tau=2n_1/(n_1+n_2)$ (réel positif, pas de déphasage), $r=(n_1-n_2)/(n_1+n_2)$, $T=4n_1n_2/(n_1+n_2)^2$ avec $T+R=1$ ; $T_{air\to cœur}=4\times1\times1{,}5/(2{,}5)^2=0{,}960$, perte totale $20\log_{10}(0{,}960)\approx-0{,}35$ dB — OK.
- **Q48** : $(n_c+n_g)/(n_c-n_g)=2{,}985/0{,}015=199$ ; $r_{min}=0{,}5\ \mathrm{mm}+0{,}5\ \mathrm{mm}\times199=100\ \mathrm{mm}$ — OK.
- **Q50** : $(50/62{,}5)^2=0{,}64$, perte $10\log_{10}0{,}64\approx-1{,}9$ dB dans le sens OM1→OM2, aucune dans l'autre — OK.
- **Signes et conventions** : $k=\alpha-j\beta$ avec $\beta>0$ pour $\alpha>0$ (onde $e^{j(\omega t-kx)}=e^{j(\omega t-\alpha x)}e^{-\beta x}$) ; $\vec{k_r}=-k_1\vec{e_x}$ et $\vec{B_r}$ avec le signe $-$ ; chaînes d'égalités des Q25–Q26 vérifiées en dérivant $(dy/dx)^2$.

## Conventions et contrôles

- **Mise en forme contrôlée** : en-têtes conformes (`# CCINP PC — Physique 2018 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`), sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé, titres de parties `## Partie I — Le câble coaxial` / `## Partie II — La fibre optique`, sous-parties en lignes grasses (`**I.1 — …**` etc.), `### Q<n>` puis `#### Solution` pour chacune des 50 questions dans les deux fichiers, `> [!INDICATION]` avant chaque solution du guidé (1 à 3 indications graduées par question, aucune ne donne le résultat), blocs `> [!METHODE]` / `> [!PIEGE]` ponctuels, rappels de cours par sous-partie et blocs « Compléments de cours » (I.1, I.2, II.1, II.2, II.3, II.4, II.5). Zéro bloc d'encadré pédagogique dans le brut.
- **LaTeX** : une seule relation par ligne de bloc `$$…$$` (les enchaînements d'égalités sur une même ligne ont été coupés), pas de `\begin{align}`, de `\newcommand`, de TikZ ; pas de matrice (aucune `pmatrix` nécessaire) ; résultats finaux en `$$\boxed{…}$$` ; `$$` par paires ; aucun caractère de contrôle ; encodage UTF-8, français soigné, sans emoji. Pas de `meta.json` (hors périmètre demandé) ; exactement trois fichiers écrits dans `_lot/ccinp_pc_physique_2018/`.
- **Tailles** : brut 37 778 octets (458 lignes), guidé 47 111 octets (693 lignes), soit ≈ 1,25 fois la taille du brut (≥ 1,2 requis).
- Pas d'erreur majeure ou mineure identifiée dans les résultats déductibles.

erreurs_majeures : 0  
erreurs_mineures : 0  
questions_non_traitees_source : 0
