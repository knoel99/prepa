# Revue — Mines-Ponts PC — Physique 1 2015

Rédaction originale d'après le texte extrait de `data/sources/annales/mines-ponts_pc_physique-1_2015/sujet.txt` fourni. Les **30 questions** sont traitées, dans l'ordre du sujet, dans les deux versions (brut et guidé). Aucun rapport de jury ni aucune copie antérieure n'a été fourni ; aucune appréciation n'est attribuée à un jury.

## Limites de lecture

- **Figures 1 et 2** : la figure 1 (fusée avec vitesses $\vec{u}$, $\vec{v}$) et la figure 2 (schéma du moteur ionique : grilles, aimants, canons à électrons, voies a/b/c) sont des schémas de principe dont le contenu graphique n'est pas exploitable à l'extraction. Aucune question n'en dépend : les notations vectorielles de la figure 1 sont reprises dans le texte ($\vec{u} = -u\vec{u}_z$, $\vec{v} = v\vec{u}_z$) et la figure 2 n'illustre que les trois voies d'ionisation décrites en texte. Aucune réponse n'a été inventée à partir de ces figures.
- **Q14** : la masse molaire des gaz de combustion n'est pas redonnée dans les données ; on prend celle de l'eau $M = 18\times10^{-3}$ kg/mol, justifiée par la réaction stœchiométrique $2\mathrm{H_2}+\mathrm{O_2}\to 2\mathrm{H_2O}$ (comprise dans l'énoncé). Hypothèse signalée dans les deux corrigés.
- **Q7** : on admet le largage de la structure du premier étage (10 t) entre les deux poussées, interprétation standard des fusées à étages ; sans largage, le second allumage se ferait de 34 t à 14 t, ce qui ne changerait pas la conclusion (étagement toujours supérieur au mono-étage).

## Conventions et points vérifiés

- **Q1–Q2** : le signe de $dm$ ($dm<0$) et la vitesse du gaz dans le référentiel terrestre ($v-u$) sont explicités ; le terme du second ordre $dm\,dv$ est écarté. L'équation (1) de l'énoncé est retrouvée exactement.
- **Q5–Q6** : cohérence vérifiée entre la solution avec pesanteur ($-gt$) et Tsiolkovski ($g=0$) ; Q8 inverse correctement Tsiolkovski ($m_0 = m_u e^{\Delta V/u}$).
- **Q9–Q11** : $\eta \le 1$ par AM-GM, maximum $\eta=1$ atteint pour $x=1$ ($v=u$) — cohérent avec $P_{\text{jet}} = \frac12 D_m(v-u)^2$ qui s'annule alors ; $\eta=0$ pour $v=0$. Le développement $(v-u)^2+2uv = u^2+v^2$ est exact.
- **Q12–Q13** : le travail des forces de pression $D_m dt(p_1/\rho_1 - p_2/\rho_2)$ est correctement séparé de $W'$ ; on aboutit bien à $\Delta(h+e_c+e_p)$ avec $h = e+p/\rho$. Q13 : $2\gamma/(\gamma-1) = 7$ pour $\gamma=1{,}4$.
- **Q16–Q18** : signe de la conductivité $\sigma = -ine^2/(m_e\omega)$ vérifié (charge $-e$ de l'électron, convention $e^{+i\omega t}$) ; $\underline{\rho}=0$ obtenu par conservation de la charge et $\operatorname{div}\vec{E}=0$ ; la relation de dispersion $k^2c^2 = \omega^2-\omega_p^2$ redonne bien $\omega^2 = \omega_p^2 + c^2k^2$. En notation réelle, $\partial\vec{j}/\partial t = (ne^2/m_e)\vec{E}$ (dérivée du sinus = cosinus) — cohérent avec $\sigma$.
- **Q19–Q22** : $\omega_c = eB_0/m_e = 3{,}51\times10^{10}$ rad/s (soit $f_c \approx 5{,}59$ GHz) ; $n_{\max} = \varepsilon_0 B_0^2/m_e = 3{,}89\times10^{17}$ m⁻³ (homogène à une densité, vérifié aux unités) ; énergie du photon $hf = 2{,}3\times10^{-5}$ eV ≪ 12,0 eV, conclusion « voie c négligeable » fondée.
- **Q23–Q26** : cohérence $F = D_m v = I\sqrt{2\mu V_a/e}$ ; le produit $\sqrt{2e/\mu}\cdot\sqrt{2\mu V_a/e} = 2\sqrt{V_a}$ dans Q25 est exact, d'où $F = \frac{2\pi\varepsilon_0}{9}ND^2V_a^2/d^2$. Q26 : $\mu = M/N_A = 2{,}18\times10^{-25}$ kg, $v = 3{,}21\times10^4$ m/s, $F = 4{,}26\times10^{-3}$ N, $D_m = F/v = 1{,}33\times10^{-7}$ kg/s, $m(90\ \text{j}) = 1{,}03$ kg, $P = \frac12 Fv = 68{,}4$ W — ordres de grandeur cohérents avec un moteur ionique réel.
- **Q28–Q30** : $E_c = -E_m$ exact en orbite circulaire ; $\Delta E_m = -2{,}24\times10^4$ J/tr (linéarisation en $\Delta h/r \sim 3\times10^{-6}$, valide) ; $T = 5{,}42\times10^3$ s (≈ 90 min, cohérent avec une orbite à 300 km), $P = 4{,}13$ W, $F_{\text{traînée}} = 0{,}534$ mN < 4,26 mN : conclusion « maintien possible » fondée.

## Forme

- En-têtes, avertissement et signature conformes au contrat ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; numérotation `### Q1`…`### Q30` avec `#### Solution` dans les deux versions.
- Guidé : au moins une `> [!INDICATION]` avant chaque solution, indications graduées sans jamais donner le résultat, blocs `> [!METHODE]` / `> [!PIEGE]` ponctuels, compléments de cours par partie ; taille 31,3 ko ≈ 1,7× le brut (18,2 ko), au-delà du minimum 1,2×.
- LaTeX : pas de `\begin{align}`, `\newcommand` ni TikZ ; une seule relation par bloc `$$…$$` ; délimiteurs `$$` par paires ; aucun caractère de contrôle.

erreurs_majeures: 0

erreurs_mineures: 0

questions_non_traitees_source: 0
