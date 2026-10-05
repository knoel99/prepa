# Aération des corrigés (#144)

Règle : une phrase qui contient au moins deux notations mathématiques
reste sur **une seule ligne**, avec une ligne vide avant et après
(issue #84 : une ligne non vide = un bloc). Pas de découpe interne.

- Scannés : 185
- Changés : 172
- Inchangés : 7
- Protégés (non réécrits) : 6
- Échecs : 0

Sauvegarde : `backup/aeration-144/<clé>` (premier original, non écrasé).
Le MD5 relu égale les octets envoyés, et l'ETag égale ce MD5.
`annales/` n'est pas parcouru.

## Clés protégées

- `copies/agro-veto/tb/algorithmique-et-informatique/2026/claude-code.md`
- `copies/ccinp/mp/sciences-industrielles/2026/claude-code.md`
- `copies/mines-ponts/pc/chimie/2026/claude-code.md`
- `copies/x-ens/mp/maths-a/2022/haiku-annales.md`
- `copies/x-ens/mp/maths-a/2022/sonnet-programme.md`
- `copies/x-ens/mpi/informatique-c/2026/opus.md`

## Extraits

### `copies/x-ens/mp/maths-a/2026/opus.md`

```diff
@@ -12,9 +12,13 @@
 antérieures de la même épreuve.
-**Thème et fil directeur.** Le sujet mesure la distance entre une matrice $A$ et les polynômes qu'on
-lui applique, à travers la norme subordonnée $\vert\vert\vert \cdot \vert\vert\vert$. La partie **A** établit un principe du maximum
+**Thème et fil directeur.**
+
+Le sujet mesure la distance entre une matrice $A$ et les polynômes qu'on lui applique, à travers la norme subordonnée $\vert\vert\vert \cdot \vert\vert\vert$.
+
+La partie **A** établit un principe du maximum
 polynomial via une matrice unitaire compagnon. La partie **B** en tire l'inégalité de Von Neumann :
-pour une contraction, $\vert\vert\vert p(A)\vert\vert\vert \leq \Vert p\Vert_{\mathbb{D}}$, obtenue par une dilatation unitaire par blocs. La partie **C**
-introduit le Hausdorffien $\mathcal{H}(A)$ et le rayon numérique $r(A)$, et démontre la sous-multiplicativité des
-puissances $r(A^{k}) \leq r(A)^{k}$. La partie **D** assemble le tout vers la conjecture de Crouzeix $\vert\vert\vert p(A)\vert\vert\vert \leq$
-$2\Vert p\Vert_{\mathcal{H}(A)}$.
+pour une contraction, $\vert\vert\vert p(A)\vert\vert\vert \leq \Vert p\Vert_{\mathbb{D}}$, obtenue par une dilatation unitaire par blocs.
+
+La partie **C** introduit le Hausdorffien $\mathcal{H}(A)$ et le rayon numérique $r(A)$, et démontre la sous-multiplicativité des puissances $r(A^{k}) \leq r(A)^{k}$.
+
+La partie **D** assemble le tout vers la conjecture de Crouzeix $\vert\vert\vert p(A)\vert\vert\vert \leq$ $2\Vert p\Vert_{\mathcal{H}(A)}$.
 
@@ -37,7 +41,10 @@
 
-**Rédaction.** L'application $f : x \mapsto \Vert Ax\Vert$ est continue sur $\mathbb{C}^{n}$ (composée de l'application linéaire
-$x \mapsto Ax$, continue en dimension finie, et de la norme $\Vert\cdot\Vert$, continue). La sphère $S = \{x \in \mathbb{C}^{n} : \Vert x\Vert =$
-$1\}$ est fermée et bornée dans l'espace de dimension finie $\mathbb{C}^{n}$, donc compacte, et non vide car $n \geq 1$.
-D'après le théorème des bornes atteintes, $f$ y atteint sa borne supérieure : $\vert\vert\vert A\vert\vert\vert = sup_{\Vert x\Vert=1} \Vert Ax\Vert$
-existe (est finie) et est un maximum.
+**Rédaction.**
```

### `copies/x-ens/pc/physique-b/2025/claude.md`

```diff
@@ -18,3 +18,5 @@
 
-> Convention de l'énoncé : \(q^2 = e^2/(4\pi\epsilon_0)\), \(e>0\). A.N. avec **un seul chiffre significatif** (consigne de l'énoncé).
+> Convention de l'énoncé : \(q^2 = e^2/(4\pi\epsilon_0)\), \(e>0\).
+
+A.N. avec **un seul chiffre significatif** (consigne de l'énoncé).
 
@@ -26,5 +28,11 @@
 
-**Stratégie.** Modèle de Bohr : équilibre force de Coulomb / force centripète + quantification du moment cinétique \(mvr=n\hbar\) avec \(n=1\).
-
-**Rédaction.** Orbite circulaire de rayon \(r\), vitesse \(v\). La force de Coulomb noyau–électron est centripète :
+**Stratégie.**
+
+Modèle de Bohr : équilibre force de Coulomb / force centripète + quantification du moment cinétique \(mvr=n\hbar\) avec \(n=1\).
+
+**Rédaction.**
+
+Orbite circulaire de rayon \(r\), vitesse \(v\).
+
+La force de Coulomb noyau–électron est centripète :
 \[
@@ -32,3 +40,6 @@
 \]
-Quantification (niveau fondamental) : \(m v r = \hbar\), soit \(v=\hbar/(mr)\). En reportant :
+
+Quantification (niveau fondamental) : \(m v r = \hbar\), soit \(v=\hbar/(mr)\).
+
```
