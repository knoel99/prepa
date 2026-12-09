# CCINP PC — Modélisation de systèmes physiques ou chimiques 2019 · Revue du corrigé

*Relecture du corrigé rédigé par IA (brut et guidé), non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

Relecture des fichiers `corrige-brut_ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2019.md` et `corrige-guide_ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2019.md`, par rapport au sujet `data/sources/annales/ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2019/sujet.txt` lu en entier (43 questions, 3 parties) et à la doctrine `docs/CORRIGES.md`.

## Contrôles effectués

- **Numérotation** : les 43 questions du sujet (Q1–Q43) sont traitées, dans l'ordre, en `### Q<n>` + `#### Solution` dans le brut et le guidé ; titres des trois parties repris ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers.
- **Forme** : en-têtes conformes (titre, avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; `> [!INDICATION]` avant chaque solution du guidé (1 à 2 par question, sans le résultat) ; aucun bloc `[!INDICATION]` dans le brut ; pas de `\begin{align}`, `\newcommand` ni TikZ ; pas de matrice (pas de `pmatrix` nécessaire) ; blocs `$$…$$` appariés, une seule relation par bloc (les couples de relations, ex. Q3, Q9, Q17, sont en blocs séparés) ; aucun caractère de contrôle (le caractère \x1f présent dans l'extraction du sujet a été écarté) ; code Python en blocs ` ```python `.
- **Taille** : brut 25 206 octets, guidé 34 716 octets, soit un rapport de 1,38 (≥ 1,2 requis).
- **Recalculs numériques** :
  - Q15 : $\tau_d = 8{,}008008 - 4{,}004004 = 4{,}004004$ s ; $\ln(0{,}014602/0{,}010661) = 0{,}3146$ ; résolution de $2\pi\zeta/\sqrt{1-\zeta^2} = 0{,}3146$ → $\zeta = 0{,}0500$ ; $\omega_d = 2\pi/\tau_d = 1{,}569$ rad/s ; $\omega_0 = \omega_d/\sqrt{1-\zeta^2} = 1{,}571$ rad/s ; $k = m\omega_0^2 = 2{,}72\times10^5$ N/m ; $\gamma = 2\zeta m\omega_0 = 1{,}73\times10^4$ N·s/m. Cohérent.
  - Q20 : $r = (2\pi/8)/1{,}571 = 0{,}50$ ; $M = 1/\sqrt{0{,}5625+0{,}0025} = 1{,}33$. Cohérent.
  - Q37 : rapports du tableau 2 — Euler 2,1 et 5,2 pour des rapports de $\Delta t$ de 2 et 5 (ordre 1) ; Leapfrog 25 et 4 (carrés des rapports 5 et 2 → ordre 2). Cohérent.
  - Q38 : $\Delta E = \frac{1}{2}(ma_n^2 + kv_n^2)\Delta t^2$ revérifié par le calcul direct (termes croisés nuls car $ma_n = -kx_n$) ; signe positif, cohérent avec Q37 et Q42.
  - Q19 : $r_{res} = \sqrt{1-2\zeta^2}$ pour $\zeta < 1/\sqrt{2}$, $M_{max} = 1/(2\zeta\sqrt{1-\zeta^2})$. Cohérent.
- **Cohérence interne brut/guidé** : mêmes résultats numériques et mêmes expressions littérales dans les deux fichiers ; le guidé ajoute indications, rappels de cours et commentaires méthodologiques sans changer les réponses.

## Choix interprétatifs retenus (à valider)

| Question | Choix | Nature | Gravité |
|---|---|---|---|
| Q15 | Les deux points de la figure 2 sont lus comme deux maxima successifs, donc $t_2-t_1 = \tau_d$ | Interprétation (fondée : points positifs alignés sur la courbe, écart d'une pseudo-période) | faible |
| Q14 | $\ln(x_1/x_2) = 2\pi\zeta/\sqrt{1-\zeta^2} \approx 2\pi\zeta$ (l'énoncé demande l'approximation $\zeta \ll 1$) | Calcul exact puis approché | faible |
| Q26/Q35 | Pour Leapfrog, $E[i]$ n'est évalué que pour $i = 0…N-2$ dans la boucle → indice maximal $N-2$, et `ema` réécrite avec `n = min(len(d), len(dref))` | Interprétation du codage (cohérente avec « on évaluera E[i] ») | faible |
| Q30 | Utilisation de $\gamma = 2\zeta m\omega_0$ dans la boucle d'Euler pour éviter une variable `gamma` | Choix de codage équivalent | nulle |
| Q40–Q41 | Réversibilité de Leapfrog établie sur le couple décalé $(x_n, v_{n+1/2})$ : $\bar{x}_n = x_n$ et $\bar{v}_{n-1/2} = v_{n-1/2}$ exactement ; Euler : $\bar{x}_n = x_n(1+\omega_0^2\Delta t^2)$, $\bar{v}_n = v_n(1+\omega_0^2\Delta t^2)$ | Calcul (le facteur $>1$ d'Euler rend compte de la dérive d'énergie de Q38) | faible |
| Q42 | Figure 5 image non OCRisée : réponse qualitative (croissance séculaire d'Euler, erreur bornée de Leapfrog), aucune valeur chiffrée inventée | Limite de la source, signalée dans les deux corrigés | — |

## Erreurs trouvées et corrigées pendant la relecture

- Aucune erreur majeure de calcul ou de numérotation résiduelle. Corrections mineures apportées à la rédaction : séparation des blocs `$$…$$` contenant deux relations (Q3, Q9, Q17, Q18) pour respecter la règle « une relation par ligne de bloc » ; éclatement des expressions « … , … » en blocs séparés (Q15) ; suppression de tout caractère de contrôle issu de l'extraction du sujet.

## Limites de la source (signalées dans le brut et le guidé)

- **Figure 5 (Q42)** : image sans texte OCRisé → lecture qualitative uniquement (forme des courbes : dérive séculaire d'Euler vs erreur bornée de Leapfrog) ; aucune valeur numérique inventée.
- **Figures 1, 3, 4** : schémas décrits textuellement dans l'énoncé (masse-ressort-amortisseur, discrétisations Euler et Leapfrog) → aucune information manquante pour les réponses.
- **Figure 2 (Q15)** : les deux points de mesure sont donnés en clair dans le texte de la figure → détermination numérique complète de $k$, $\zeta$, $\gamma$.

## Conclusion

Les 43 questions sont traitées dans les deux corrigés, avec des résultats recalculés et cohérents entre brut et guidé ; les seules zones d'interprétation (Q15, Q35, Q40–Q41) sont documentées ci-dessus, et la seule limite de source non levée (figure 5, Q42) est traitée qualitativement et signalée.
