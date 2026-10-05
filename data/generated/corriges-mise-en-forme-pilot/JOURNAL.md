# Lot pilote — mise en forme des corrigés 2026

Écriture R2 du 2026-10-05, clés identiques, Markdown seulement.
Règles : `appliquer` de `bellecopie mettre-en-forme`
(commit `92d992b` sur `cursor/mise-en-forme-corriges-40a4`, PR #128).
Cette branche part de `master`. La lignée #94 / #128 n'est pas fusionnée,
et `sync_docs_to_r2` n'a pas été lancé.

Les règles, dans l'ordre du fichier et sans réécrire le fond :

- `**Question n**` ou `### Qn` devient `### Question n` (l'ordre n'est pas réarrangé) ;
- le dernier résultat porteur d'un `=` avant le `$\square$` de fin de rédaction passe dans `\boxed{}` ;
- le `d` de dérivation ou d'intégration devient `\mathrm{d}` ;
- virgule décimale et tranches de trois chiffres du SI en français, hors numérotation.

Une question sans phrase est signalée, pas complétée. Le TeX déjà cassé par la lecture des glyphes n'est pas réparé.

## PDF

Chaque clé Markdown de ce lot a un PDF jumeau sur R2. Aucun PDF n'a été réécrit :
la phase 1 a montré que `pdflatex` échoue sur ces `apres.md` (`\right` orphelin, `\left` ouvert, formule non fermée).
Ce pilote n'invente pas le TeX manquant pour faire passer la compilation.

## Clés protégées

Aucune n'était dans le lot (maths 2026). Elles n'ont pas été lues pour écriture, ni écrasées :

- `copies/agro-veto/tb/algorithmique-et-informatique/2026/claude-code.md`
- `copies/ccinp/mp/sciences-industrielles/2026/claude-code.md`
- `copies/mines-ponts/pc/chimie/2026/claude-code.md`
- `copies/x-ens/mp/maths-a/2022/haiku-annales.md`
- `copies/x-ens/mp/maths-a/2022/sonnet-programme.md`
- `copies/x-ens/mpi/informatique-c/2026/opus.md`

## MD5

Sauvegarde locale immédiatement avant chaque `put`. Après le `put`, relecture de l'objet :
le MD5 relu égale le MD5 des octets envoyés, et l'ETag R2 (objet non multipart) égale ce MD5.
Un second `get` de contrôle, après les quinze écritures, confirme les mêmes empreintes.
Aucun échec MD5. `Content-Type` laissé à `text/markdown`.

| Clé | MD5 avant | MD5 après (relu) | Octets | Questions | Encadrés | d romain | Nombres SI | Ordre |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| `copies/x/mp/maths-b/2026/opus.md` | `0678b496fb34f5c83300aa4c66c6ed07` | `dd14ad73c7a7006d833fcf62c6e1dc09` | 42821 | 30 | 30 | 27 | 54 | oui |
| `copies/x-ens/mp/maths-a/2026/opus.md` | `da51b6052d4a5caa79fee9f3f22d64f6` | `ad9194ac588178481e59a98973f406d0` | 49311 | 28 | 28 | 0 | 2 | oui |
| `copies/x-ens/pc/maths-pc/2026/claude-code.md` | `2b0e4fd429e0d71905cb5e8f0e07efd3` | `be7895ac496717dd38ff4d9df460b288` | 55072 | 32 | 30 | 0 | 56 | oui |
| `copies/banque-pt/pt/maths-b/2026/claude-code.md` | `ddcc2ff48a7cc5c0e4be02cd24b4e67b` | `93f05a2f11cbb3650801c84e32fb44f1` | 57123 | 27 | 27 | 4 | 5 | signalé |
| `copies/banque-pt/pt/maths-a/2026/claude-code.md` | `6a2d69622ceacb45a3249c2390bb36e4` | `777002cd6d29bcb4fadc37bddf1ed95c` | 59754 | 16 | 15 | 0 | 36 | signalé |
| `copies/banque-pt/pt/maths-c/2026/claude-code.md` | `bb660fab74344d349b33202fa2848cc6` | `c0a7faf057746236ddd5296c256b9afb` | 53416 | 29 | 29 | 33 | 8 | signalé |
| `copies/ccinp/mp/maths-1/2026/claude-code.md` | `46c75ee2186ace05ff7bf6a99d463b45` | `fefcab729f47454073d197dd7af15153` | 60371 | 22 | 18 | 66 | 25 | oui |
| `copies/ccinp/mp/maths-2/2026/claude-code.md` | `9d1cca39c97a64c8677c21eff9b51efc` | `b51e2239afd620e8ea215cf5b05dd4ee` | 54566 | 20 | 20 | 34 | 7 | oui |
| `copies/centrale-supelec/mp/maths-1/2026/claude-code.md` | `489d4b66a2398ccab97cdb6b9c95ee19` | `9a25c637b37e4e3088edd51252ad2d0b` | 109967 | 41 | 41 | 3 | 66 | oui |
| `copies/centrale-supelec/mp/maths-2/2026/claude-code.md` | `94982851fea6b09f0105ff77f5872bd8` | `6d635ba5552411f1268d3b8c80034f5d` | 83391 | 38 | 37 | 62 | 5 | oui |
| `copies/mines-ponts/mp/maths-1/2026/claude-code.md` | `968f97f81c703a4ba65cab36b83a15d3` | `d0b17bfb7b7e95561a05c090e3f0cf54` | 82610 | 18 | 18 | 36 | 10 | oui |
| `copies/mines-ponts/mp/maths-2/2026/claude-code.md` | `ca09a3cc5fa282fec38acf7d72445649` | `7920fd836b951dd561b55a20ccbdaea9` | 94158 | 30 | 30 | 26 | 38 | oui |
| `copies/e3a-polytech/mp/maths/2026/claude-code.md` | `f61316e9249a634ad5ec79b26b9c48a8` | `2bfae8a46546bd5cfb3533ec829901de` | 60435 | 37 | 37 | 27 | 17 | signalé |
| `copies/ccinp/pc/maths/2026/claude-code.md` | `aa19cab3b6fcd206ed681e482e737705` | `ad0c55ede5d769adb645e10caa1cd7a9` | 77375 | 37 | 37 | 28 | 33 | oui |
| `copies/mines-ponts/pc/maths-1/2026/claude-code.md` | `2fabc92c2173a3b2a6f198b185c78ebb` | `6d86e43c9831cde819071406c8306846` | 90930 | 25 | 25 | 0 | 10 | oui |

## Extraits

Le fond des solutions n'est pas recopié ici. Le bloc « Avant » est le titre de question tel qu'il était. Le bloc « Après » reprend ce titre, puis, lorsqu'une ligne courte existe, un extrait plus loin dans le fichier (résultat encadré ou `d` romain) — ce n'est pas la ligne suivante.

### `copies/x/mp/maths-b/2026/opus.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
donc $\boxed{u_{n} = (-1)^{n+1}n}$. $\square$
```

### `copies/x-ens/mp/maths-a/2026/opus.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{\vert\vert\vert A\vert\vert\vert = m_{x/=}a_{0}x \frac{\Vert Ax\Vert}{\Vert x\Vert}}$
```

### `copies/x-ens/pc/maths-pc/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
```

### `copies/banque-pt/pt/maths-b/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
surjective sur $\mathbb{R}$, de rang $1$, et $\boxed{dimH = dim\mathbb{R}_{3}[X] - 1 = 4 - 1 = 3}$.
```

Signalement (texte non modifié sur ce point) : Questions hors de l'ordre du fichier après lecture des numéros : 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13. Le texte n'a pas été réordonné.

### `copies/banque-pt/pt/maths-a/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{\frac{1 1}{\chi = (X - 4)(X + 1), M = P D P^{-1} diagonalisable dans \mathcal{M} (\mathbb{R}) et \mathcal{M} (\mathbb{C})}}$
```

Signalement (texte non modifié sur ce point) : Questions hors de l'ordre du fichier après lecture des numéros : 1, 2, 3, 4, 5, 6, 7, 8, 2, 3, 4, 5, 6, 2, 5, 2. Le texte n'a pas été réordonné.

### `copies/banque-pt/pt/maths-c/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
```

Signalement (texte non modifié sur ce point) : Questions hors de l'ordre du fichier après lecture des numéros : 1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 5, 6, 7, 8, 1, 2, 3, 4, 5. Le texte n'a pas été réordonné.

### `copies/ccinp/mp/maths-1/2026/claude-code.md`

Avant :

```markdown
### Q1
```

Après :

```markdown
### Question 1
$g(x) = \int_{\mathbb{R}} \frac{x}{x^{2}+t^{2}} e^{it}\, \mathrm{d}t$ — c'est-à-dire, à un changement d'échelle près, la transformée de Fourier de
```

### `copies/ccinp/mp/maths-2/2026/claude-code.md`

Avant :

```markdown
### Q1
```

Après :

```markdown
### Question 1
$\boxed{E_{3}(J) = Vect\bigl(^{t}(1,1,1)\bigr), E_{0}(J) = \{x_{1} + x_{2} + x_{3} = 0\}}$
```

### `copies/centrale-supelec/mp/maths-1/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
```

### `copies/centrale-supelec/mp/maths-2/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
```

### `copies/mines-ponts/mp/maths-1/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{P_{n+1} = X^{2}(P_{n} - P_{n}^{\prime})}$. $\square$
```

### `copies/mines-ponts/mp/maths-2/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\theta \equiv 0 [\pi]$, auquel cas $\boxed{R_{\theta} = \pm I_{2}}$. $\square$
```

### `copies/e3a-polytech/mp/maths/2026/claude-code.md`

Avant :

```markdown
**Question 1.1**
```

Après :

```markdown
### Question 1.1
donc $\boxed{u(\lambda P +\mu Q) = \lambda u(P)+\mu u(Q)}$ (deux polynômes dont les fonctions polynomiales coïncident sur
```

Signalement (texte non modifié sur ce point) : Questions hors de l'ordre du fichier après lecture des numéros : 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 2.1, 2.2, 3, 1, 2, 3, 4, 5, 6, 7.1, 7.2, 7.3, 7.4, 8, 9, 10, 11, 12, 2.1, 2.2.1, 2.2.2, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 4, 5. Le texte n'a pas été réordonné.

Signalement (texte non modifié sur ce point) : Questions sans phrase de justification (signalées, non complétées) : 2.2.1.

Sans phrase de justification, non complétées : 2.2.1.

### `copies/ccinp/pc/maths/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{M = \top \top = M,}$
```

### `copies/mines-ponts/pc/maths-1/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{\frac{u}{Sp(u) = \{0\} et tr(u) = 0.}}$
```

## Échecs

Aucun. Quinze clés écrites, zéro clé sautée dans le lot, zéro échec MD5.

