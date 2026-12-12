# Revue — mines-ponts_psi_maths-2_2018

Relecture des deux corrigés (`corrige-brut_…`, `corrige-guide_…`) rédigés à partir de
`data/sources/annales/mines-ponts_psi_maths-2_2018/sujet.txt` (extraction texte de l'énoncé).

## Portée et méthode de relecture

- Les **21 questions** (Q1–Q21) sont traitées, dans l'ordre et la numérotation du sujet, dans le brut et dans le guidé ; aucune question sautée.
- Toutes les formules du corrigé ont été **redérivées indépendamment** pendant la relecture (Taylor Q1, croissance comparée Q2, substitution Q3, bornes Q4–Q5, DCT Q6, changement de variables Q7, borne de dérivée Q8, taux d'accroissement Q9, inégalité Q10, dérivation en $t$ Q11, IPP Q12, prolongement Q13, moments Q14, indépendance Q15–Q16, identité Q17, double Taylor Q18, borne Q19, régularisation Q20, Fubini + intégration en $t$ Q21). Aucune erreur mathématique trouvée ; les constantes ont été vérifiées (notamment $\int_{\mathbb R}|y|e^{-y^2/2}\frac{dy}{\sqrt{2\pi}}=\sqrt{2/\pi}$, $\int_0^{\pi/2}\sin^2=\pi/4$, et la constante finale $\frac{2}{\sqrt\pi}\cdot\frac{\pi}{4}=\frac{\sqrt\pi}{2}$ de Q21).
- Cohérence croisée vérifiée : la valeur de Q3 ($\pi/4$) est exactement celle qui est réutilisée en Q21 via $\int_0^{+\infty} e^{-3t}/\sigma_t\,dt$ ; la borne de Q19 ($\mathbb E|X_1|+|X_1|^3$) est exactement celle que produit la forme de Q18 retenue (puissances $X_i$ puis $X_i^3$) ; la formule de Q20 redonne bien, via Q12, la formule (1) admise avec $k=3$ lorsque $f\in C_b^3$.
- Forme : en-têtes conformes, sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers, `### Q<n>` + `#### Solution` systématiques, `> [!INDICATION]` avant chaque solution du guidé, rappels de cours par partie, guidé ≈ 1,49 × le brut (35,8 Ko / 24,0 Ko, contrainte ≥ 1,2 respectée). LaTeX limité à `$…$` / `$$…$$` (par paires), une relation par bloc, pas de `\begin{align}`, `\newcommand`, TikZ, ni matrice (pmatrix non nécessaire ici) ; aucun caractère de contrôle ; aucun emoji.

## Limites de la source et lectures retenues

L'extraction texte de l'énoncé a perdu tous les radicaux et certains exposants/indices ; il n'y a **pas de figure** dans ce sujet. Les points suivants ont été résolus par cohérence mathématique (aucune valeur inventée) :

1. **Q3** : l'intégrande se lit littéralement $\frac{e^{-3t}}{1-e^{-2t}}$, qui **divge** en $t=0$ (équivalent à $\frac{1}{2t}$) ; la lecture retenue est $\frac{e^{-3t}}{\sqrt{1-e^{-2t}}}$ (radical perdu à l'extraction), seule compatible avec la substitution indiquée $\theta=\arcsin(e^{-t})$ et avec une valeur finie. Cette lecture est **confirmée par l'usage** : Q21 exige précisément $\int_0^{+\infty}\frac{e^{-3t}}{\sqrt{1-e^{-2t}}}dt$, calculée en Q3 ($=\pi/4$). Réponse retenue : $\boxed{\pi/4}$.
2. **$\sigma_t$** : lu $\sigma_t=\sqrt{1-e^{-2t}}$ (la racine est perdue dans « $\sigma_t=1-e^{-2t}$ ») ; nécessaire pour que $P_t$ soit un noyau gaussien de variance totale 1 et pour que $\sigma_t' = e^{-2t}/\sigma_t$ ait un sens en Q11.
3. **$S_n$ et $S^{(i)}$** : lus $S=\frac{1}{\sqrt n}\sum_{i=1}^n X_i$ et $S^{(i)}=\frac{1}{\sqrt n}\sum_{i\ne j}X_i$ (racine perdue) ; cohérent avec les facteurs $n^{3/2}$ de Q18–Q19.
4. **Identité (3) de Q17** : la disposition du membre de droite est illisible dans la source. La forme retenue,
$$\mathbb E[g''(S)-Sg'(S)]=\frac1n\sum_{i=1}^n\mathbb E[g''(S)-g''(S^{(i)})]-\frac{1}{\sqrt n}\sum_{i=1}^n\mathbb E\Bigl[X_i\bigl(g'(S)-g'(S^{(i)})\bigr)-\frac{X_i^2}{\sqrt n}g''(S^{(i)})\Bigr],$$
est la seule déduite de (2) seule qui, par les deux Taylor de Q18, produise exactement la formule de Q18 avec les puissances $X_i$ et $X_i^3$ attendues par la borne de Q19 ($\mathbb E|X_1|+|X_1|^3$). Elle a été vérifiée par dérivation complète et sur des cas tests ($n=1$, polynômes $g$).
5. **Q11** : la prime du premier terme se lit $(P_{t_0}f')(x)$ (et non $(P_{t_0}f)'(x)$) ; c'est la seule lecture cohérente avec la dérivation directe sous l'intégrale (le premier terme vaut $-e^{-t_0}x\int f'(\ldots)\varphi = -e^{-t_0}x(P_{t_0}f')(x)$).
6. **Q20** : la constante exacte est $\int_{\mathbb R}|y|\varphi(y)dy=\sqrt{2/\pi}$ ; la borne retenue $\frac{2e^{-3t}}{\sqrt\pi\,\sigma_t}\|f\|_{2,\infty}$ majore cette constante (lecture conforme à la source) et ne change que la constante finale de Q21 ($\frac{\sqrt\pi}{2}$).

## Points de vigilance laissés au lecteur

- En Q21, l'échange espérance/intégrale en $t$ (Fubini) repose sur l'intégrabilité de $\frac{e^{-3t}}{\sigma_t}$ en $0$ ($\sim\frac{1}{\sqrt{2t}}$) et sur Q3 ; il est justifié dans le corrigé.
- Aucune donnée numérique externe au sujet n'a été introduite ; les seules valeurs numériques produites sont $\pi/4$ (Q3), 4 (Q4), $\sqrt{2/\pi}$ et $\sqrt\pi/2$ (Q20–Q21), toutes calculées.

## Bilan de la revue

- Erreurs mathématiques trouvées et corrigées : aucune après re-dérivation complète.
- Questions non traitées : 0 (21/21 dans le brut et le guidé).
- Incertitudes de source signalées : 6 (liste ci-dessus), toutes résolues par cohérence interne du sujet ; aucune invention.
