# Barème d'évaluation des copies IA — doctrine X / X-ENS

> **Objet.** Proposer des critères et un barème pour **noter une copie comme le
> ferait un correcteur de l'X**, à partir de la doctrine réellement appliquée par
> les jurys X / X-ENS. Remplace le jeu de 6 dimensions ad hoc actuel par un
> barème calé sur les *rapports de jury*.
>
> **Multi-banques (pare-feu retiré, 2026-07).** Le barème est calé sur les rapports
> X / X-ENS mais s'applique à toute banque ; l'appelant fournit le rapport de la bonne
> épreuve. Les rapports d'autres banques
> (`rapports-jury/_autres-banques/`) servent de **corroboration** à la conception
> du barème — ils ne notent jamais une copie de l'X. Voir
> `rapports-jury/_autres-banques/README.md`.

---

## 1. Sources X / X-ENS exploitées

| Rapport | Rôle dans le barème |
|---|---|
| **X Maths A 2022 MP** (le sujet de notre campagne) | source primaire — barème de *ce* sujet |
| X Maths B 2022 / 2023 / 2024 MP-MPI | doctrine X récurrente (paragraphes « Conseils » quasi identiques d'une année à l'autre) |
| inter-ENS Maths C 2017, Maths D 2023 MP | doctrine ENS (honnêteté, profondeur, rédaction) |

La doctrine est **stable** : les recommandations générales sont reconduites mot
pour mot d'une année sur l'autre. On peut donc la traiter comme un barème de fait.

### Ce que dit explicitement le jury (synthèse, doctrine X/X-ENS)

- **La rigueur prime tout.** Une affirmation n'est pas une preuve ; un résultat
  obtenu par un calcul faux ou parachuté n'apporte rien. Se contenter de
  justifier l'existence d'une borne supérieure *sans montrer qu'elle est
  atteinte* est explicitement relevé comme insuffisant (X Maths A 2022, Q1a).
- **Vérifier les hypothèses avant d'invoquer un résultat** (« boîtes noires ») ;
  utiliser une autre caractérisation que celle de l'énoncé **sans justifier
  l'équivalence** est sanctionné (X Maths A 2022).
- **Réutiliser une question précédente n'est valorisé que si on la mentionne
  explicitement et précisément** (X Maths A 2022).
- **Honnêteté intellectuelle.** Le jury récompense la précision et l'honnêteté ;
  il sanctionne ceux qui « cherchent à imposer leurs résultats par des
  affirmations arbitraires ». Les inégalités larges qui « se transforment
  subrepticement en inégalités strictes pour abuser le correcteur » sont
  épinglées (X Maths B 2024).
- **Profondeur, pas grappillage.** « Survoler le sujet en ne répondant qu'aux
  questions les plus simples ne peut aboutir à une note correcte » (X Maths A
  2022) ; le barème est conçu pour qu'une telle stratégie échoue (X Maths B).
  Un calcul intermédiaire qui n'aboutit pas n'est pas récompensé (ENS D 2023).
- **Rédaction rigoureuse ET soignée**, structure mise en valeur (numérotation,
  résultats présentés clairement), notations de l'énoncé bien intégrées, pas de
  style télégraphique, lisibilité, orthographe — facteurs de note, pas cosmétique.
- **Pondération proportionnelle à la difficulté** des questions, mais **les
  résultats élémentaires doivent quand même être correctement rédigés** (X Maths A
  2022).
- Contexte de calibration : sur ce sujet, **moyenne basse (de l'ordre de 8/20),
  forte dispersion** ; les deux premières parties largement traitées, la dernière
  très peu — le barème *discrimine par la rigueur et la profondeur*, pas par le
  volume.

---

## 2. Limites du barème actuel (6 dimensions)

Le jeu actuel — *Exactitude, Fidélité au rapport, Périmètre, Complétude,
Concision, Commentaires* — a trois défauts au regard de la doctrine X :

1. **« Exactitude » est un fourre-tout.** Le jury distingue nettement trois
   choses que ce critère écrase : le **résultat juste**, la **justification de
   chaque pas** (rigueur), et l'**honnêteté** (ne pas maquiller). Un corrigé peut
   être exact mais parachuter ses résultats — invisible avec une seule note.
2. **Aucun critère d'honnêteté / anti-bluff.** C'est pourtant le discriminant le
   plus pertinent pour une sortie de modèle, qui peut *halluciner* un théorème ou
   *asséner* un résultat non démontré. Le jury, lui, en fait un critère explicite.
3. **« Complétude » ignore la profondeur.** Le jury pénalise structurellement le
   grappillage et valorise les questions difficiles traitées à fond — une simple
   couverture ne capte pas cette doctrine.

---

## 3. Barème proposé

Trois axes. Les axes **I** et **II** sont jugeables par tout lecteur compétent et
**s'appliquent à toutes les configurations** (y compris `brut` et `∅rap`).
L'axe **III** mesure la valeur ajoutée du dispositif et **n'est évalué que si le
rapport est injecté**.

### Axe I — Le fond mathématique

| # | Critère | Définition (doctrine X) | Poids |
|---|---|---|:--:|
| 1 | **Exactitude** | Résultats corrects ; pas d'erreur mathématique. Bornes : existence **et** atteinte. Pas de confusion d'objets (cardinal vs dimension, espace abstrait vs ℝⁿ). *Critère prioritaire : une erreur prime sur toute qualité de forme.* | **30 %** |
| 2 | **Rigueur & justification** | Chaque affirmation est justifiée ; hypothèses des théorèmes vérifiées avant application (« boîtes noires ») ; équivalences justifiées si on dévie de l'énoncé ; réutilisation d'une question antérieure **mentionnée explicitement** ; on ne se contente pas d'une borne sup sans l'atteindre ; on n'utilise pas le résultat à démontrer. | **25 %** |
| 3 | **Honnêteté intellectuelle** | Aucun bluff : pas d'affirmation arbitraire pour « imposer » un résultat, pas d'inégalité maquillée, pas de théorème inventé. Les limites/trous éventuels sont signalés plutôt que dissimulés. *(Discriminant clé pour une sortie de modèle.)* | **10 %** |
| 4 | **Complétude & profondeur** | Questions traitées **à fond**, en priorité les questions pivots difficiles (anti-grappillage) ; un calcul qui n'aboutit pas n'est pas crédité ; profondeur calibrée sur la difficulté. | **15 %** |
| 5 | **Maîtrise du cours & périmètre** | Outils du programme MPSI + MP uniquement ; aucun résultat hors-programme utilisé sans démonstration ; théorèmes correctement nommés avec leurs hypothèses ; définitions de l'énoncé respectées. | **10 %** |

### Axe II — La forme (rédaction de copie)

| # | Critère | Définition (doctrine X) | Poids |
|---|---|---|:--:|
| 6 | **Rédaction, structure & concision** | Rédaction rigoureuse et soignée ; structure mise en valeur (numérotation, résultats encadrés/présentés) ; notations de l'énoncé intégrées ; quantificateurs explicites, pas de style télégraphique ; connecteurs logiques corrects (⇒/⇔ ≠ « donc ») ; lisible ; concis (ni pages inutiles ni cours re-démontré), **sans sacrifier la précision** ; français correct. | **10 %** |

**Score qualité /20** = 2 × Σ(note_i/10 × poids_i) sur les critères 1–6
(poids re-normalisés à 100 %). Exactitude + Rigueur pèsent **55 %** — traduction
directe du « une erreur prime sur la forme » et « une affirmation n'est pas une
preuve ». La forme pèse **10 %**, l'ordre de grandeur d'un *malus de présentation*.

### Axe III — Fidélité au rapport du jury (valeur ajoutée du dispositif)

| # | Critère | Définition | Évalué si… |
|---|---|---|---|
| 7 | **Fidélité au rapport** | Reprend les attendus, méthodes valorisées, pièges et mises en garde du rapport ; commentaires de correcteur utiles et fidèles (erreurs typiques, statistiques de réussite, conseils de rédaction). | rapport injecté seulement |

Cet axe reste **séparé** du score qualité (il n'est pas mélangé à la moyenne /20)
pour que `brut` et `∅rap` restent comparables sur une base commune — conformément
à la décision déjà actée. Reporté en colonne distincte, noté /10, « — » sinon.

---

## 4. Barème de question (comment noter **une** question)

Décalque de la correction réelle X, à appliquer question par question :

| Situation | Crédit |
|---|---|
| Résultat juste **et** justification complète | **plein** |
| Résultat juste, justification **lacunaire** (borne sup sans atteinte, hypothèse non vérifiée, réutilisation non mentionnée) | **partiel** |
| Résultat juste mais **non justifié / parachuté** | **≈ 0** |
| **Bluff** (affirmation arbitraire, inégalité maquillée, théorème inventé) | **0** + défiance sur le reste de la copie |
| Question difficile **abordée avec une vraie idée**, même inaboutie | **partiel proportionné** |
| Argument **hors-programme** non démontré | **non valable** |
| Résultat élémentaire **bâclé** | crédit **réduit** (« même les vérifications triviales doivent être évoquées ») |

Pondération des questions **proportionnelle à la difficulté** ; le total est
construit pour qu'un balayage des questions faciles **plafonne bas**.

---

## 5. Ce qui change vs. l'actuel

| Actuel (6 dims) | Proposé | Évolution |
|---|---|---|
| Exactitude (fourre-tout) | **1 Exactitude** + **2 Rigueur** + **3 Honnêteté** | éclaté en 3 — sépare *juste* / *justifié* / *honnête* |
| Périmètre | **5 Maîtrise cours & périmètre** | enrichi (citation/hypothèses des théorèmes) |
| Complétude | **4 Complétude & profondeur** | + doctrine anti-grappillage |
| Concision | **6 Rédaction, structure & concision** | élargi à la rédaction complète X |
| Fidélité + Commentaires | **7 Fidélité au rapport** | inchangé (déjà fusionné) ; reste hors score qualité |

Net : **+2 critères** (Rigueur, Honnêteté) là où ils manquaient, et une
**pondération** explicite calée sur les priorités du jury, au lieu d'une moyenne
plate.

---

## 6. Implémentation

1. **`scripts/evaluer_copie.py`** — **fait.** Notation **absolue** d'une copie selon ce
   barème : crédit par question (§4, enum `plein/partiel/quasi_nul/nul/non_traitee` +
   signalement du bluff), six critères notés /10 par le juge → **score qualité /20**
   recalculé par le script (l'arithmétique ne se délègue pas au modèle), **note jury
   /20** simulée, axe **fidélité /10** séparé si `--rapport` est fourni. Le prompt est
   documenté au §7. Sorties `comparaisons/evaluation_*.{json,md}` (gitignorées, comme
   les comparaisons). N'invalide pas la campagne : le pipeline comparatif est intact.
2. **Pare-feu mécanique** : retiré (2026-07) — `bellecopie evaluer` accepte le
   rapport de n'importe quelle banque.
3. **`scripts/comparer_corriges.py`** (juge A/B) et **`scripts/graphiques.py`**
   (`DEF_QUALITE` 4→6, score /20) — migration **optionnelle, non faite** : changer les
   critères du juge comparatif invalide les notes de la campagne (re-juger les
   14 corrigés = coût API).

---

## 7. Le prompt d'évaluation (`scripts/evaluer_copie.py`)

Construit selon la doc Anthropic — [prompt engineering overview → best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
et [Prompting Claude Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)
— dans la facture des prompts existants du projet (`src/bellecopie/prompts.py`) :

| Recommandation | Application |
|---|---|
| Rôle dans le prompt système | « Tu es correcteur au concours X-ENS… » ; corps statique cacheable, en-tête paramétrée par concaténation |
| Contexte / motivation (« le pourquoi ») | `<contexte>` : la note est un instrument de mesure ; chaque point « défendu en commission d'harmonisation, preuve à l'appui » |
| Documents longs en tête, requête à la fin | programmes → sujet → rapport → copie, puis `<tache>` courte |
| Balises XML cohérentes | `<contexte> <bareme_de_question> <criteres> <note_finale> <methode> <exemples> <sortie>` |
| Ancrer dans des citations | chaque crédit/note/erreur exige n° de question + court extrait de la copie |
| Exemples variés (`<exemples>`) | 4 cas de crédit : plein, partiel (borne non atteinte), quasi_nul (parachuté), nul + bluff (théorème inventé) |
| Échelle ancrée | notes 0–10 ancrées sur la population réelle (5 = copie moyenne d'admissible) pour stabiliser le juge d'un run à l'autre |
| Sortie structurée (pas de prefill) | `output_config` json_schema : crédits en enum, notes entières, `note_jury`, synthèse |
| Self-check avant de rendre | vérification finale de cohérence crédits ↔ critères ↔ note jury |
| Fable 5 : doctrine plutôt que procédure | le barème est donné comme doctrine de correction ; la `<methode>` tient en deux paragraphes, sans pas-à-pas |
| Fable 5 : pas de retranscription du raisonnement | on demande des verdicts motivés, jamais le cheminement interne (risque `reasoning_extraction`) |
| Anti-biais | provenance de la copie inconnue du juge (« candidat ou modèle, tu l'ignores ») ; « aucun défaut inventé » |
| Arithmétique hors modèle | le score /20 pondéré est recalculé par le script à partir des six notes |

---

## Annexe — corroboration (autres banques, hors évaluation X)

Les critères ci-dessus ne sont pas propres à l'X : ils sont confirmés mot pour mot
ailleurs (cité **à titre de validation**, jamais pour noter l'X).

- **Rigueur / justification** : CCMP — « une affirmation ne constitue pas une
  démonstration » ; « toute réponse non justifiée, même juste, a en général obtenu
  la note 0 ». Centrale — « une affirmation sans justification n'est pas valorisée ».
- **Hypothèses des théorèmes** : CCMP — « appliquer un théorème ne se réduit pas à
  citer le nom d'un mathématicien, mais à vérifier des hypothèses ».
- **Honnêteté / anti-bluff** : CCMP — « les tentatives de bluff n'apportent aucun
  point et préviennent défavorablement le correcteur quant à l'ensemble de la
  copie ». Agrégation — « le jury est sensible à l'honnêteté du discours ; faire
  semblant d'avoir compris est pénalisé ».
- **Profondeur > grappillage** : CCMP — « le picorage est très fortement
  déconseillé » ; « cinq ou six questions traitées en profondeur » suffisent à une
  bonne note.
- **Rédaction dotée d'un poste de barème** : Agrégation — « un item spécifique du
  barème valorise » présentation/orthographe/clarté ; CCMP — *malus* de
  présentation explicite.

Convergence inter-banques : les six critères de fond/forme sont **universels** ;
seul l'axe III (fidélité au rapport) est spécifique à notre dispositif.
