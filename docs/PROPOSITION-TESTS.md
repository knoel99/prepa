# Proposition : nettoyage des tests et vérification à la pstack

> Proposition du 2026-11-11, **rien n'est encore appliqué**. Audit en lecture seule des ~15 000 lignes de tests (`tests/engine/`, `apps/api/**/test*.py`, `apps/web/src/lib/*.test.ts`). Les suites n'ont pas été relancées ici : l'environnement d'audit n'avait ni pytest, ni Django, ni `node_modules`. Chaque suppression doit donc être suivie d'un `make ci` vert.

## 1. Ce que pstack apporte

[pstack](https://github.com/cursor/plugins/tree/main/pstack) est le jeu de skills de Lauren Tan (poteto), publié comme plugin Cursor. [backnotprop/pstack](https://github.com/backnotprop/pstack) en est le miroir pour Claude Code et Codex. Quatre skills et deux principes servent ici.

| Skill | Ce qu'il produit | Intérêt pour nous |
|---|---|---|
| `principle-test-behavior-not-implementation` | Deux éditions imaginaires par test : **casser le comportement** (le test doit échouer) et **refactorer l'intérieur** (le test doit passer). | C'est le critère du nettoyage (§2). |
| `principle-prove-it-works` / `tdd` | Prouver sur l'artefact réel. Un test de régression doit échouer avant le correctif. « Mieux vaut pas de test qu'un mauvais test. » | Sert aux nouveaux tests (§3). |
| `create-verification-skill` / `maintain-…` | Un skill projet `verify-<app>` (Launch, Doctor, Drive, Evidence, Cleanup), plus une **carte des fonctionnalités**, qui pilote l'app comme un utilisateur. On le prouve en l'exécutant de bout en bout. | Nous n'avons aucun parcours e2e scripté du site (§4). |
| `create-formal-verification-skill` / `maintain-…` | Choisir la promesse **la plus coûteuse si elle casse et la moins atteinte par les tests**. La vérifier sur toutes les exécutions dans une borne (TLA+ pour les ordonnancements, propriétés générées pour le code). Montrer qu'elle **sait échouer**. Noter la couverture et un *sync commit*. | Jetons à usage unique, synchro R2 destructive, assainissement HTML (§5). |

Les skills pstack écrivent dans `.cursor/skills/`. Chez nous, l'équivalent est `.claude/skills/` (le dossier `.claude/` existe déjà).

## 2. Nettoyage : tests à supprimer, fusionner ou réécrire

Le critère est celui de pstack : un test qui passe encore quand on casse le code ne prouve rien, et un test qui casse quand on refactore sans changer le comportement est épinglé à l'implémentation.

Un point positif : **aucun test ne cible une fonctionnalité retirée** côté Python (tuteur, dépôts, entraînement, ia_gratuite, Stripe). `catalog/test_schema_debug.py` n'est pas un reliquat de debug. Il garantit que `/api/schema/` et `/api/docs/` restent fermés hors DEBUG, et il faut le **garder**.

### 2.1 À supprimer (aucune valeur de détection)

| Test | Raison |
|---|---|
| `tests/engine/test_grader.py:134` `test_determinisme_repetable` | Cinq appels identiques d'une fonction pure. Aucun bug ne le ferait échouer. |
| `tests/engine/test_meta.py:62` `test_prefixes` | Recopie la constante `PREFIXES`. |
| `tests/engine/test_aeration.py:115` `test_cle_protegee`, `:122` | Le premier recopie une constante. Le second double l'idempotence déjà testée l.38 et l.102. |
| `tests/engine/test_rapports_communs.py:75` | Redit la l.74. |
| `catalog/test_front_secret.py:69` `test_secret_de_test_vient_de_lenvironnement` | Tautologie : sans secret, tous les autres tests échouent déjà. |
| `catalog/test_cache_markdown.py:50` `test_bornes_du_cache_de_production` | Recopie le TTL 60. |
| `catalog/test_sync_r2.py:754` `test_intervalle_et_pas_de_fil_hors_gunicorn`, `:143` `test_libelles_des_filieres_simples` | Le premier recopie `15*60`. Le second recopie le dictionnaire `LIBELLES`. |
| `comptes/tests_limitation.py:61` `test_taux_documentes`, `:172` `test_une_consultation_passe` | Le premier recopie les 14 taux. Le second ne vérifie que le statut. |
| `catalog/test_document_store.py:701`, `catalog/test_publication_r2.py:292`, `catalog/tests.py:470` | Doublons exacts d'autres tests (modèle Document retiré, `ingest_documents` sans `--r2`). |
| `comptes/tests.py:228` `test_moi_anonyme_401_et_catalogue_sans_entete_front` | Doublon de `test_front_secret.py:173`. |
| Contrôle « tables dans le bon schéma » ×4 : `comptes/tests.py:36`, `tests_verification_email.py:101`, `tests_mot_de_passe.py:77`, `discussions/tests.py:668` | En garder **un seul**, qui parcourt toutes les tables. |
| `discussions/tests.py:198` `test_migration_ne_masque_que_les_deux_fils_qa` | Ce test porte sur une migration ponctuelle et des titres de prod. À retirer une fois la migration déployée. |
| Front : `htmlCopie.test.ts:44`, `:56` (`startsWith("<")`), `:243` (doublon de `:242`), `:473` et `:573` (déterminisme trivial) | Ces assertions ne détectent rien. |
| Front : `htmlCopie.test.ts:69-129`, `:655-658`, `:697-704` ; `selectionBlocs.test.ts:143-158` ; `badgeCorrige.test.ts:74-81` | Instantanés de CSS (`overflow-wrap`, jetons de couleur, `box-shadow`). Ils cassent à chaque retouche de style sans jamais signaler un bug. |
| Front : constantes recopiées : `marque.test.ts:27-28`, `accueil.test.ts:171`, `:240`, `:394` (`176`), `pagesLegales.test.ts:23-25`, `promptPublic.test.ts` (`DOC_PROMPT`), `selectionBlocs.test.ts:188`, `banques.test.ts:35` | `X === "X"`. |
| Front : `inscription.test.ts:70-71` | `/entrainement` et `/tarifs` sont des pages retirées. Les redirections 308 sont déjà testées dans `redirections.test.ts`. |
| Front : `filtres.test.ts:276-285`, `filieres.test.ts:86-95` | Doublons de `filtres.test.ts:64-79` et de `vignetteEpreuve.test.ts:17`. |

### 2.2 Assertions à durcir : elles laissent passer le bug

| Test | Correction |
|---|---|
| `catalog/test_figures.py:178` `assertIn(status, (401, 403, 404))` | Le contrat dit **403**. Il faut l'asserter exactement, sinon une route qui ne vérifie plus le secret mais répond 404 passe. |
| `discussions/tests.py:315` `assertGreaterEqual(apres, avant)` | Un horodatage inchangé passe. Asserter `dernier_message_a == message.cree_a`. |
| `discussions/tests.py:647` `assertNotIn(b"contenu", …)` sur un 405 | Toujours vrai. Garder le 405, retirer l'assertion. |
| `tests/engine/test_copy_generation.py:50` `test_generate_copy_n_ecrit_rien` | `generate_copy` ne lit jamais `COPIES_DIR`. Il faut surveiller *toute* écriture (`chdir(tmp_path)` + liste du dossier). |
| `tests/engine/test_subject.py:87` | Le test vérifie l'absence d'un dossier que le code ne crée jamais. |
| `tests/engine/test_llm_common.py:136` | Ajouter le **nombre d'appels** égal à `tentatives`. |
| `tests/engine/test_grader.py:39` `test_numeric` | La tolérance est choisie *dans* le test selon `pred.startswith(...)`. La mettre dans le paramétrage. |
| `accueil.test.ts:187-193` | L'égalité ne prouve l'espace insécable que si U+00A0 est écrit explicitement dans la chaîne attendue. |

### 2.3 À réécrire : épinglés à l'implémentation

- **Clés de cache DRF lues dans les tests de plafond** (≈10 tests de `comptes/tests_limitation.py`, `tests_verification_email.py:256,284`, `tests_mot_de_passe.py:310,368`). Garder le comportement observable (401 puis 429, `Retry-After`, autre compte non bloqué) et simuler le temps, au lieu de manipuler `throttle_connexion_…`.
- **Tests Python qui lisent du `.tsx`** (`catalog/tests.py:26`, `test_fiche_markdown.py:74`) et **tests front qui greppent le source** (`htmlCopie.test.ts:59,508`, `sommaireCopie.test.ts:153-185`, `contribuer.test.ts:16-23`, `promptPublic.test.ts:55-65`, `fixturesDemo.test.ts:22-27`, `reprise.test.ts:74-94` sur `render.yaml`). Ces contrats relèvent du parcours e2e (§4), pas du test unitaire. Exception : `secretFront.test.ts:68-86`, qui garde un contrat de sécurité réel. À garder tant que le parcours e2e ne le couvre pas.
- **Prose de prompt figée** (`test_prompt_public.py:73-79,95-97,170`, `catalog/test_prompt_vue.py:80`, `test_sans_marque.py:48-52`, `accueil.test.ts:208-279`). Garder les **interdits** (pas de `<fidelite_au_rapport>`, de `claude-code`, de `data/generated`, de superlatifs ni de vente) et la **structure**, et retirer les phrases recopiées.
- **Mocks de collaborateurs internes** : `test_corpus_2026.py:62,82` (`_resoudre`), `test_sync_r2.py:734` (compte les `save`), `:771-798` (`_prendre_verrou`, `_relacher_verrou`), `test_cache_markdown.py:62,183` (`side_effect=[0,0,61]` sur `_maintenant` : injecter une horloge), `test_document_store.py:187,261-323`.
- **Doctrine périmée** : `catalog/tests.py:756` `test_uniquement_maths_a_x_ens` porte encore le nom du pare-feu X-only, retiré en 2026-07.
- **Marque en dur** : `catalog/test_defauts_securite.py:34` code « Sujets et corrigés.ai » en dur, contre la règle « une seule constante par couche ».
- **Factorisations** : les 4 `assertNumQueries(2)` en un test N+1 paramétré. Les dry-run et envois « sans secrets » R2, répartis sur `test_publication_r2.py`, `test_document_store.py`, `test_figures.py` et `test_corriges.py`, en un seul module. La fabrique `epreuve()` recopiée dans 6 fichiers front, en un `src/lib/testFixtures.ts`.

**Bilan estimé** : environ 35 tests ou assertions supprimés, 15 fusions, 30 réécritures. Aucun garde-fou de sécurité n'est retiré.

### 2.4 À garder impérativement

Secret front et `Vary`, CSP et `nosniff` du SVG, traversée de chemin (`test_document_store.py` normalisation et symlink), réseau privé, jetons à usage unique et lien précédent invalidé, réponse neutre au « mot de passe oublié », joker de domaine (`evilcnrs.fr`, `cnrs.fr.evil.com`), permissions des discussions, absence de rattachement silencieux OAuth, refus de synchro R2 sur liste vide ou tronquée, idempotence des commandes d'ingestion, `entetesSecurite`, `secretFront`, `proxySlash`, `redirections`, `figuresCorrige` (data:, javascript:).

## 3. Tests utiles à ajouter (TDD : rouge d'abord)

Par ordre de dommage potentiel sur le contenu publié :

1. **Copie publiée avec l'analyse, si la balise manque** : `generation/copy.py:139` `copie=copie or texte`. Si `</copie>` manque, parce que la sortie est tronquée après 6 parties de continuation ou mal balisée, la copie publiée est **le texte brut entier, `<analyse_du_rapport>` compris**. `extract` (`generation/common.py:10`) n'a aucun test de balise absente ou non fermée. Test à écrire : une sortie avec `<analyse_du_rapport>…</analyse_du_rapport><copie>début…` (sans fermeture) ne doit pas produire une `copie` qui contient l'analyse. Le comportement voulu (lever, ou ne garder que le contenu après `<copie>`) est une décision produit, à trancher avant d'écrire le test.
2. **Bascule de millésime aux bornes** : `corpus/millesime.py:121` (`annee > MILLESIME_BASCULE`). Seuls 2018 et 2026 sont testés. Paramétrer 2021, 2022 et 2023, ainsi que le repli 2013 quand le 2021 manque.
3. **Cumulativité des paliers** : `benchmark/levels.py:80` `composer()`. Propriété : `docs(touriste) ⊂ docs(programme) ⊂ docs(annales) ⊂ docs(jury)`, et seul `jury` contient le rapport de l'épreuve courante. C'est le levier expérimental principal, et il n'est pas testé.
4. **Enveloppe LaTeX** : `generation/latex.py:26` `document_complet` et `:43` `equilibrer_environnements`. Propriétés : le préambule n'apparaît qu'une fois, et chaque `\begin{e}` a son `\end{e}` après équilibrage. Un défaut ici casse le PDF publié.
5. **Validation de corrigé** : une copie d'une **autre** épreuve doit répondre 404 (`catalog/validation_vues.py:53`), et un validateur supprimé passe à NULL sans faire disparaître la validation (`catalog/models.py:142`).
6. **Unicité des épreuves** : `IntegrityError` sur le slug (`catalog/models.py:35`) et sur `unique_together` (`:60`). `update_or_create` dans `ingest_annales` et la synchro R2 en dépend.

### Tests par propriétés

Ajouter `hypothesis` à l'extra `dev` et `fast-check` en devDependency du front. Ces propriétés tournent hors réseau, en quelques secondes :

| Fonction | Propriété |
|---|---|
| `apps/web/src/lib/htmlCopie.ts:674` `htmlCopie` | Pour **tout** Markdown, HTML brut compris, la sortie ne contient ni `<script`, ni attribut `on*=`, ni `javascript:` ou `data:` dans `href`/`src`. Le contenu vient d'une IA et des « Modifier » communautaires. |
| `htmlCopie(md, {blocs:true})` + `blocsCopie.ts:46` | Chaque ligne non vide est couverte par **exactement un** `data-bloc`. On généralise `assertCouverture`, qui n'est aujourd'hui testé que sur des exemples. |
| `selectionBlocs.ts:175` `reduireSelection` | Le résultat est un sous-ensemble ordonné, sans doublon. Basculer deux fois revient à l'identité. |
| `groupesCatalogue.ts:30,70` | C'est une partition : chaque épreuve tombe dans un seul groupe, la somme des tailles égale l'entrée, et `avecCopie` et `recentes` sont disjoints. |
| `questionBlocs.ts:61` `normaliserBlocs` | Idempotence. |
| `conversion/aeration.py`, `generation/latex.py` (Hypothesis) | Idempotence de l'aération et équilibre des environnements. |
| `corpus/millesime.programme_pour_annee` | Monotone : pour toute année au-delà de la bascule, programme 2021 s'il existe. |

## 4. Skill `verify-site` (à la `create-verification-skill`)

Aucun parcours ne pilote aujourd'hui le site réel, alors que Playwright est déjà installé (`apps/web/package.json`, utilisé seulement par `scripts/mesurer-prefetch-fiche.mjs`). Le skill proposé `.claude/skills/verify-site/` :

- **Launch** : `make dev` (migrations + `ingest_annales` + `seed_demo`). L'état est prêt quand `/healthz` répond 200 **et** que la fiche de démo répond.
- **Doctor** : `/healthz`, le port occupé par notre processus et le secret front identique des deux côtés. Sans en-tête, l'API doit refuser.
- **Drive** (Playwright, sélecteurs ARIA) : carte des fonctionnalités, avec un fichier par entrée.
  1. Catalogue `/epreuves` : recherche `?q=` **sans JS**, filtres, pagination à 100.
  2. Fiche `/epreuves/[slug]` : onglets Sujet, Rapport, Corrigé IA (bascule Brut/Guidé), Prompt (Lecture/Source, Copier), Discussions.
  3. Figures : la route `/figures/corriges/<slug>/<nom>.svg` répond avec sa CSP propre et sans script.
  4. Compte : inscription, connexion, cookie HttpOnly, discussion, « Modifier un passage ».
  5. Redirections : `/tarifs` → `/soutenir` (308) et anciens domaines (301).
- **Evidence** : captures et corps de réponse dans `data/generated/verification/`, non versionné. Ces preuves survivent au nettoyage.
- **Cleanup** : `make stop`, en tuant seulement ce que le skill a lancé.

C'est ici, et non dans les tests unitaires, que vont les contrats aujourd'hui vérifiés par grep du source (§2.3).

## 5. Vérification formelle : cibles proposées

Le critère de pstack : la promesse dont la rupture coûte le plus et que les tests atteignent le moins.

### Cible 1 (prioritaire) : jetons à usage unique, TLA+

`comptes/jeton_mdp.py` et `comptes/jeton_email.py`. Promesses : **(P1)** un lien ne sert qu'une fois, **(P2)** émettre un lien invalide les précédents, donc au plus un lien ouvert par compte. Les tests actuels ne couvrent que la réutilisation **séquentielle**.

- P1 tient par construction : l'`UPDATE … WHERE utilise_le IS NULL` est un compare-and-set atomique (`jeton_mdp.py:68-73`, `jeton_email.py:64`). Le modèle doit le confirmer quel que soit l'entrelacement.
- **P2 est probablement violée** sous concurrence. `emettre_jeton` fait « invalider les liens ouverts » puis « créer », dans une transaction sans verrou sur l'utilisateur. Sous READ COMMITTED (Postgres par défaut), deux demandes simultanées peuvent dérouler ceci : A invalide (rien d'ouvert), B invalide (rien d'ouvert), A crée, B crée. Il reste alors **deux liens ouverts**. L'effet est limité, car le premier lien reste valable jusqu'à expiration, mais c'est exactement la promesse écrite dans la docstring du modèle (`comptes/models.py:49-50`, `:90-91`). Le modèle TLA+ (deux processus, actions `Invalider`, `Creer`, `Consommer`) doit trouver ce contre-exemple. On le rejoue ensuite par un test Postgres à deux connexions. Correctif possible, à décider : `select_for_update()` sur l'utilisateur avant l'invalidation.

### Cible 2 : synchro R2 périodique et déplacements, TLA+

`catalog/sync_periodique.py` (`pg_try_advisory_lock`) et `sync_catalog_from_r2`. Promesses : jamais deux passages simultanés, une source déplacée n'est supprimée qu'après une copie vérifiée (`test_sync_r2.py:687`), et une liste vide ou tronquée ne retire rien. Aujourd'hui, le verrou n'est testé qu'avec des mocks. Modèle : N workers gunicorn, verrou, panne entre `copy_object` et `delete_object`.

### Cible 3 : assainissement du HTML des copies, propriétés générées

`htmlCopie` (§3) : il n'existe pas de vérificateur sur du code TypeScript/rehype, d'où la consigne pstack de tester le vrai code avec des entrées générées (fast-check). La propriété « aucun script exécutable » doit **savoir échouer** : la preuve consiste à casser la protection et à constater que fast-check trouve un contre-exemple. On peut par exemple passer `allowDangerousHtml` à `remark-rehype`, ou retirer `defaultUrlTransform` (`htmlCopie.ts:5`).

Pour chaque cible, le skill `.claude/skills/verify-formel-<cible>/` consigne la propriété en une phrase, le dommage en une phrase, les fichiers et fonctions couverts, les bornes, la commande unique (TLC en version figée, épinglée), et le *sync commit*.

## 6. Ordre proposé (une PR par étape)

1. **Nettoyage §2.1 + durcissements §2.2.** Aucun risque, et la CI va plus vite.
2. **Décision produit puis TDD** sur la balise `<copie>` manquante (§3.1). Ensuite les tests de bornes (§3.2-3.6).
3. **Hypothesis et fast-check** : propriétés `htmlCopie`, blocs, partitions du catalogue.
4. **Modèle TLA+ des jetons.** Si le contre-exemple P2 se confirme, le correctif part dans une PR séparée.
5. **Skill `verify-site`** et migration des tests qui greppent le source (§2.3).
6. Réécritures restantes du §2.3, au fil des modifications des fichiers concernés.
