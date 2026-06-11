# Conclusion de la campagne — effort × documents × modèle

*X-ENS Maths A MP 2022. Données : `RAPPORT_CAMPAGNE.md` (tableau de bord + verdicts),
`campagne.json`, `comparaison_*_juge-*.json`. Graphiques : `../graphiques/*.png`
(`scripts/graphiques.py`). Coût ≈ $46 (campagne) + ≈ $15 (extension `max` ∅rap : 2 générations
+ 4 jugements) ≈ $61.*

> **Mise à jour 2026-06-11.** Ajout des deux runs **`max` sans rapport** (opus, fable) et passage
> à un **score équitable** : pour une config *sans rapport*, on **ne compte plus** les dimensions
> *Fidélité au rapport* ni *Commentaires du correcteur* — le document n'étant pas injecté, les
> évaluer n'a pas de sens (inapplicable, pas raté). Le score d'une config ∅rap est donc la moyenne
> des **4 dimensions hors-rapport** (Exactitude, Périmètre, Complétude, Concision).

## Verdict : l'hypothèse de départ est confirmée sur ses deux axes.

### 1. Avec les documents, la qualité plafonne dès `low`/`medium`
Quality (moyenne des 6 dimensions /10) quasi **plate** selon l'effort, pour les deux modèles :

| | low | medium | high | xhigh |
|---|:--:|:--:|:--:|:--:|
| opus | 9,3 | 9,1 | 8,7 | 9,2 |
| fable | 8,2 | 9,0 | 8,7 | 9,1 |

Les juges qualifient **toutes** les configs (low compris) de « mathématiquement irréprochables »,
« complètes », « publiables ». `xhigh` ne gagne ses face-à-face que « à marge étroite » sur la
**rédaction/structure**, jamais sur la correction. Seule nuance : **Fable-low (8,2)** a quelques
défauts de rédaction (chaîne d'égalités incohérente en Q15) ; **Opus-low (9,3) est propre**.

➡️ **Avec rapport + programmes, `medium` suffit** (et `low` est viable sur Opus). `high`/`xhigh`/
`max` n'apportent qu'un vernis de forme, pas de correction — gaspillage de temps et d'argent.

### 2. Sans rapport : les maths restent parfaites, seule la valeur propre au rapport disparaît
Sur les **4 dimensions hors-rapport** (les seules qui aient un sens sans le document), un corrigé
sans rapport est **quasi aussi bon** qu'avec :

| (score /10, 4 dims hors-rapport) | xhigh ∅rap | max ∅rap |
|---|:--:|:--:|
| opus | **8,75** | 8,62 |
| fable | **8,75** | 8,75 |

L'**exactitude mathématique reste à 9**, périmètre/complétude/concision aussi. Ce qui disparaît,
ce sont **uniquement** les deux dimensions adossées au document : *Fidélité au rapport* (les deux
modèles affirment à tort « rapport non fourni » → note 1–4) et *Commentaires du correcteur*
(qui reprennent les mises en garde du jury → 1–5). C'est **inévitable par construction**, pas un
défaut de raisonnement : on ne peut pas être fidèle à un texte qu'on n'a pas reçu.

**Pousser l'effort à `max` ne récupère rien** : 8,62 vs 8,75 (opus) et 8,75 vs 8,75 (fable) — égalité
à xhigh sur le fond, mais pour **2 à 6× le prix** (`fable max ∅rap` $7,57 / 126 k tokens / 72 % de
réflexion ; `opus max ∅rap` $3,78 / 79 %). En face-à-face direct contre la version **avec** rapport,
`max ∅rap` est écrasé sur les deux dimensions document (Fidélité 1–2 vs 9, Commentaires 1–2 vs 9).
➡️ **L'effort ne remplace pas le document** ; sans rapport, monter en effort ne fait que coûter plus.

### 3. À effort égal, Opus ≈ Fable — mais Opus est 2,5–3× moins cher
- `medium` : Fable gagne (plus rigoureux sur les justifications) ; Opus plus concis.
- `high` : **match nul dépendant du juge** (juge Opus → Opus ; juge Fable → Fable). Chacun a un
  micro-défaut (Fable : signe en 8b ; Opus : SO(V) hors-programme non signalé en Q15).
- `xhigh` : Fable gagne, marge fine sur l'intégration ; les deux sans erreur.

Écart de qualité **non significatif et partiellement biaisé par le juge**. Côté coût, Opus domine :
low $1,90 vs $3,57 ; medium $2,25 vs $4,10 ; xhigh $3,34 vs $6,15.

### 4. Modèle brut vs environnement : la contribution est *entièrement* dans le rapport
*Ajout 2026-06-11. Runs « bruts » = modèle nu, message `[sujet.pdf, « Résous le sujet suivant. »]`,
effort max, sans prompt système / programmes / rapport / format. Jugés (juge opus) contre les
versions avec environnement, sur les 4 dimensions hors-rapport (scoring équitable).*

Sur les **4 dimensions hors-rapport**, le modèle nu est déjà **quasi au niveau du dispositif complet** :

| (score /10, 4 dims) | brut | xhigh ∅rap | xhigh complet |
|---|:--:|:--:|:--:|
| opus | 8,75 | 8,67 | 9,21 |
| fable | **9,00** | 8,67 | 9,06 |

Exactitude **9 partout**, périmètre programme **9 partout** — le modèle brut **résout déjà le sujet**
sans aide. Il est même **plus concis** (9 vs 7 : l'environnement ajoute du volume). Ce qui lui manque,
ce sont **exactement** les deux dimensions adossées au rapport (face-à-face brut → complet) :

| dimension | opus brut → complet | fable brut → complet |
|---|:--:|:--:|
| Fidélité au rapport | 5 → **10** | 4 → **9** |
| Commentaires du correcteur | 3 → **10** | 3 → **9** |
| Complétude | 8 → 10 | 9 → 10 |
| Concision | 9 → 7 | 9 → 7 |

➡️ **La valeur ajoutée de l'environnement n'est pas la résolution mathématique** (le modèle nu la
fournit) **mais la fidélité au rapport du jury et le rôle de correcteur** (+5 à +6 points), que le
modèle brut ne peut pas inventer faute du document. Note : le brut raisonne énormément faute
d'échafaudage (opus 92 %, fable 86 % de réflexion) ; coût opus brut $2,74, fable brut $6,28.

## Recommandation opérationnelle

| Situation | Choix | Pourquoi |
|---|---|---|
| **Cas nominal (rapport + programmes)** | **`opus --effort medium`** | complet, sans erreur, ~$2,25, ~10 min ; qualité = xhigh |
| Budget serré | `opus --effort low` | propre sur Opus (9,3), ~$1,90 |
| Prose/rigueur un cran au-dessus, budget libre | `fable --effort medium` | marginalement meilleur, ~$4 |
| Pas de rapport | `medium` (ne pas monter en effort) | maths déjà parfaites (~8,8/10 hors-rapport) ; `xhigh`/`max` ne récupèrent pas la fidélité et coûtent 2–6× plus |

**Défaut conseillé : `opus --effort medium`.** Économie ~$1 à $4 par corrigé vs xhigh/Fable, sans
perte de qualité mesurable, et zéro risque de troncature (le thinking reste sous le plafond).

## Réserves méthodologiques
- **Score « équitable » pour les configs sans rapport** : on exclut *Fidélité au rapport* et
  *Commentaires du correcteur* (inapplicables sans le document). Comparer un score ∅rap (4 dims)
  à un score avec rapport (6 dims) reste indicatif — c'est une moyenne /10 dans les deux cas, mais
  pas sur le même panier de dimensions. Le point robuste est *intra-∅rap* (max ≈ xhigh) et la
  permanence de l'Exactitude.
- **Scores absolus de synthèse inutilisables** (échelle instable 50–95 d'une comparaison à l'autre) :
  on s'appuie sur les **notes par dimension /10** (cohérentes) + les erreurs critiques + la prose.
- **Biais de juge réel** (visible au `high` croisé) → atténué par le double-juge opus+fable.
- `thinking %` approximatif (le `count_tokens` sous-compte le visible de Fable).
- « Q x/y » = artefact de comptage (15 questions principales / 33 sous-questions) ; **tous les
  corrigés sont complets** d'après les juges.
- Un seul sujet testé (X-ENS Maths A 2022) : à confirmer sur d'autres épreuves avant d'en faire une règle.

<!-- TABLEAUX:START -->
## Annexe — notes détaillées & leaderboard

*Section régénérée par `python scripts/graphiques.py --tableaux`. Note d'une dimension = moyenne des `note_A/note_B` du juge sur toutes les comparaisons où la config apparaît. `complet` = rapport+programmes+système ; `∅rap` = sans rapport ; `brut` = modèle nu (sujet seul).*

### Critères (réordonnés : qualité de la réponse, puis rapport)

**A. Qualité de la réponse** — évaluée pour *toutes* les configs, y compris `brut` et `∅rap` :

1. **Exactitude mathématique** — démonstrations correctes ; théorèmes nommés et hypothèses vérifiées au point d'emploi ; cas dégénérés traités ; interversions justifiées. **Critère prioritaire** : une erreur prime sur toute qualité de forme.
2. **Respect du périmètre programme (MPSI + MP)** — aucun outil hors-programme employé sans le signaler et sans proposer la voie au programme.
3. **Complétude** — toutes les questions traitées ; profondeur calibrée sur la difficulté constatée (les questions peu réussies reçoivent le plus de soin).
4. **Concision et clarté pédagogique** — rédaction « de copie » : chaque phrase porte un argument, résultat mis en évidence, pas de délayage.

**B. Fidélité au rapport du jury** — **non évaluée** pour `brut`/`∅rap` (rapport non injecté → critère inapplicable). Fusion des deux ex-critères du juge, fortement corrélés :

5. **Fidélité au rapport (incl. commentaires du correcteur)** — statistiques, méthodes et mises en garde attribuées au jury réellement traçables dans le rapport (non inventées), et commentaires de correcteur utiles et fidèles. *= moyenne des ex-critères « Fidélité au rapport » et « Qualité des commentaires du correcteur ».*

### Tableau détaillé

| Config | Exact. | Périm. | Complét. | Concis. | **Qualité /4** | Fidélité | Comment. | **Rapport /10** |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| opus low | 9.0 | 10.0 | 9.0 | 9.0 | **9.2** | 10.0 | 9.0 | **9.5** |
| opus xhigh | 9.2 | 9.1 | 9.6 | 8.4 | **9.1** | 9.5 | 9.4 | **9.4** |
| fable xhigh | 9.1 | 9.1 | 9.5 | 8.4 | **9.0** | 9.1 | 9.1 | **9.1** |
| opus medium | 8.7 | 9.7 | 8.7 | 9.0 | **9.0** | 9.3 | 9.0 | **9.2** |
| fable brut | 9.0 | 9.0 | 9.0 | 9.0 | **9.0** | — | — | **—** |
| fable medium | 9.3 | 9.3 | 9.3 | 8.0 | **9.0** | 9.0 | 9.0 | **9.0** |
| fable max ∅rap | 9.0 | 9.0 | 9.0 | 8.0 | **8.8** | — | — | **—** |
| opus brut | 9.0 | 9.0 | 8.0 | 9.0 | **8.8** | — | — | **—** |
| fable xhigh ∅rap | 9.0 | 9.0 | 9.0 | 7.7 | **8.7** | — | — | **—** |
| opus xhigh ∅rap | 9.0 | 8.7 | 9.0 | 8.0 | **8.7** | — | — | **—** |
| opus max ∅rap | 9.0 | 8.5 | 9.0 | 8.0 | **8.6** | — | — | **—** |
| fable high | 8.0 | 9.0 | 9.0 | 8.3 | **8.6** | 9.0 | 9.0 | **9.0** |
| opus high | 8.3 | 8.0 | 9.3 | 8.3 | **8.5** | 9.0 | 9.0 | **9.0** |
| fable low | 8.0 | 9.0 | 9.0 | 6.0 | **8.0** | 9.0 | 8.0 | **8.5** |

*Qualité /4 = moyenne (Exactitude, Périmètre, Complétude, Concision). Rapport /10 = moyenne (Fidélité, Commentaires) ; « — » = non évalué (rapport non injecté).*

### Leaderboard — qualité de la réponse (base commune à tous les modèles)

*Classement sur les **4 critères de qualité**, seuls applicables à `brut`/`∅rap`. La colonne Rapport montre, à part, la valeur ajoutée par le rapport (réservée au `complet`).*

| # | Config | **Qualité /4** | Rapport /10 |
|:--:|---|:--:|:--:|
| 🥇 | opus low | **9.2** | 9.5 |
| 🥈 | opus xhigh | **9.1** | 9.4 |
| 🥉 | fable xhigh | **9.0** | 9.1 |
| 4 | opus medium | **9.0** | 9.2 |
| 5 | fable brut | **9.0** | — |
| 6 | fable medium | **9.0** | 9.0 |
| 7 | fable max ∅rap | **8.8** | — |
| 8 | opus brut | **8.8** | — |
| 9 | fable xhigh ∅rap | **8.7** | — |
| 10 | opus xhigh ∅rap | **8.7** | — |
| 11 | opus max ∅rap | **8.6** | — |
| 12 | fable high | **8.6** | 9.0 |
| 13 | opus high | **8.5** | 9.0 |
| 14 | fable low | **8.0** | 8.5 |

**À lire avec prudence :**
- Sur la **qualité pure**, `brut` et `∅rap` sont **au niveau du `complet`** (Exactitude, Périmètre, Complétude ≈ 9). Toute la valeur du dispositif est dans la colonne **Rapport** (9–10 pour le complet, *inatteignable* sans le document).
- Notes = **moyennes sur un nombre variable de comparaisons** (les `low` n'apparaissent qu'une fois → estimation plus bruitée et plutôt généreuse).
- Biais de juge (ici juge `opus`) ; voir les réserves méthodologiques ci-dessus.
<!-- TABLEAUX:END -->
