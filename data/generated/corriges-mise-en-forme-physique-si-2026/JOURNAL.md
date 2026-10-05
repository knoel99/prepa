# Lot physique / SI 2026 — mise en forme

Écriture R2 du 2026-10-05, clés identiques, Markdown seulement.
Règles : `appliquer` de `bellecopie mettre-en-forme`
(commit `92d992b` sur `cursor/mise-en-forme-corriges-40a4`, PR #128).
Branche prise sur `master`. La lignée #94 / #128 n'est pas fusionnée,
et `sync_docs_to_r2` n'a pas été lancé.
Les autres clés physique / SI 2026 hors de cette liste n'ont pas été écrites.

## PDF

Aucun PDF jumeau n'a été réécrit. `annales/` n'a pas été lu pour écriture.

## Clés sautées

Aucune des 18 clés demandées n'était absente.
La clé thématique protégée n'est pas dans les 18 et n'a pas été écrasée :

- `copies/ccinp/mp/sciences-industrielles/2026/claude-code.md` (protégée, skip absolu)

Les cinq autres clés protégées, hors de ce lot, n'ont pas été écrasées non plus :

- `copies/agro-veto/tb/algorithmique-et-informatique/2026/claude-code.md`
- `copies/mines-ponts/pc/chimie/2026/claude-code.md`
- `copies/x-ens/mp/maths-a/2022/haiku-annales.md`
- `copies/x-ens/mp/maths-a/2022/sonnet-programme.md`
- `copies/x-ens/mpi/informatique-c/2026/opus.md`

## MD5

Sauvegarde locale immédiatement avant chaque `put`. Après le `put`, relecture :
le MD5 relu égale le MD5 des octets envoyés, et l'ETag égale ce MD5.
Un second `get` après les dix-huit écritures confirme les mêmes empreintes.
Aucun échec MD5. `Content-Type` posé à `text/markdown`.

| Clé | MD5 avant | MD5 après (relu) | Octets | Questions | Encadrés | d romain | Nombres SI | Ordre |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| `copies/x/mp/physique-et-si/2026/opus.md` | `ac27c65f8306b9864e428758ce79ce47` | `3860f50d62c388dd7ae658e643399bab` | 48758 | 50 | 39 | 18 | 57 | oui |
| `copies/x/pc/physique-a/2026/claude-code.md` | `a0d21402dc3be28a8d82d91834e91a9c` | `07220e96550e2f2af5310261b5cd9cde` | 44267 | 43 | 41 | 9 | 31 | oui |
| `copies/x-ens/mp/physique/2026/opus.md` | `d7880894a1e0d27b1d25b80c5fd6522f` | `5cfbc9c38968b9b13141c6b9bb5cdb48` | 44736 | 56 | 52 | 50 | 26 | oui |
| `copies/x-ens/mpi/physique-mpi/2026/opus.md` | `d2e5c07c6e881605a5df5cc35d1046b0` | `d94de5d98a656c23062f4dfd17e703b7` | 32395 | 35 | 35 | 31 | 29 | oui |
| `copies/x-ens/pc/physique-b/2026/claude-code.md` | `8713bbe2981d869eeaf2a0bed7aed97e` | `2e0f9ccaac1cafed5f57285f3474d1e0` | 43863 | 45 | 42 | 21 | 1 | oui |
| `copies/ccinp/mp/physique/2026/claude-code.md` | `4ff90404dc7cdbce9615b48c025e7ce9` | `a0f7ca1ed5d3c2f70c20667e8e4de3e4` | 102496 | 74 | 69 | 54 | 71 | oui |
| `copies/ccinp/mp/physique-chimie/2026/claude-code.md` | `9a5145237984bff2be404a9282e4dfe6` | `fb64dcead4ccff8e8bc1b1fd13f59dae` | 96770 | 0 | 0 | 96 | 154 | sans titre reconnu |
| `copies/ccinp/mpi/physique-chimie/2026/claude-code.md` | `b4fab68708195b1a62e14fc0ab005231` | `8e349cc71c3af3fdc45a12c78586dcfa` | 80505 | 33 | 33 | 82 | 134 | oui |
| `copies/ccinp/pc/physique/2026/claude-code.md` | `a44eb8b77871354c31c07a1ce5565c4f` | `78d838c0047975884c59b34d75f5ae59` | 83522 | 45 | 45 | 60 | 42 | oui |
| `copies/ccinp/psi/physique-chimie/2026/claude-code.md` | `33ad3d12ebbffe90504c781ff110262a` | `5f89fabbfe30782d82e3a0f018f3d0e8` | 81854 | 36 | 35 | 72 | 102 | oui |
| `copies/ccinp/psi/sciences-industrielles/2026/claude-code.md` | `2d8b211d8a0db0ba19b104feed09bf45` | `6091222c0a7adda196693a72187d7425` | 101941 | 38 | 33 | 25 | 190 | oui |
| `copies/centrale-supelec/mp/physique-chimie-1/2026/claude-code.md` | `88055f09415053ebb949397dd252c41b` | `5fc0531fc38cc4b2a1516b18cf8459c8` | 100852 | 0 | 0 | 49 | 129 | sans titre reconnu |
| `copies/centrale-supelec/mp/physique-chimie-2/2026/claude-code.md` | `1d05a7f35f43f616908797230520ac9c` | `941ed749211ced815af386e2748798ae` | 98005 | 44 | 43 | 52 | 213 | oui |
| `copies/centrale-supelec/mp/sciences-industrielles/2026/claude-code.md` | `558dc6f1eda13961f2f4b750d988719e` | `bc87f5f3b52021fdebd7ac6d1ac36e04` | 91787 | 33 | 33 | 11 | 265 | oui |
| `copies/mines-ponts/mp/physique-1/2026/claude-code.md` | `7b365d6e7f0534bd2a345c2a029162ee` | `a1454fbc0b700186c218e6ca7c61aebe` | 72882 | 25 | 25 | 35 | 115 | oui |
| `copies/mines-ponts/mp/physique-2/2026/claude-code.md` | `bdd79b1c5e3627dc8d1ab63d7a53affc` | `f487cf9724f295a7ac9a0e374bcab00a` | 76750 | 22 | 22 | 19 | 77 | oui |
| `copies/mines-ponts/mp/sciences-industrielles/2026/claude-code.md` | `e44c47c9b03aef92ea007a792b9d3bbe` | `cbae1cc550f88371f31efa066d3f475f` | 73133 | 24 | 23 | 34 | 96 | oui |
| `copies/mines-ponts/psi/physique-1/2026/claude-code.md` | `6e5c8150028694d27e32fc385f6694f0` | `da278a27878e26c98d4f284b4f0c67e8` | 87230 | 22 | 22 | 72 | 82 | oui |

Deux fichiers numérotent `**Question Q1**`. La règle de `92d992b` attend un identifiant
qui commence par un chiffre (`**Question 1**`, `### Q1`) : ces titres restent en gras,
le `d` romain et les nombres SI sont quand même appliqués. Aucun titre n'a été inventé.

- `copies/ccinp/mp/physique-chimie/2026/claude-code.md`
- `copies/centrale-supelec/mp/physique-chimie-1/2026/claude-code.md`

Ces deux clés ont été repassées ensuite avec la règle qui conserve le `Q` (`repasse-question-q/JOURNAL.md`).

## Extraits

Le second bloc, lorsqu'il est présent, est un extrait plus loin dans le fichier, pas la ligne suivante.

### `copies/x/mp/physique-et-si/2026/opus.md`

Avant :

```markdown
**Question 1.a**
```

Après :

```markdown
### Question 1.a
$\boxed{m \frac{d\vec v}{\mathrm{d}t} = q \vec{E}(\vec{r},t) + \vec{v} \wedge \vec{B}(\vec{r},t) .}$
```

Les trois titres de niveau 1 consécutifs en tête ont été recollés en un seul (règle du formateur), sans ajout de mots.

### `copies/x/pc/physique-a/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{E = \frac{\sigma}{\epsilon_{0}}}$
```

### `copies/x-ens/mp/physique/2026/opus.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{E_{p,n} = \frac{1}{2} \kappa\delta_{n}^{2} .}$
```

### `copies/x-ens/mpi/physique-mpi/2026/opus.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
Soleil–Didymos, et lire directement $\boxed{r_{max} = 3,3r_{0}}$. Il faut retrancher $r_{0}$.
```

### `copies/x-ens/pc/physique-b/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{\frac{n+1 n n 1 n}{mu\ddot_{n} = \beta (u_{n+1} - u_{n}) + \beta (u_{n-1} - u_{n}) = \beta (u_{n+1} + u_{n-1} - 2u_{n})}}$
```

### `copies/ccinp/mp/physique/2026/claude-code.md`

Après :

```markdown
### Question 1.a
du sol ( $\boxed{z = 0}$). $\square$
```

### `copies/ccinp/mp/physique-chimie/2026/claude-code.md`

Après :

```markdown
(pas de titre `### Question` : le motif `**Question Qn**` n'est pas reconnu)
```

### `copies/ccinp/mpi/physique-chimie/2026/claude-code.md`

Avant :

```markdown
### Q1
```

Après :

```markdown
### Question 1
$\boxed{\vec{G}(M) \cdot d\vec{S} = -4\pi G\int\int_{V}\int \mu(P)\, \mathrm{d}\tau = -4\pi GM_{int}}$
```

### `copies/ccinp/pc/physique/2026/claude-code.md`

Après :

```markdown
### Question 1
(l'indice de l'air vaut $\boxed{n = 1}$, et l'énoncé demande de ne pas tenir compte des déphasages de réflexion,
```

### `copies/ccinp/psi/physique-chimie/2026/claude-code.md`

Après :

```markdown
### Question 1
$\boxed{\frac{ps, donc en m^{-2}}{[D] = m^{2} \cdot s^{-1}}}$
```

### `copies/ccinp/psi/sciences-industrielles/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{V P/(V P + FN) = 90/116 \approx 78 \%}$, supérieur aux $63 \%$ de la figure 4 — c'est bien l'effet des «
```

### `copies/centrale-supelec/mp/physique-chimie-1/2026/claude-code.md`

Après :

```markdown
(pas de titre `### Question` : le motif `**Question Qn**` n'est pas reconnu)
```

### `copies/centrale-supelec/mp/physique-chimie-2/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{NO : 5 + 6 = 11}$ électrons, soit 5 doublets et **un électron célibataire**$.$
```

### `copies/centrale-supelec/mp/sciences-industrielles/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$z_{s}(t_{3}) = 130$ m et $\boxed{z_{s}(t_{7}) = 0}$ m
```

### `copies/mines-ponts/mp/physique-1/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{\lambda_{0} = \frac{hc}{E_{i} - E_{f}}}$
```

### `copies/mines-ponts/mp/physique-2/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
d'onde $\boxed{\lambda_{0} = 2{,}0 \mu m = 2{,}0 \times 10^{-6}}$ m est donc supérieure à la plus grande longueur d'onde visible :
```

### `copies/mines-ponts/mp/sciences-industrielles/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{x(t) = \right\}x(t_{1}) + V_{max} (t - t_{1})}$ sur $[t_{1},t_{2}],$
```

### `copies/mines-ponts/psi/physique-1/2026/claude-code.md`

Avant :

```markdown
**Question 1**
```

Après :

```markdown
### Question 1
$\boxed{\mu Q(\vec{v}_{s} - \vec{v}_{e}) = \vec{R}_{ext}}$ (1)
```

## Échecs

Aucun. Dix-huit clés écrites, zéro absente, zéro échec MD5.
La clé protégée `copies/ccinp/mp/sciences-industrielles/2026/claude-code.md` n'a pas été écrite.

Le batch 2 (36 clés restantes, hors protégée) est journalisé dans `batch2/JOURNAL.md`.
La repasse des deux clés `**Question Q1**` est dans `repasse-question-q/JOURNAL.md`.
Les titres seuls de CCINP MP sciences industrielles sont dans `si-ccinp-titres/JOURNAL.md`.
Les formules illisibles laissées telles quelles sont dans `FORMULES-A-CORRIGER.md`.

