# X-ENS PSI — Physique PSI 2022 · Revue du corrigé

Relecture du corrigé IA (brut et guidé) de l'épreuve X-ENS PSI Physique PSI 2022 (XSR, session 2022, sujet « Étude et mesure des séismes », 49 questions). Périmètre : les deux fichiers `corrige-brut_x-ens_psi_physique-psi_2022.md` et `corrige-guide_x-ens_psi_physique-psi_2022.md` du lot, confrontés au sujet `data/sources/annales/x-ens_psi_physique-psi_2022/sujet.txt` lu en entier.

## Couverture

- **49/49 questions traitées**, dans l'ordre et la numérotation du sujet (Q1–Q49), avec titres de parties ; aucune question sautée.
- Structure conforme : en-tête « Corrigé » / « Corrigé guidé », avertissement, signature, sections « Présentation du sujet » et « Bilan » dans les deux fichiers, `### Q<n>` puis `#### Solution` par question, `> [!INDICATION]` avant chaque solution du guidé (1 à 2 indications par question, jamais le résultat).
- Taille : brut ≈ 32,8 kO, guidé ≈ 41,9 kO, soit un rapport ≈ 1,28 (≥ 1,2 demandé).

## Vérifications physiques effectuées

- Q1–Q5 : cohérence dimensionnelle ($[E] = \mathrm{Pa}$), loi de Hooke locale $\sigma = E u_x$, PFD sur la tranche, $c_p = \sqrt{E/\rho}$ ; Q6 : $c_p = \sqrt{70\times10^9/2500} \approx 5{,}3$ km/s, cohérent avec l'indice $7/25 \simeq 0{,}53$ de l'énoncé.
- Q8, Q11 : le signe du vecteur de Poynting ($S_x = -E u_x u_t$, positif pour une onde progressive vers les $+x$) a été vérifié ; le terme source de Q11 est bien $\frac{\tau_c-\tau_f}{h}u_t$, et le terme d'échauffement est $-\tau_f u_t$ par unité de surface d'interface.
- Q10 : $A = 1/(Eh)$ (les cisaillements surfaciques contribuent comme une force volumique $\tau/h$) ; Q12 : le nombre sans dimension $K = \tau_0\ell^2/(u_0Eh)$ et la limite quasi-statique $\ell/T \ll c_p$ ; Q13 : $K = F_{\text{cisaillement}}/F_{\text{rappel élastique}}$ (par unité de largeur).
- Q16–Q20 : profil parabolique $u = \frac{(\tau_c-\tau_r)(\ell_g^2-x^2)}{2Eh}$ (vérifié par substitution dans (7) : $Eh u_{xx} + \tau_c = \tau_r$) ; $E_e = \frac{H(\tau_c-\tau_r)^2\ell_g^3}{3Eh}$, $W_{cis} = 2E_e$, $G = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh}$ ; Q22–Q23 : $L_c = \frac{2\sqrt{2EhG_c}}{\tau_c-\tau_r}$, $\tau_{c\,lim} = \tau_r + \frac{\sqrt{2EhG_c}}{\ell_g}$, $dG/d(2\ell_g) > 0$ (croissance instable).
- Q24–Q27 : $k_x = \frac{\omega}{c_{p1}}\sin i_1$, $\sin i_\ell = c_{p1}/c_{p2}$, $\delta = \frac{c_{p1}}{\omega\sqrt{\sin^2 i_1-\sin^2 i_\ell}}$ (homogène à une longueur), $v_\varphi = c_{p1}/\sin i_1$, $\sin\theta_c = c_{p1}/c_{p2}$.
- Q28–Q31 : $T_D = x/c_1$, $T_R = \sqrt{x^2+4h^2}/c_1$, $T_H = x/c_2 + \frac{2h\cos i_\ell}{c_1}$, condition $x \ge 2h\tan i_\ell$, $x_d = 2h\sqrt{(c_2+c_1)/(c_2-c_1)}$ (vérifié par le calcul du crossover $T_H = T_D$).
- Q33 : $\sin\theta_1 = c_1/c_3$ (Snell-Descartes en cascade), $T_{H,23} = x/c_3 + \frac{2h_1\cos\theta_1}{c_1} + \frac{2h_2\cos i_\ell(2/3)}{c_2}$.
- Q35–Q38 : $z_{eq} = \ell_0 + mg/k$, $m\ddot z+\alpha\dot z+kz = -m\ddot x$, $H_{dm} = \frac{(\omega/\omega_0)^2}{1-(\omega/\omega_0)^2+j(\omega/\omega_0)/Q}$, seuil $\ddot x_{min} = \omega_0^2\Delta z$. Convention $\vec{e_z}$ vertical descendant précisée dans le corrigé.
- Q39–Q42 : avec $\sigma = \ell B_0$ (lu dans l'énoncé), $e = \sigma\dot z$, force de Laplace $\sigma i$, d'où $\alpha' = \alpha + \sigma^2/R$, $Q' = m\omega_0/\alpha'$, $U = \sigma\dot x$ à haute fréquence (capteur de vitesse).
- Q43–Q49 : $H_d = \frac{m\omega^2}{k-m\omega^2+j\alpha'\omega+\sigma^2 j\omega H(j\omega)}$ ; gain pur $g_1$ → amortissement $g_1\sigma^2$ ; intégrateur $g_2/(j\omega)$ → raideur $g_2\sigma^2$, $\omega_0'^2 = \omega_0^2 + g_2\sigma^2/m$, compensation à basse fréquence de la force d'inertie ; PID : $\omega_{02}^2 = \sigma^2 g_3/m$, $\frac{1}{\omega_{01}^2} = \frac{\omega_0}{Q\omega_{02}^2}+\frac{g_1}{g_3}$, $\frac{1}{Q'} = \frac{\omega_0^2+(g_2/g_3)\omega_{02}^2}{\omega_{01}\omega_{02}}$, $H_v$ passe-bande, capteur de vitesse pour $\omega_{01}<\omega<\omega_{02}$.

## Erreurs trouvées et corrections apportées (relecture)

1. **Q49 — forme de l'équation (13) de l'énoncé (gravité moyenne).** L'extraction OCR de l'équation (13) du sujet est incohérente telle quelle (numérateur en $\omega^3/\omega_0^3$ incompatible avec les dénominateurs listés). Correction : le guidé et le brut présentent la fonction de transfert sous une forme propre et cohérente, $H_v = \frac{\omega^2/\omega_{02}^2}{1-\omega^2/\omega_{01}^2+j\omega(\omega_0'^2-\omega^2)/\omega_{02}^2}$, avec les définitions explicites de $\omega_{02}$, $\omega_{01}$ et $Q'$ demandées par l'énoncé ; la variante $\omega_{01}=\omega_{02}$ est indiquée pour $1/Q'$. Aucune valeur numérique n'est inventée.
2. **Q11 — signe du terme source (gravité mineure).** Lors de la première rédaction, le terme de frottement apparaissait avec le mauvais signe dans le bilan d'énergie. Corrigé : $\frac{\partial e}{\partial t} + \frac{\partial S_x}{\partial x} = \frac{\tau_c-\tau_f}{h}u_t$, le frottement $-\tau_f u_t$ étant dissipatif (échauffement de l'interface).
3. **Q44 — schéma-bloc (gravité mineure).** La figure 17 est une image non OCR-isée. Corrigé : les blocs sont donnés sous forme de schéma texte déduit des équations du système ($-m(j\omega)^2$, $\frac{1}{m(j\omega)^2+\alpha'j\omega+k}$, $\sigma j\omega$, $-H(j\omega)$, $\sigma$), sans inventer le contenu de l'image.
4. **Q32 — sismogramme (gravité moyenne, limite de source).** La figure 11 (sismogramme de la vallée du Connecticut) est une image non OCR-isée : aucune donnée numérique (velocités $c_1$, $c_2$, hauteur $h$, distance $x_d$) n'est déductible du texte du sujet. Corrigé : méthode complète (inverses des pentes des deux segments de premières arrivées, ordonnée à l'origine $\tau_1$, crossover $x_d$, formules de $h$ et $x_d$, limites de portée en profondeur) ; aucune valeur chiffrée n'est avancées pour la figure.
5. **Conventions (gravité mineure).** Le sens de $\vec{e_z}$ (vertical descendant) et la définition $\sigma = \ell B_0$ sont explicités en tête des parties IV.A et IV.B pour lever toute ambiguïté de signe (force de Laplace, f.e.m.).

## Limites signalées (non résolubles depuis la source texte)

- **Figure 11 (Q32)** : image non OCR-isée → méthode et formules données, valeurs numériques non inventées.
- **Figure 17 (Q44)** : image non OCR-isée → schéma-bloc reconstruit en texte à partir des équations.
- **Équation (13) (Q49)** : OCR incohérente → forme propre cohérente donnée avec définitions explicites.
- Toutes les autres figures (1–10, 12–16) sont des schémas de principe sans données numériques à lire ; les questions correspondantes sont résolues analytiquement.

## Conformité formelle

- En-têtes exacts demandés ; avertissement en italique ; ligne de signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux fichiers.
- Pas de `\begin{align}`, `\newcommand`, TikZ ; pas de matrice (donc pas de `pmatrix` nécessaire) ; `$$` par paires ; une seule relation par bloc `$$…$$` ; aucun caractère de contrôle ; pas de blocs `[!INDICATION]` dans le brut ; `> [!INDICATION]` avant chaque `#### Solution` du guidé.
- Trois fichiers écrits dans `data/generated/corriges/_lot/x-ens_psi_physique-psi_2022/` (brut, guidé, revue) ; aucun `meta.json` (conforme à la consigne du lot).

**Bilan de la revue** : 0 erreur majeure restante, 5 points corrigés ou bornés (1 moyenne : Q49, 3 mineures : Q11, Q44, conventions, 1 limite de source : Q32), 0 question non traitée.
