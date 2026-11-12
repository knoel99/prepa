# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

> Le projet, sa doctrine et sa documentation sont en **français** — écris le code, les commentaires et les commits en français pour rester cohérent.

## Objet

> **Marque** : le nom affiché vit dans une seule constante par couche — `apps/web/src/lib/marque.ts` (`MARQUE`, `SITE_URL`, redirections des anciens domaines) et `apps/api/config/settings.py` (`BELLECOPIE_MARQUE`, `BELLECOPIE_SITE_URL`). Ne jamais renommer les identifiants techniques (`bellecopie`, `BELLECOPIE_*`, rôles/schémas Postgres, services Render, clés R2, cookies). Le contenu publié (copies, corrigés, PDF, LaTeX) ne porte aucune marque.

**Sujets et corrigés.ai** (https://sujet-corriges.ai ; anciennement « La Belle Copie » sur labellecopie.fr, redirigé en 301 ; slug technique `bellecopie`, anciennement `prepa`) génère hors-ligne des **copies IA de sujets de concours** (et des sujets d'exercice via `generer-sujet`), ancrées sur les **rapports de jury** et les **programmes officiels**, via l'API Claude, et les publie sur un **site de consultation**. Le site est **gratuit et communautaire** : la lecture ne demande pas de compte, il n'y a ni abonnement ni vente (des **dons** via un lien de paiement Stripe, `/soutenir`), et **aucune IA n'est intégrée au site** (le visiteur apporte la sienne : onglet Prompt). Un compte V1 (mot de passe, cookie HttpOnly) sert à écrire : discussions, « Modifier » un passage, validation d'un corrigé par un compte vérifié. Principe central : on injecte au modèle le sujet, le rapport de jury de la même épreuve et le programme du bon millésime ; il rédige une copie qui suit la numérotation du sujet, n'emploie que des outils au programme, et tient compte des attentes du jury.

**Trois briques découplées** : le **moteur** (CLI, génération hors-ligne) → la **pipeline d'ingestion** (commandes Django, `docs/PIPELINE.md`) → le **site** (API Django lecture seule + front Next.js). Le site ne génère jamais rien : il lit Postgres.

**Deux termes (important).** Ce que produit le modèle est une **copie IA** (production d'une IA-candidate). Quand la génération s'appuie sur le **rapport du jury de l'épreuve courante** (niveau `jury`), la copie est un **corrigé** ; sinon, une copie IA. C'est un qualificatif *dérivé* et historique (porté par `meta["type"]` / `GeneratedCopy.avec_rapport_jury` côté SaaS, qui reste un indicateur de provenance), pas un chemin de code séparé : tous les fichiers sont préfixés `copie_`. À distinguer des **corrigés publiés** (`docs/CORRIGES.md`) : le **corrigé brut** (réponses complètes, façon éléments de correction UPS) et le **corrigé guidé** (présentation, indications graduées, solution, méthode, pièges, bilan, façon H&K), relus à partir de la copie IA et rangés dans `data/generated/corriges/`. Ce sont des **natures** de ligne (`GeneratedCopy.nature` ∈ {`copie`, `corrige_brut`, `corrige_guide`}), pas un qualificatif. Le **verbe** « corriger » (noter/grader une copie, cf. `benchmark/grader.py`) garde son sens et n'est pas renommé.

Corpus de référence initial : **X / X-ENS, filière MP, 2010–2024** (Maths A, Maths B, Physique, Informatique A). **Session 2026 : multi-banques** — les 136 épreuves hors X (Mines-Ponts, Centrale-Supélec, CCINP, e3a-Polytech, Banque PT, ATS, G2E, Agro-Véto), plus, depuis le lot L1, 10 épreuves propres aux ENS (MP, MPI, PC, BCPST) et 5 épreuves X-ENS PSI (sujets publiés par les ENS, `filiere="PSI"` résolue hors nomenclature X), sont décrites dans `corpus/banques.py` avec leurs URL officielles (téléchargement local + lien vers la banque) ; elles vivent sous `annales/<slug>/{sujet,rapport}.pdf`, que `corpus.index.chemins_epreuve` résout hors X. **Le pare-feu doctrinal X-only a été retiré** (2026-07) : on peut désormais ingérer et noter d'autres banques. Il reste de la responsabilité de l'appelant de garder chaque épreuve cohérente avec sa propre banque (un rapport de jury note la copie de la même épreuve).

## Commandes

```bash
# Installation (extras : ocr = conversion PDF→MD, viz = figures de campagne)
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,ocr,viz,providers]"   # providers = fournisseurs compatibles OpenAI
cp .env.example .env          # ANTHROPIC_API_KEY (+ MISTRAL_API_KEY pour l'OCR)

# Qualité (reproduit la CI GitHub Actions : .github/workflows/{ci,web}.yml)
make ci               # ruff (src + apps/api + tests + scripts) + pytest + tests Django + build web
ruff check src apps/api tests scripts
ruff format src apps/api tests scripts

# CLI — un dispatcher unique `bellecopie <commande>` (voir src/bellecopie/cli.py)
bellecopie corpus --status                          # inventaire du corpus sans télécharger
bellecopie convert --batch                          # OCR tous les PDF programmes sans .md
bellecopie copie --niveau jury --concours X-ENS --filiere MP --matiere "Maths A" \
    --annee 2022 --provider opus --effort high
bellecopie generer-sujet --epreuve A --annee 2024 --theme "réduction des endomorphismes"
bellecopie evaluer --copie c.md --sujet s.pdf --rapport r.pdf --concours X-ENS --filiere MP \
    --matiere "Maths A" --annee 2022
bellecopie copie --niveau programme --concours X-ENS --filiere PC --matiere "Chimie A" \
    --annee 2026 --format latex                     # .tex (schémas TikZ) + .pdf compilé
bellecopie campagne --plan                          # matrice modèle × niveau × effort
bellecopie graphiques                               # figures dans data/generated/charts/
bash scripts/generer_copies_x.sh --matiere "Maths A"   # génération en lot
bash scripts/generer_corriges_2026.sh                  # les 12 épreuves X/X-ENS 2026, LaTeX+PDF
bellecopie exporter-corriges --pdf                     # corrigés brut/guidé → .tex + .pdf (pandoc, lualatex ; make corriges-pdf)
```

> **Tests** : `pytest` (extra `dev`, sympy via extra `capacite`) couvre les fonctions pures hors-ligne — grader déterministe, génération en mémoire, `llm/common` (retries, meta, mémoïsation PDF), composeur de niveaux. L'API Django se teste via `cd apps/api && python manage.py test` (SQLite, zéro réseau — la démo `seed_demo` sert de jeu de données e2e). Vérification au-delà des tests : `.claude/skills/verify-site/` lance une instance isolée et la pilote avec Playwright (preuves sous `data/generated/verification/`) ; `.claude/skills/verify-formel-jetons/` vérifie les liens à usage unique sur tous les entrelacements (`tests/formel/`, rejeu Postgres `comptes.tests_jetons_concurrence`). Tests par propriétés : hypothesis (moteur) et fast-check (front). La CI GitHub Actions est filtrée par chemins : `ci.yml` (Python) et `web.yml` (front) ne tournent que si leurs fichiers changent.

## Architecture

Le dépôt est un monorepo en trois couches : **moteur** (`src/bellecopie/`), **API** (`apps/api/`), **web** (`apps/web/`). `scripts/` ne contient que des lanceurs minces. Quatre packages fonctionnels + deux couches partagées :

| Package | Rôle |
|---------|------|
| `corpus/` | Scraping reproductible du corpus (timeout + relance), index, et résolution **millésime → programme** et **matière+année → sujet/rapport** |
| `conversion/` | PDF → Markdown via **Mistral OCR**, mémoïsé, appelé à la volée si un `.md` manque |
| `generation/` | Moteur de production : **copies IA** (`copy.py`, dont `documents_programmes()` partagé) **et sujets** (`subject.py`) ; `latex.py` = sortie `--format latex` (préambule imposé + compilation pdflatex) |
| `benchmark/` | Mesure : échelle `touriste..jury` (`levels.py`), `compare`, `grade` (barème X), `campaign`, `charts` |
| `llm/` | Couche d'appel — `AnthropicProvider` (Claude) **et** `OpenAICompatibleProvider` (7 distributeurs), contrat `Provider` commun + logique partagée dans `llm/common.py` (comptage questions, meta, `relancer_api` backoff sur 429/5xx) |
| `prompts/` | Prompts de génération (`copy`, `subject`, `tutor` — ce dernier sans consommateur actif depuis le retrait du tuteur) |

`config.py` est le **point de vérité unique des chemins** (tout sous `data/`) et des modèles par défaut. `cli.py` ne fait que router vers le `main(argv)` de chaque module — chaque sous-commande parse ses propres arguments.

### Site de consultation (`apps/`)
- **`apps/api/`** (Django) — apps `catalog` et `comptes`. `ExamContext` (épreuve, `sujet_url` / `rapport_url` vers la banque), `GeneratedCopy` (Markdown en base ; `nature` = `copie` | `corrige_brut` | `corrige_guide`, unicité `(epreuve, provider, nature)`, migration `0010`). Pas de modèle `Document` ni de `BinaryField` PDF (retiré : migration `0004_suppression_document`). API catalogue `/api/catalog/` réservée au serveur Next (`X-Bellecopie-Front`, `BELLECOPIE_FRONT_SECRET` identique sur l'API et le front, hors dépôt) : listes annotées (`views._annoter`, aucun N+1 : `nb_copies` = copies d'origine, `has_corrige_brut` / `has_corrige_guide`), recherche `?q=`, `Cache-Control` public et `Vary` sur cet en-tête ; `sujet` / `rapport` redirigent vers l'URL officielle, leur Markdown répond 404. Figures des corrigés : `figures/corriges/<slug>/<nom>.svg` lit `corriges/<slug>/figures/<nom>.svg` (store local/R2, regex stricte, CSP sans script, cache public 1 j ; `catalog/corriges.py`). Sans l'en-tête, refus, y compris si la variable est vide. `/healthz` reste ouvert. Comptes V1 : `/api/auth/` (SimpleJWT, appelés par le BFF Next, pas par le navigateur, sans cet en-tête) ; une Postgres, schémas `auth` et `catalogue`, rôles `bellecopie_runtime` / `bellecopie_lecture` (`docs/COMPTES-ET-RENDER.md`). Pas d'abonnement, pas d'appel modèle depuis l'API : les apps `depots`, `entrainement` et `ia_gratuite` sont réduites à `apps.py` + `migrations/` (dernière migration = suppression des tables), à retirer d'`INSTALLED_APPS` une fois la migration déployée ; `comptes.0008` et `discussions.0007` suppriment l'abonnement Stripe et le chat « Demander à l'IA ». `DJANGO_SECRET_KEY` obligatoire hors DEBUG.
- **Pipeline d'ingestion (indépendante, machine locale)** : `ingest_catalog` (copies Markdown + corrigés brut/guidé de `config.CORRIGES_DIR`, `--corriges-dir`, deux lignes par `corrige_<slug>.meta.json`, `analyse` = revue ; liens `figures/<slug>/<nom>.svg` réécrits en `/figures/corriges/<slug>/<nom>.svg` par `reecrire_figures` ; `--fiches-par-filiere` rattache les épreuves communes à chaque fiche par filière) · `ingest_annales` (épreuves : corpus X local **+ banques externes** métadonnées de `corpus/banques.py`, ex. HEC/ECG dont l'énoncé n'est pas réhébergé) · `sync_docs_to_r2 --canonique` (PDF/MD → R2, clés `annales/<slug>/…`, `copies/<slug>`, `corriges/<slug>/{brut,guide}.md` et `corriges/<slug>/figures/<nom>.svg`) · `ingest_documents` (sans `--r2` : n'écrit rien ; `--r2` = l'envoi canonique) · `seed_demo` (démo versionnée `catalog/fixtures/demo/`, idempotente, semée par `make dev` — jamais au build Render : données réelles uniquement). Cibles : `make pipeline` (base) et `make pipeline-r2` (base + R2, poste qui a le corpus). Doc : `docs/PIPELINE.md`, `docs/LOCAL-DOCS-R2.md`.
- **`apps/web/`** (Next.js App Router, cf. `apps/web/AGENTS.md`) — bandeau `BarreNavigation` (Annales, Méthode, Contribuer, recherche GET `/epreuves?q=` utilisable sans JS, Connexion/Compte, bouton plein Soutenir ; menu téléphone avec le thème, qui est sinon dans le pied de page) ; pages `/`, `/methode` (→ `/#methode`), `/contribuer` (dépôt GitHub des corrigés annoncé via `DEPOT_CORRIGES_URL` / `DEPOT_CORRIGES_OUVERT` de `lib/marque.ts`), `/soutenir` (lien `BELLECOPIE_LIEN_DON` lu à l'exécution, `lib/don.ts`), `/epreuves` « Annales corrigées » (recherche débouncée, filtres, pagination 80 = `PAGE_SIZE` API), `/epreuves/[slug]` en **onglets** Sujet/Rapport/Corrigé IA/Prompt/Discussions (`EpreuveTabs`). L'onglet **Prompt** (`?doc=prompt&mode=brut|guide`, toute fiche qui a un sujet) donne les documents à joindre et les prompts brut/guidé pour reproduire le corrigé avec sa propre IA : `bellecopie.generation.prompt_public` (pur, dérivé de `prompts/copy.py` et `docs/CORRIGES.md`) → `GET /api/catalog/epreuves/<slug>/prompt/` → `components/PromptPublic.tsx` ; chaîne réelle consignée dans `docs/PROMPT-PUBLIC.md`, chaque document en vue Lecture (KaTeX) ↔ Source (brute) + `CopierBouton` (presse-papiers) + PDF. Avec des corrigés publiés, l'onglet **Corrigé IA** a une bascule **Brut | Guidé** (`?doc=corrige&mode=brut|guide`, `lib/corriges.ts`) et la copie d'origine (`nature=copie`, doublon) n'a plus d'onglet ; sans eux, l'onglet historique garde les copies sous le même libellé « Corrigé IA ». La page `/epreuves` s'intitule « Annales corrigées » (`TITRE_CATALOGUE`) ; pages retirées redirigées en 308 (`lib/redirections.ts` : `/tarifs`, `/abonnement/*` → `/soutenir`, `/entrainement*` → `/epreuves`, `/cgv` → `/mentions-legales`, `/compte/depots/*` → `/compte`) ; l'année 2026 retenue par défaut allume la pastille Année. Les alertes `> [!INDICATION|METHODE|PIEGE|JURY]` deviennent des encadrés (`lib/alertesCorrige.ts`, passe rehype après KaTeX) ; en mode guidé, indications et `#### Solution` sont repliées (`<details>`) avec « Tout déplier ». Une image seule dans son paragraphe devient `<figure>` sur carte blanche + légende (alt) + « Ouvrir en grand » (`lib/figuresCorrige.ts`) ; le SVG est servi même origine par la route `app/figures/corriges/[slug]/[fichier]` (relais vers Django, CSP propre, exclue de la CSP globale dans `next.config.ts`). Tout le contenu est chargé côté serveur (SSR + `revalidate`). **Serveur MCP public** `/mcp` (`app/mcp/route.ts`, `lib/mcp/`, SDK `@modelcontextprotocol/sdk` épinglé) : lecture seule, sans état (HTTP « streamable », réponses JSON), outils `rechercher_epreuves`, `lire_epreuve`, `lire_corrige` (option `question`), `lire_sujet`, `lire_rapport_jury` + `search`/`fetch` (ChatGPT) ; réponses bornées à 40 000 caractères, 60 requêtes/min/IP, lien officiel quand l'API ne sert pas le Markdown ; mode d'emploi sur `/contribuer`.

### Flux de génération d'une copie IA
1. `--niveau` résout sujet/rapport/programmes via `corpus` (`benchmark.levels.composer` → un `Plan`) ; sinon les documents sont passés explicitement.
2. `generation.produce_copy` construit un `ExamContext` et appelle le provider (cœur pur sans I/O : `generate_copy` → `GeneratedCopy`).
3. Le provider met les **documents en tête** du message (`<document><source>…`), tâche après ; pose deux points de **cache** (système stable + après le dernier programme).
4. Deux fichiers écrits dans `data/generated/copies/` : `copie_<slug>_<provider>.md` (à publier) et `analyse_<slug>_<provider>.md` (audit question→jury, pour relecture) ; plus un `.meta.json` jumeau dont `type` ∈ {`corrigé`, `copie IA`}.
5. `--format latex` remplace le `.md` par un `.tex` **compilé en PDF** dans la foulée : le modèle recopie un préambule imposé (`prompts.copy.PREAMBULE_LATEX` — amsmath, TikZ, pgfplots) et n'écrit que le corps, schémas TikZ compris ; `generation.latex` enveloppe le corps si le préambule manque et compile en mode non-stop (une erreur isolée dans un schéma ne perd pas le PDF). Sans moteur LaTeX ou en cas d'échec, le `.tex` est conservé.

### Échelle de préparation de l'IA-candidat (benchmark)
Quatre paliers **cumulatifs** : `touriste` sujet seul (modèle nu) · `programme` + le programme · `annales` + les annales antérieures (sujets, rapports, copies IA générées) · `jury` = le palier `annales` **+** le rapport du jury du sujet étudié (le seul palier qui produit un *corrigé*). C'est le levier expérimental principal. **Révision 2026-06-15** : annales Maths A 2010–2021 téléchargées et `jury` rendu réellement cumulatif (avant, faute d'annales sur disque, `annales`≡`programme` et `jury` ne portait que le rapport) → les conclusions `annales`/`jury` de `docs/BILAN.md` (dont « sonnet `jury` ≈ opus à ~60 % du coût ») sont **à régénérer** ; seuls `touriste`/`programme` sont à jour.

### Couche LLM — points à connaître (`llm/`)
Deux familles de fournisseurs derrière le même contrat `Provider` (`llm/base.py`) ; `get_provider(name)` route vers l'une ou l'autre.

**Anthropic (`llm/anthropic_provider.py`)**
- **Une seule classe** `AnthropicProvider(variant=...)` pour toutes les variantes Claude : `opus` (`claude-opus-4-8`, défaut), `opus-fast` (même modèle, `speed="fast"` via namespace `beta` + header `fast-mode-2026-02-01`, tarif 2×), `fable` (API de génération **plus disponible** ; copies existantes conservées et notables), `sonnet` (`claude-sonnet-4-6`), `haiku` (`claude-haiku-4-5`).
- **Effort** `low|medium|high|xhigh|max` (défaut `high`) via `output_config.effort` ; `xhigh`/`max` réservés à Opus. **Haiku** n'accepte **ni effort ni thinking adaptatif** → budget de réflexion fixe.
- **Plafond de sortie** par variante (Opus/Fable 128K, Sonnet/Haiku 64K) ; `max_tokens` y est borné. Une **boucle de continuation** (`_MAX_PARTIES`=6) recoud les réponses tronquées (`stop=max_tokens`).
- **Streaming obligatoire** (le SDK lève au-delà de 64K en non-streamé). Coût/durée affichés en fin de génération.
- **API PDF d'Anthropic plafonnée à 100 pages/requête** → les programmes (le MPSI seul fait 99 p.) sont envoyés en **bloc texte `.md`** (sortie OCR), hors quota de pages ; sujet et rapport restent en PDF (≤ 20 p.).

**Compatibles OpenAI (`llm/openai_compat.py`, extra `providers`)**
- **Une seule classe** `OpenAICompatibleProvider(variant)`, paramétrée par le registre `VARIANTES`, avec **3 paliers raisonneurs par distributeur** (`-small`/`-medium`/`-large`, le nom nu = `-large`), à la manière de Claude haiku/sonnet/opus : `openai` (gpt-5.4-nano/mini, gpt-5.5), `gemini` (3.1-flash-lite, 3.5-flash, 3.1-pro-preview), `mistral` (small-4, medium-3.5, magistral-medium), `deepseek` (v4-flash, v4-pro@high, v4-pro@max), `zai` (glm-5-turbo, glm-5.1, glm-5.2), `nvidia` (Nemotron-3 Nano/Super/Ultra), `kimi` (k2.5, k2.6, k2.7-code). Deux variantes en plus (façon opus-fast/fable) : `openai-pro` (gpt-5.5-pro, **API Responses non streamée** → `_generate_responses`) et `deepseek-r1` (R1 retiré de l'API DeepSeek → servi via **OpenRouter**, clé `OPENROUTER_API_KEY`). Tous parlent l'API *chat completions* d'OpenAI → atteints via le SDK `openai` en changeant `base_url` + clé (`OPENAI_API_KEY`, `GEMINI_API_KEY`, `MISTRAL_API_KEY`, `DEEPSEEK_API_KEY`, `ZAI_API_KEY`, `NVIDIA_API_KEY`, `MOONSHOT_API_KEY`). Modèles surchargeables par `.env` (`BELLECOPIE_MODEL_<FOURNISSEUR>_<PALIER>`, ancien préfixe `PREPA_` accepté en repli) ; tarifs/plafonds/modes de réflexion dans le registre.
- **Pas d'API PDF native universelle** → les PDF (sujet, rapport) sont **convertis en Markdown via Mistral OCR** (`conversion.to_markdown`, mémoïsé) puis injectés en texte ; les `.md`/`.txt` (programmes) passent tels quels. Aucune page PDF n'atteint ces modèles ⇒ extra `ocr` requis (clé `MISTRAL_API_KEY`).
- **Réflexion** activée selon le fournisseur (champs `Variante`) : `reasoning_effort` borné par `max_effort` (OpenAI/Gemini ; le `-large` d'OpenAI monte à `xhigh`), `force_effort` imposé (paliers DeepSeek : pro@high vs pro@max), ou champ `thinking`/`chat_template_kwargs.enable_thinking` via `extra_body` (GLM, Kimi, Nemotron). `xhigh`/`max` du projet sont ramenés au plafond du modèle. **Pas de cache de prompt** (`cache_after` ignoré). Même **boucle de continuation** sur `finish_reason == "length"`. Coût `None` (affiché `n/d`) quand le tarif est inconnu (ex. nvidia, facturé en crédits).

**Commun aux deux familles (`llm/common.py`)** : comptage des questions, construction de la `meta`, parsing de la sortie structurée, journal de fin, et `relancer_api()` (backoff exponentiel + jitter sur 429/5xx/529 et coupures réseau, posé autour de l'ouverture de chaque partie). Côté Anthropic : mémoïsation lecture+base64 des PDF (`_pdf_b64`, invalidée sur mtime/taille) et **3e point de cache posé après la dernière annale** (`levels._annales_documents`) — le bloc le plus volumineux du niveau `jury` se relit en cache.

### Millésimes (réforme 2021)
Programme **2013** pour les sessions ≤ `config.MILLESIME_BASCULE` (2022), **2021** au-delà. `corpus.millesime.programme_pour_annee()` choisit automatiquement, avec repli sur 2013 si le 2021 manque.

## Fusion des PR et branches (sessions Claude)

Une session Claude **peut fusionner ses propres PR**, sans demander de confirmation, aux conditions suivantes :
- la PR est à jour avec `master` ;
- la CI concernée est verte (ou ne s'applique pas, comme pour une PR de documentation filtrée par chemins) ;
- les vérifications locales demandées par la tâche sont passées.

La fusion se fait en **squash**, puis on supprime la branche distante si le proxy git l'autorise. Sinon, la branche à supprimer figure dans le rapport final. Une session ne fusionne jamais une PR à la CI rouge, ni la PR d'une autre session sans l'accord du propriétaire. Les **branches de données** (`donnees/*`) ne sont jamais fusionnées dans `master` : une fois la branche publiée et vérifiée, on la garde en tag `archive/<branche>`, puis on la supprime (`docs/PIPELINE.md`). Cette règle remplace la consigne « n'ouvre que des PR, ne fusionne jamais » des anciens prompts.

## Données et versionnement
`data/sources/` = entrées (`annales/` sujets+rapports, `programmes/`, `capacity/`) ; `data/generated/` = sorties (`copies/`, `subjects/`, `evaluations/`, `charts/`). Les **PDF d'annales et les sorties générées ne sont pas versionnés** (`.gitignore`) — sur une branche `donnees/*`, un nouveau corrigé est donc ignoré en silence : `scripts/verifier_corriges.py` le signale, `make donnees-add` fait le `git add -f` (`docs/PIPELINE.md`) ; les programmes officiels (publics), les README, et la doctrine (`docs/BAREME.md`, `docs/BILAN.md`) le sont. État détaillé du corpus : `INVENTAIRE.md`. Plan d'extension des banques (ingénieurs manquants, écoles de commerce, autres concours) : `docs/PLAN-BANQUES.md`. Ses rôles récurrents (collecte, vérification des URL, programmes, relecture) sont des fiches neutres dans `agents/`, valables pour tout fournisseur d'IA ; `.claude/agents/` en est généré par `scripts/generer_agents.py` (test de synchronisation dans `pytest`). `AGENTS.md` renvoie les autres agents vers ce fichier. Revue des corrigés 2026 (défauts confirmés, écarts aux attentes du jury) : `docs/AUDIT-2026.md` ; le détail question par question reste hors dépôt sous `data/generated/evaluations/evaluation_audit_*_2026.md`.

## Doctrine de notation
`bellecopie evaluer` note sur une grille **6+1 critères /20** calée sur les rapports X/X-ENS (`docs/BAREME.md`), produit une note jury `/20` + un score qualité `/20`. Effet de plafond connu : les meilleurs modèles saturent tous ~20/20, l'axe qualité ne discrimine plus (cf. `benchmark/charts.py` et `docs/BILAN.md`).
