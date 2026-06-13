# Bilan — notation des corrigés (barème 6+1 /20) — X-ENS Maths A MP 2022

*Mise à jour 2026-06-13. Chiffres : `data/generated/corriges/corrige_*.meta.json` (génération) et
`data/generated/evaluations/evaluation_*_juge-opus.json` (notation). Graphiques :
`../data/generated/graphiques/*.png` (`prepa graphiques`). Barème détaillé : [`BAREME.md`](BAREME.md).*

## Contexte

- **API Fable 5 coupée** pour *générer* : les corrigés Fable existants sont conservés et restent
  notables (le juge est **opus**, pas fable).
- **Notation absolue** par `prepa evaluer` (**barème 6+1 /20**), copies **anonymisées** (le juge ne
  voit ni le modèle ni la configuration). Remplace l'ancienne comparaison par paires (`prepa comparer`).
- **Graphiques** rebranchés sur `evaluation_*.json` (score /20, fidélité en axe séparé, points reliés
  selon l'effort).
- Anciens résultats `comparer` + Fable archivés sous `data/archive/comparer-2026-06-13/`.

## Méthodologie

- **6 critères pondérés** → **score qualité /20** (déterministe) : Exactitude 30, Rigueur &
  justification 25, Honnêteté 10, Complétude & profondeur 15, Maîtrise du cours & périmètre 10,
  Rédaction 10. **+1** : fidélité au rapport /10 (axe séparé, seulement si le rapport est injecté).
  Plus une **note jury /20** (note simulée au concours). Doctrine complète : [`BAREME.md`](BAREME.md).
- **Juge** : `opus` (`claude-opus-4-8`), `--effort high`, copies anonymisées.
- **Corpus** : 14 configs (7 opus + 7 fable). Les configs `∅rap`/`brut` sont notées **sans** rapport
  (fidélité « — »).

## Récapitulatif — documents injectés, génération, notation

Documents injectés à la **génération** du corrigé (`prepa corriger`) : **Sys** = prompt système,
**Prog** = programmes MPSI+MP, **Suj** = sujet, **Rap** = rapport du jury.

| config | Sys | Prog | Suj | Rap | effort | sortie (tok) | réflexion % | coût gén. | **score /20** | jury /20 | fid. /10 |
|---|:--:|:--:|:--:|:--:|:--:|--:|:--:|--:|:--:|:--:|:--:|
| opus low | ✓ | ✓ | ✓ | ✓ | low | 48 581 | 48 | $1,90 | **20,0** | 19,5 | 10 |
| opus medium | ✓ | ✓ | ✓ | ✓ | medium | 62 612 | 59 | $2,25 | **20,0** | 20 | 10 |
| opus high | ✓ | ✓ | ✓ | ✓ | high | 70 288 | 57 | $2,44 | **20,0** | 19,5 | 10 |
| opus xhigh | ✓ | ✓ | ✓ | ✓ | xhigh | 106 168 | 68 | $3,34 | **20,0** | 20 | 10 |
| opus ∅rap | ✓ | ✓ | ✓ | — | xhigh | 92 555 | 71 | $2,93 | **20,0** | 19,5 | — |
| opus ∅rap | ✓ | ✓ | ✓ | — | max | 126 626 | 79 | $3,78 | **19,8** | 19,5 | — |
| opus brut | — | — | ✓ | — | max | 106 602 | 92 | $2,74 | **19,3** | 18,5 | — |
| fable low | ✓ | ✓ | ✓ | ✓ | low | 44 132 | 26 | $3,57 | **19,3** | 19,5 | 10 |
| fable medium | ✓ | ✓ | ✓ | ✓ | medium | 54 571 | 36 | $4,10 | **20,0** | 19,5 | 10 |
| fable high | ✓ | ✓ | ✓ | ✓ | high | 61 397 | 39 | $4,44 | **20,0** | 19,5 | 10 |
| fable xhigh | ✓ | ✓ | ✓ | ✓ | xhigh | 95 657 | 62 | $6,15 | **20,0** | 20 | 10 |
| fable ∅rap | ✓ | ✓ | ✓ | — | xhigh | 80 128 | 59 | $4,29 | **20,0** | 19,5 | — |
| fable ∅rap | ✓ | ✓ | ✓ | — | max | 126 710 | 72 | $7,57 | **19,8** | 19,5 | — |
| fable brut | — | — | ✓ | — | max | 122 555 | 86 | $6,28 | **20,0** | 19,5 | — |

*Génération du corpus ≈ **$55,8** (opus $19,4 + fable $36,4) ; re-notation des 14 corrigés ≈ **$14**.*

## Constat principal — effet plafond

Avec le barème absolu et opus comme juge, **tout sature** : `score qualité` ∈ **[19,3 ; 20]/20**
(σ ≈ 0,24), `note jury` ∈ **[18,5 ; 20]/20**, fidélité **10/10** dès que le rapport est injecté.
L'**anonymisation n'a rien changé** → l'effet plafond vient du **juge/barème**, pas d'une fuite de
configuration. La notation absolue **ne discrimine donc quasiment plus** ; pour séparer les corrigés
il faudrait durcir le barème, un juge plus sévère, ou revenir au comparatif par paires.

Ce que la notation confirme malgré tout :
- la **qualité mathématique est excellente et plate selon l'effort** (low ≈ xhigh) — l'effort
  n'achète qu'un vernis de forme ;
- la **fidélité au rapport** est l'apport décisif du document (10/10 avec rapport, **inapplicable**
  sans) — l'effort ne la récupère pas. Le modèle « brut » (sujet seul) reste excellent sur les maths.

## Coût de génération selon le modèle

Repricé sur la consommation réelle opus (tarifs $/Mtok : opus 5/25, sonnet 3/15, haiku 1/5 ;
cache write 1,25×, read 0,1×).

| | Opus 4.8 | Sonnet 4.6 | Haiku 4.5 |
|---|--:|--:|--:|
| moyenne / corrigé | $2,77 | ~$1,66 | ~$0,55 |
| 7 corrigés | ~$19,4 | ~$11,6 | ~$3,9 |
| ratio vs opus | 1× | 0,60× | 0,20× |

**Limites Sonnet/Haiku pour générer :** `AnthropicProvider` ne connaît que `opus`/`opus-fast`/`fable`
(à étendre) ; `xhigh` = Opus uniquement, `max` rejeté sur Haiku, **Haiku n'accepte pas `effort`** ;
plafond de sortie **64K** (Sonnet & Haiku) vs 128K (Opus) → troncature des corrigés volumineux.
Estimation au volume de jetons opus — à recaler par un run pilote.

## Recommandation

| Situation | Choix | Pourquoi |
|---|---|---|
| **Cas nominal (rapport + programmes)** | **`opus --effort medium`** | score plein, ~$2,25, ~10 min ; qualité = xhigh |
| Budget serré | `opus --effort low` | propre (20/20), ~$1,90 |
| Pas de rapport | `medium` (ne pas monter en effort) | maths déjà parfaites ; fidélité inatteignable sans le document |

**Défaut : `opus --effort medium`.** Fable n'est plus générable (API coupée).

## Réserves

- **Effet plafond** : ne pas conclure « tous excellents » d'un coup d'œil — échelle saturée.
- **Biais juge≈auteur** : le juge (opus) est apparenté aux copies opus (signalé dans `evaluer.md`) ;
  l'anonymisation retire la fuite de configuration, pas la parenté de modèle.
- `thinking %` approximatif ; un seul sujet testé (X-ENS Maths A 2022).
