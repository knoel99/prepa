# CCINP TPC — Maths 2024 · Revue de relecture

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre

Relecture des deux corrigés produits pour `ccinp_tpc_maths_2024` (`corrige-brut_ccinp_tpc_maths_2024.md`, `corrige-guide_ccinp_tpc_maths_2024.md`), issus de `data/sources/annales/ccinp_tpc_maths_2024/sujet.txt`. Les 26 questions du sujet (Q1–Q26) sont traitées, dans l'ordre et la numérotation du sujet, dans le brut comme dans le guidé. Aucun `meta.json` n'a été produit, conformément à la consigne du lot. Tailles : brut ≈ 19,1 Ko, guidé ≈ 31,3 Ko (ratio ≈ 1,63, au-dessus du seuil de 1,2).

## Vérifications numériques et croisées effectuées

- **Exercice 1** : les colonnes de $A$ somment à 1 (matrice stochastique) ; $\operatorname{tr}(A) = \frac{3}{2} = 1 + \frac{1}{4} + \frac{1}{4}$ et $\det A = \frac{1}{16} = 1\cdot\frac{1}{4}\cdot\frac{1}{4}$, cohérents avec le spectre trouvé en Q2. $X_1 = A X_0 = (\frac{1}{2}, \frac{1}{4}, \frac{1}{4})^T$ et $X_2 = (\frac{7}{16}, \frac{1}{4}, \frac{5}{16})^T$, valeurs que redonnent les formules de Q4 pour $n=1$ et $n=2$. Somme $v_n+j_n+r_n = 1$ pour tout $n$, et $n=0$ redonne $(1,0,0)$. $QQ^{-1} = I_3$ vérifié ligne par colonne. $T^1$ redonne $T$. Limite $(\frac{4}{9}, \frac{2}{9}, \frac{1}{3})$ : c'est bien la distribution stationnaire ($\pi A = \pi$, somme 1).
- **Exercice 2** : $\int_0^\pi t^2(\pi-t)^2\,dt = \frac{\pi^5}{30}$ (Q6b) ; Q6c vérifiée par calcul direct en $n=1$ : $\int_0^\pi t(\pi-t)\sin t\,dt = 4 = \frac{2(1-(-1))}{1^3}$. Q9 : $\frac{\pi^2}{4} = \frac{8}{\pi}R$ donne $R = \frac{\pi^3}{32}$ (constante de Catalan, valeur connue). Q10 : Parseval donne $S = \frac{\pi^6}{960}$ puis $T = \frac{64}{63}S = \frac{\pi^6}{945} = \zeta(6)$, valeur connue ; cohérence interne entre Q6b, Q7 et Q10.
- **Problème** : $\langle X^2 \mid T_2\rangle = \langle X^2 \mid 2X^2-1\rangle = 2\cdot\frac{3\pi}{8} - \frac{\pi}{2} = \frac{\pi}{4} = \frac{\pi}{2^2}$, conforme à Q22. Q25–Q26 : $I = \|X^2-\frac{1}{2}\|^2$ recalculée deux façons ($\int_0^\pi \frac{\cos^2 2\theta}{4}d\theta = \frac{\pi}{8}$ et développement $\|X^2\|^2 - \langle X^2|1\rangle + \frac{\pi}{4} = \frac{3\pi}{8} - \frac{\pi}{2} + \frac{\pi}{4} = \frac{\pi}{8}$).

## Ambiguïtés de la source et interprétations retenues

- **Graphe de transition de l'exercice 1 (figure illisible)** : aucune information perdue, car l'énoncé textuel donne toutes les probabilités de transition (depuis V : $\frac{1}{2}, \frac{1}{4}$, reste ; depuis J : $\frac{1}{4}, \frac{1}{2}$, reste ; depuis R : $\frac{1}{2}$ vers V, reste vers R, 0 vers J). La matrice $A$ est donc entièrement déductible du texte ; rien n'a été inventé.
- **Q3 (matrice $T$ et vecteur $e_3'$)** : l'extraction comporte un caractère parasite (« 3 ») dans la zone de la matrice $T$. La matrice retenue est $T = \begin{pmatrix}1&0&0\\0&\frac{1}{4}&4\\0&0&\frac{1}{4}\end{pmatrix}$, seule lecture cohérente avec $e_1'=(4,2,3)$ et $e_2'=(1,-1,0)$ annoncés vecteurs propres (Q2) : les deux premières colonnes de $T$ sont alors $(1,0,0)^T$ et $(0,\frac{1}{4},0)^T$. Le vecteur $e_3'$ est lu $(a, 0, b)$ ; sous cette forme, la condition $(A-\frac{1}{4}I)e_3' = 4e_2'$ donne une solution unique $a=-16$, $b=16$, et $\det(e_1',e_2',e_3') = -144 \neq 0$ (base). Si la lecture de $T$ était autre, Q3a n'aurait pas de solution ; la cohérence avec Q2 confirme l'interprétation.
- **Q6c (coefficient « 2 » en marge de la fraction)** : lu comme numérateur, i.e. $\int_0^\pi t(\pi-t)\sin(nt)\,dt = \frac{2(1-(-1)^n)}{n^3}$. Confirmé par calcul direct en $n=1$ (valeur 4). La formule avec un 4 au numérateur serait fausse (elle donnerait 8 en $n=1$).

## Figures

- Q6a et Q11a demandent un tracé : la courbe de $f$ et les graphes de $\cos$/$\arccos$ sont décrits en texte précis (zéros, sommets, tangentes horizontales/verticales, symétrie $y=x$), accompagnés d'un schéma indicatif en bloc `text` pour Q6a. Aucun schéma n'a été inventé au-delà de ce que le texte permet.

## Erreurs trouvées et corrections apportées

- **0 erreur majeure** dans les mathématiques (toutes les réponses finales sont vérifiées par au moins deux voies, voir ci-dessus).
- **1 erreur mineure de forme corrigée en relecture** : dans le guidé (Q10b), la somme $\sum_{n=0}^{+\infty}\frac{1}{(2n+1)^6}$ avait été écrite avec un indice mal formé (`0^{+\infty}{\infty}`) ; corrigé en `\sum_{n=0}^{+\infty}`.
- **Conformité de forme vérifiée** : en-têtes conformes, mentions non officielle et signature présentes, sections `## Présentation du sujet` et `## Bilan` dans les deux fichiers, numérotation `### Q<n>` + `#### Solution` pour les 26 questions, `> [!INDICATION]` avant chaque solution du guidé, pas de `\begin{align}`, `\newcommand` ou TikZ, matrices en `pmatrix`, blocs `$$` appairés avec une seule relation par ligne, aucun caractère de contrôle.

## Bilan

- 26/26 questions traitées dans le brut et dans le guidé ; aucune question sautée.
- Limites signalées : graphe de transition illisible (inutile, texte suffisant) ; artefacts de mise en page en Q3 et Q6c résolus par cohérence interne et vérifications numériques, documentés ci-dessus.
- Aucune figure SVG produite (aucune figure du sujet n'était lisible ; les tracés demandés sont décrits en texte).
