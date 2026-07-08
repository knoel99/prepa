# Bilan — notation des copies IA (barème 6+1 /20) — X-ENS Maths A MP 2022

*Mesures initiales 2026-06-13. **Révisé 2026-06-15** (voir bannière). Chiffres :
`data/generated/copies/copie_*.meta.json` (génération) et
`data/generated/evaluations/evaluation_*_juge-opus.json` (notation). Graphiques :
`../data/generated/graphiques/*.png` (`bellecopie graphiques`). Barème détaillé : [`BAREME.md`](BAREME.md).*

> ## ⚠️ Révision 2026-06-15 — une partie des chiffres est à régénérer
>
> Deux changements de **base documentaire** invalident les résultats `annales` et `jury` ci-dessous :
> 1. **Annales Maths A 2010–2021 téléchargées** (11 années, sujets + rapports). Le niveau `annales`
>    n'est **plus ≡ `programme`** : il injecte désormais 11 ans d'annales antérieures (≈ 104 pages,
>    ~355 k tokens). Voir `bellecopie corpus --status --only annales/x-ens_mp_maths`.
> 2. **Niveau `jury` rendu cumulatif** (`benchmark/levels.py`) : annales antérieures **+** rapport du
>    jury, conformément à la légende de l'échelle (et non plus rapport seul).
>
> **Conséquence** : les tableaux **`annales`** et **`jury`**, le **sweep d'effort** et toutes les
> conclusions qui en dépendent ont été produits **avant** ces changements → **à régénérer** (aucun run
> relancé). Ils sont conservés plus bas sous la mention *« avant révision »*, à titre indicatif.
> Seuls **`touriste`** et **`programme`** (qui n'injectent ni annales ni rapport) restent **valides tels quels**.
>
> **Fable 5 mis de côté** : corrigés + évaluations Fable archivés sous `data/archive/fable-2026-06-15/`
> (API de génération coupée, non régénérable sur la nouvelle base) → retirés de l'analyse et des graphiques.
> Les `.png` versionnés contiennent encore Fable et l'ancienne base : **à régénérer** après de nouveaux runs.

## Contexte

- **Notation absolue** par `bellecopie evaluer` (**barème 6+1 /20**), copies **anonymisées** (le juge ne
  voit ni le modèle ni la configuration). Remplace l'ancienne comparaison par paires (`bellecopie comparer`).
- **Graphiques** rebranchés sur `evaluation_*.json` (score /20, fidélité en axe séparé). Deux
  expériences héritées : **sweep d'effort** (Opus, figures `01`–`07`) et **sweep de capacité × niveau**
  (Haiku/Sonnet/Opus × touriste–jury, figures `08`–`10`).
- **Sonnet & Haiku générables** : `AnthropicProvider` étendu (tarifs, plafond 64K, effort
  conditionnel, réflexion à budget fixe pour Haiku qui ne supporte pas l'adaptatif).
- Anciens résultats `comparer` archivés sous `data/archive/comparer-2026-06-13/` ; corrigés Fable sous
  `data/archive/fable-2026-06-15/`.

## Méthodologie

- **6 critères pondérés** → **score qualité /20** (déterministe) : Exactitude 30, Rigueur &
  justification 25, Honnêteté 10, Complétude & profondeur 15, Maîtrise du cours & périmètre 10,
  Rédaction 10. **+1** : fidélité au rapport /10 (axe séparé, seulement si le rapport est injecté).
  Plus une **note jury /20** (note simulée au concours). Doctrine complète : [`BAREME.md`](BAREME.md).
- **Juge** : `opus` (`claude-opus-4-8`), `--effort high`, copies anonymisées.
- **Échelle de préparation de l'« IA-candidat »** : quatre paliers **cumulatifs** (chacun reprend le
  précédent et ajoute un cran). Documents injectés à la **génération** (`bellecopie copie`) : **Sys** =
  prompt système, **Prog** = programmes MPSI+MP, **Suj** = sujet, **Ann** = annales antérieures,
  **Rap** = rapport du jury.

| Code | Libellé court (légendes) | Préparation cumulative |
|------|--------------------------|------------------------|
| `touriste` | L'IA touriste | Découvre le sujet le jour J, sans rien avoir préparé. |
| `programme` | + le programme | A appris le programme, puis découvre le sujet. |
| `annales` | + les annales | A appris le programme et s'est entraînée sur les annales (sujets, rapports et copies IA des années passées). |
| `jury` | + le rapport du jury | A appris le programme, s'est entraînée sur les annales et a lu le rapport de jury de l'épreuve qu'elle compose. |

## Résultats valides — `touriste` et `programme`

Niveaux qui n'injectent ni annales ni rapport : **inchangés** par la révision du 2026-06-15.
**effort** : `low→max` (Opus), `high` (Sonnet), `fixe` = budget de réflexion fixe (Haiku, qui ne
supporte ni effort ni thinking adaptatif).

### `touriste` — sujet seul (modèle nu, sans prompt système)

| modèle | effort | Sys | Prog | Suj | Ann | Rap | sortie (tok) | réfl. % | coût gén. | **score /20** | jury /20 | fid. /10 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|--:|:--:|--:|:--:|:--:|:--:|
| haiku | fixe | — | — | ✓ | — | — | 2 952 | — | $0,03 | **6,9** | 4,5 | — |
| sonnet | high | — | — | ✓ | — | — | 68 149 | — | $1,30 | **12,3** | 8,0 | — |
| opus | max | — | — | ✓ | — | — | 119 537 | — | $3,07 | **19,3** | 19,0 | — |
| opus | max | — | — | ✓ | — | — | 106 602 | 92 | $2,74 | **19,3** | 18,5 | — |

*Deux runs opus (capacité × niveau « touriste » et sweep d'effort « brut ») = deux tirages de la même config.*

### `programme` — + le programme (millésime), puis le sujet

| modèle | effort | Sys | Prog | Suj | Ann | Rap | sortie (tok) | réfl. % | coût gén. | **score /20** | jury /20 | fid. /10 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|--:|:--:|--:|:--:|:--:|:--:|
| haiku | fixe | ✓ | ✓ | ✓ | — | — | 18 205 | — | $0,19 | **11,6** | 11,5 | — |
| sonnet | high | ✓ | ✓ | ✓ | — | — | 139 925 | — | $3,56 | **18,7** | 18,0 | — |
| opus | max | ✓ | ✓ | ✓ | — | — | 113 013 | — | $3,44 | **19,3** | 19,0 | — |

### Ce que ces deux niveaux montrent déjà

- **Échelle de capacité franche** à niveau égal : Haiku ≪ Sonnet < Opus.
- **Le modèle nu (touriste) s'effondre pour les petits modèles** : haiku **6,9**, sonnet **12,3** — mais
  **Opus reste excellent sans rien** (**19,3** au touriste). La robustesse « sans documentation » est le
  vrai marqueur de capacité.
- **Le grand saut est touriste→programme** (prompt système + programmes) pour haiku (+4,7) et surtout
  sonnet (+6,4) ; Opus, déjà saturé, n'en profite pas.

---

## ⏳ Résultats avant révision — `annales`, `jury`, sweep d'effort (à régénérer)

> Les tableaux ci-dessous ont été mesurés **avant** le téléchargement des annales et la mise en
> cumulatif de `jury`. Ils ne correspondent **plus** à ce que produit le code actuel et sont conservés
> à titre d'archive. **Ne pas les citer comme courants.** Fable a été retiré (archivé).

### `annales` — *avant révision* : ici la colonne **Ann** était vide

> À l'époque, **aucune annale Maths A antérieure à 2022 n'était sur disque** : le niveau `annales` a
> tourné **sur les mêmes documents que `programme`** (Ann « — »). Depuis le 2026-06-15, `annales`
> injecte **11 années** d'annales antérieures → ces chiffres sont **caducs**.

| modèle | effort | Sys | Prog | Suj | Ann | Rap | sortie (tok) | réfl. % | coût gén. | **score /20** | jury /20 | fid. /10 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|--:|:--:|--:|:--:|:--:|:--:|
| haiku | fixe | ✓ | ✓ | ✓ | — | — | 22 462 | — | $0,21 | **11,2** | 12,0 | — |
| sonnet | high | ✓ | ✓ | ✓ | — | — | 104 888 | — | $2,20 | **17,2** | 17,0 | — |
| opus | xhigh | ✓ | ✓ | ✓ | — | — | 92 555 | 71 | $2,93 | **20,0** | 19,5 | — |
| opus | max | ✓ | ✓ | ✓ | — | — | 122 497 | — | $3,70 | **19,8** | 19,0 | — |
| opus | max | ✓ | ✓ | ✓ | — | — | 126 626 | 79 | $3,78 | **19,8** | 19,5 | — |

*Les runs opus `∅rap` (Sys+Prog+Suj, sans rapport) du sweep d'effort sont rangés ici ; sans annales
injectées, ils équivalent en réalité au niveau `programme`.*

### `jury` — *avant révision* : rapport **sans** les annales antérieures

> Ces runs ont reçu Prog+Suj+**Rap** mais **pas** les annales antérieures (`jury` n'était pas encore
> cumulatif). Le `jury` actuel injecte **Ann + Rap** → chiffres et coûts à régénérer (contexte ~368 k tokens).

| modèle | effort | Sys | Prog | Suj | Ann | Rap | sortie (tok) | réfl. % | coût gén. | **score /20** | jury /20 | fid. /10 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|--:|:--:|--:|:--:|:--:|:--:|
| haiku | fixe | ✓ | ✓ | ✓ | — | ✓ | 17 678 | — | $0,20 | **13,3** | 14,0 | 7 |
| sonnet | high | ✓ | ✓ | ✓ | — | ✓ | 90 373 | — | $1,99 | **19,8** | 19,0 | 10 |
| opus | low | ✓ | ✓ | ✓ | — | ✓ | 48 581 | 48 | $1,90 | **20,0** | 19,5 | 10 |
| opus | medium | ✓ | ✓ | ✓ | — | ✓ | 62 612 | 59 | $2,25 | **20,0** | 20 | 10 |
| opus | high | ✓ | ✓ | ✓ | — | ✓ | 70 288 | 57 | $2,44 | **20,0** | 19,5 | 10 |
| opus | xhigh | ✓ | ✓ | ✓ | — | ✓ | 106 168 | 68 | $3,34 | **20,0** | 20 | 10 |
| opus | max | ✓ | ✓ | ✓ | — | ✓ | 106 244 | — | $3,36 | **19,8** | 19,5 | 10 |

### Constats *avant révision* (à reconfirmer)

Tendances observées sur l'ancienne base — **indicatives**, à revalider après régénération :

- **jury (rapport) tire les meilleurs vers le haut et active la fidélité** : sonnet et opus atteignent
  **fid. 10/10** ; **haiku plafonne à 7/10** (moins fidèle au rapport, même en le recevant).
- **Coût** : haiku ~$0,2, sonnet ~$2, opus ~$3,4 par corrigé jury (ancien, sans annales). Sonnet jury
  égalait Opus (**19,8/20 pour $1,99**, ~60 % du coût). À recalculer : le `jury` cumulatif est ~3× plus lourd.

### Effet plafond *avant révision* (sweep d'effort opus)

> ⚠️ Ne valait que pour le **sweep d'effort** (Opus, à jury sans annales) — figures `01`–`07`. À
> régénérer sur la nouvelle base.

Avec le barème absolu et opus comme juge, **tout saturait** : `score qualité` ∈ **[19,3 ; 20]/20**
(σ ≈ 0,24), `note jury` ∈ **[18,5 ; 20]/20**, fidélité **10/10** dès que le rapport était injecté.
L'**anonymisation n'a rien changé** → la saturation venait du **juge/barème**, pas d'une fuite de
configuration. Entre deux efforts d'un même modèle haut de gamme, la notation absolue **ne discriminait
plus**. Ce que le sweep confirmait malgré tout : la **qualité mathématique** est excellente et **plate
selon l'effort** (low ≈ xhigh) ; la **fidélité au rapport** est l'apport décisif du document.

---

## Coût de génération selon le modèle

Tarifs $/Mtok : **opus 5/25, sonnet 3/15, haiku 1/5** (cache write 1,25×, read 0,1×). Modèle de prix
vérifié au centime sur les méta opus. Sonnet/Haiku **générables** (`AnthropicProvider` étendu).

**Spécificités Sonnet/Haiku (codées dans `AnthropicProvider`) :** plafond de sortie **64K** (vs 128K
Opus) — la boucle de continuation recoud les copies plus longues (sonnet programme : 140k jetons en 3
parties, sans perte) ; `xhigh`/`max` = **Opus seul** (Sonnet plafonne à `high`) ; **Haiku n'accepte
ni `effort` ni `thinking:adaptive`** → réflexion à **budget fixe (16K)**.

> Les coûts/scores `jury` du tableau comparatif précédent valaient pour l'ancien `jury` (rapport seul,
> ~115 k tokens). Le `jury` cumulatif actuel (~368 k tokens) coûtera sensiblement plus — chiffres à régénérer.

## Recommandation *(provisoire — à reconfirmer après régénération)*

Tendances de l'ancienne base, encore raisonnables comme défaut mais à revalider :

| Situation | Choix | Pourquoi (ancienne base) |
|---|---|---|
| **Cas nominal (documentation complète)** | **`sonnet --effort high`** | égalait Opus (19,8/20) à ~60 % du coût |
| Qualité maximale / robustesse | `opus --effort medium`→`max` | seul à tenir **sans documentation** (touriste : 19,3 vs 12,3) |
| Budget très serré | `haiku` | $0,20 mais **13,3/20** (fidélité 7/10) — relecture indispensable |
| Pas de rapport / pas de programmes | `opus` | les petits modèles s'effondrent à touriste ; Opus reste excellent |

**Défaut conseillé : `sonnet --effort high` ; `opus` dès que la documentation manque.** Fable n'est
plus générable (API coupée) et a été mis de côté.

## Réserves

- **À régénérer** : les niveaux `annales` (annales désormais injectées) et `jury` (désormais cumulatif),
  donc le sweep d'effort, les graphiques `.png` et les conclusions associées. Seuls `touriste` et
  `programme` sont à jour.
- **Deux régimes** (observé avant révision) : à capacité maximale le barème sature ; à capacité variable
  il discrimine. Ne pas mélanger les deux lectures.
- **Biais juge≈auteur** : le juge (opus) est apparenté aux copies opus ; l'anonymisation retire la fuite
  de configuration, pas la parenté de modèle — peut flatter Opus.
- `thinking %` estimé par `count_tokens` avec le **tokenizer propre à chaque modèle** ; un seul sujet
  testé (X-ENS Maths A 2022).
