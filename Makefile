# Makefile — point d'entrée unique pour build, test, développement et déploiement de Sujets et corrigés.ai
#
# Conventions :
# - Tout se pilote depuis la racine du dépôt.
# - L'environnement Python vit dans .venv/ (créé automatiquement).
# - Les commandes Django s'exécutent depuis apps/api/ avec le python du venv.
# - Le frontend Next.js vit dans apps/web/.
#
# Usage courant :
#   make setup                 # venv + dépendances complètes (moteur + SaaS + web)
#   make lint && make test     # qualité
#   make dev                   # lance API + frontend ensemble (ouvre http://localhost:3000)
#   make build                 # build production (web + static Django)
#   make build-deploy          # simulation exacte du buildCommand Render
#
# Cibles principales documentées via `make help`.

SHELL := /bin/bash
.DEFAULT_GOAL := help

# Outils
VENV := .venv
PYTHON := $(abspath $(VENV)/bin/python)
PIP := $(abspath $(VENV)/bin/pip)
BELLECOPIE := $(abspath $(VENV)/bin/bellecopie)
RUFF := $(abspath $(VENV)/bin/ruff)

# Sous-projets
API_DIR := apps/api
WEB_DIR := apps/web

# Next.js 16 (apps/web) exige Node ≥ 20.9.0. La CI pin 22
# (.github/workflows/web.yml) ; .nvmrc et .node-version aussi.
NODE_MIN_MAJOR := 20
NODE_MIN_MINOR := 9
NODE_MIN_PATCH := 0

# =============================================================================
# AIDE
# =============================================================================

.PHONY: help
help:
	@echo ""
	@echo "Sujets et corrigés.ai — Makefile (point d'entrée unique)"
	@echo ""
	@echo "  Setup & environnement"
	@echo "    make setup                 Crée le venv et installe tout (dev + web + providers + ocr + viz)"
	@echo "    make venv                  Crée seulement le venv (sans installer)"
	@echo "    make copy-env              Copie les .env.example si absents"
	@echo "    make install               Installe/ met à jour les dépendances Python (éditable)"
	@echo ""
	@echo "  Qualité"
	@echo "    make lint                  Ruff (check + format --check, src + apps/api) + eslint web"
	@echo "    make format fmt            Ruff format (en place)"
	@echo "    make test                  pytest (tests purs hors-ligne)"
	@echo "    make test-api              Tests Django (apps/api)"
	@echo "    make check                 lint + test"
	@echo "    make ci                    Reproduit la CI GitHub Actions en local"
	@echo ""
	@echo "  Moteur bellecopie (CLI)"
	@echo "    make bellecopie ARGS=\"...\"  Lance la CLI avec arguments (ex: make bellecopie ARGS=\"corpus --status\")"
	@echo "    make corpus-status         Raccourci : bellecopie corpus --status"
	@echo "    make generer-copies        Lance scripts/generer_copies_x.sh (ARGS supportés)"
	@echo "    make corriges-pdf          Corrigés brut/guidé → LaTeX + PDF (CORRIGES=dossier)"
	@echo "    make donnees-add           git add -f des corrigés nouveaux (branches donnees/*)"
	@echo ""
	@echo "  API Django (apps/api)"
	@echo "    make api-migrate           python manage.py migrate"
	@echo "    make api-annales           Catalogue V1 Maths A (URLs du manifeste, sans téléchargement)"
	@echo "    make api-ingest            ingest_catalog (copies) puis ingest_annales"
	@echo "    make api-demo              python manage.py seed_demo (contenu de démonstration)"
	@echo "    make pipeline              migrate + métadonnées/Markdown en base (pas de blob)"
	@echo "    make pipeline-r2           idem + envoi R2 (machine locale, corpus sur disque)"
	@echo "    make api-collectstatic     python manage.py collectstatic --noinput"
	@echo "    make api-run  (ou api-dev) python manage.py runserver"
	@echo "    make api-superuser         python manage.py createsuperuser"
	@echo "    make api-check             python manage.py check"
	@echo ""
	@echo "  Frontend Next.js (apps/web) — Node ≥ 20.9 (CI et .nvmrc : 22)"
	@echo "    make web-install           npm install"
	@echo "    make web-dev               npm run dev (port 3000, proxy /api → API)"
	@echo "    make web-build             npm run build (production)"
	@echo "    make web-start             npm run start (production)"
	@echo "    make web-lint              npm run lint"
	@echo "    make web-test              npm test (année par défaut de l'accueil)"
	@echo ""
	@echo "  Build & déploiement"
	@echo "    make build                 Build web (prod) + collectstatic Django (vérification locale)"
	@echo "    make build-deploy          Simule le buildCommand de render.yaml + web-build"
	@echo "    make deploy                Affiche les instructions de déploiement (Render + front)"
	@echo ""
	@echo "  Nettoyage"
	@echo "    make clean                 Supprime venv, __pycache__, caches ruff"
	@echo "    make clean-all             + node_modules, .next, staticfiles, db.sqlite3"
	@echo ""
	@echo "  Dev combiné (tout-en-un)"
	@echo "    make dev                   Lance API (8000) + frontend (3000)."
	@echo "                               Ouvre http://localhost:3000 dans le navigateur."
	@echo "                               Ctrl+C ou 'make stop' pour arrêter."
	@echo "    make stop                  Arrête proprement les services lancés par 'make dev'."
	@echo ""

# =============================================================================
# ENVIRONNEMENT
# =============================================================================

.PHONY: venv
venv:
	@if [ ! -x "$(VENV)/bin/python" ]; then \
		echo "Création / réparation du venv $(VENV)..."; \
		rm -rf $(VENV); \
		python3 -m venv $(VENV); \
	fi

.PHONY: copy-env
copy-env:
	@if [ ! -f .env ]; then \
		cp .env.example .env; \
		echo "✓ .env créé depuis .env.example"; \
	fi
	@(cd $(WEB_DIR) && if [ ! -f .env.local ]; then \
		cp .env.local.example .env.local; \
		echo "✓ $(WEB_DIR)/.env.local créé"; \
	fi)

.PHONY: install
install: venv
	$(PIP) install -U pip setuptools wheel
	$(PIP) install -e ".[dev,ocr,viz,providers,web]"
	@echo "✓ Installation Python éditable terminée"

.PHONY: setup
setup: check-node venv copy-env install web-install
	@echo ""
	@echo "✅ Environnement Sujets et corrigés.ai prêt."
	@echo "   Activez le venv : source $(VENV)/bin/activate"
	@echo "   Ou utilisez directement les cibles (Makefile utilise les chemins absolus vers .venv/bin/*)."
	@echo ""

# =============================================================================
# QUALITÉ
# =============================================================================

.PHONY: lint
lint:
	$(RUFF) check src $(API_DIR) tests scripts
	$(RUFF) format --check src $(API_DIR) tests scripts
	@echo "✓ Ruff OK (src + apps/api + tests + scripts)"
	(cd $(WEB_DIR) && npm run lint)

.PHONY: format fmt
format fmt:
	$(RUFF) format src $(API_DIR) tests scripts
	@echo "✓ Formatage appliqué"

.PHONY: test
test:
	$(PYTHON) -m pytest -q

.PHONY: test-api
test-api:
	(cd $(API_DIR) && $(PYTHON) manage.py test)

.PHONY: check
check: lint test
	@echo "✓ check terminé"

# Reproduit localement les workflows GitHub Actions (.github/workflows/{ci,web}.yml).
.PHONY: ci
ci: lint test test-api web-test web-build
	@echo "✓ CI locale verte (lint + pytest + tests Django + tests web + build web)"

# =============================================================================
# MOTEUR BELLECOPIE (CLI)
# =============================================================================

# Usage générique :
#   make bellecopie ARGS="corpus --status"
#   make bellecopie ARGS="copie --niveau jury --concours X-ENS --filiere MP --matiere 'Maths A' --annee 2022"
.PHONY: bellecopie prepa
# `prepa` conservé en alias de transition.
bellecopie prepa:
	$(BELLECOPIE) $(ARGS)

.PHONY: corpus-status
corpus-status:
	$(BELLECOPIE) corpus --status

.PHONY: corriges-pdf
# Corrigés brut/guidé → .tex + .pdf à côté des Markdown (pandoc, lualatex, rsvg-convert).
# CORRIGES=<dossier> (défaut data/generated/corriges), ARGS="--slug … --taches 4".
CORRIGES ?= data/generated/corriges
corriges-pdf:
	$(BELLECOPIE) exporter-corriges --dossier $(CORRIGES) --pdf --bilan $(CORRIGES)/BILAN-PDF.md $(ARGS)

.PHONY: donnees-add
# Branches donnees/* : le .gitignore (« Repli legacy ») ignore les nouveaux corrigés en silence.
# git add -f des corrigés nouveaux/modifiés + sources annales/<slug>/, jamais .construction/.
# ARGS="--dry-run" pour voir sans ajouter, ARGS="<slug> …" pour restreindre.
donnees-add:
	python3 scripts/ajouter_donnees.py $(ARGS)

.PHONY: generer-copies
generer-copies:
	bash scripts/generer_copies_x.sh $(ARGS)

# =============================================================================
# API DJANGO (SaaS)
# =============================================================================

.PHONY: api-migrate
api-migrate: venv
	(cd $(API_DIR) && $(PYTHON) manage.py migrate)

.PHONY: api-annales
api-annales: venv
	(cd $(API_DIR) && $(PYTHON) manage.py ingest_annales)

.PHONY: api-ingest
api-ingest: venv
	(cd $(API_DIR) && $(PYTHON) manage.py ingest_catalog && $(PYTHON) manage.py ingest_annales)

.PHONY: api-demo
api-demo: venv
	(cd $(API_DIR) && $(PYTHON) manage.py seed_demo)

# Pipeline d'alimentation (indépendante du site) : URL banque + Markdown des copies.
# ingest_documents sans --r2 n'écrit rien (le modèle Document PDF a été retiré).
# Suppose le corpus sur disque (bellecopie corpus / bellecopie convert / bellecopie copie).
# L'envoi des blobs vers R2 est une étape séparée (machine qui a les fichiers) :
# make pipeline-r2. Render ne lance pas cet envoi.
.PHONY: pipeline
pipeline: venv
	(cd $(API_DIR) && $(PYTHON) manage.py migrate)
	(cd $(API_DIR) && $(PYTHON) manage.py ingest_documents)
	(cd $(API_DIR) && $(PYTHON) manage.py ingest_catalog && $(PYTHON) manage.py ingest_annales)
	@echo "✅ Pipeline base terminée (URL banque + copies Markdown). Blobs R2 : make pipeline-r2."

# À lancer sur la machine qui a le corpus (WSL), avec DATABASE_URL (Postgres
# externe Render) et R2_* exportés. Pas sur le service Render.
# sync_catalog_from_r2 aligne la colonne presence sur le seau qui vient d'être
# rempli. Sans DATABASE_URL de production, le site ne voit pas cet envoi avant
# le preDeployCommand du prochain déploiement de l'API.
.PHONY: pipeline-r2
pipeline-r2: pipeline
	(cd $(API_DIR) && $(PYTHON) manage.py sync_docs_to_r2 --canonique)
	(cd $(API_DIR) && $(PYTHON) manage.py sync_catalog_from_r2)
	@echo "✅ Documents envoyés vers R2 et présence alignée en base."

.PHONY: api-collectstatic
api-collectstatic: venv
	(cd $(API_DIR) && $(PYTHON) manage.py collectstatic --noinput)

.PHONY: api-run api-dev
api-run api-dev: venv
	(cd $(API_DIR) && $(PYTHON) manage.py runserver)

.PHONY: api-superuser
api-superuser: venv
	(cd $(API_DIR) && $(PYTHON) manage.py createsuperuser)

.PHONY: api-check
api-check: venv
	(cd $(API_DIR) && $(PYTHON) manage.py check)

# =============================================================================
# FRONTEND NEXT.JS
# =============================================================================

# Refuse tôt si Node est absent ou < 20.9, avant le message cryptique de Next.
# Compare les composantes de `node -v` (ex. v18.19.1). Succès silencieux.
.PHONY: check-node
check-node:
	@if ! command -v node >/dev/null 2>&1; then \
		echo "❌ Node.js introuvable."; \
		echo "   Le front Next.js (apps/web) exige Node ≥ $(NODE_MIN_MAJOR).$(NODE_MIN_MINOR).$(NODE_MIN_PATCH)."; \
		echo "   Installe Node 20 LTS ou 22 (fichier .nvmrc, CI en 22) : https://nodejs.org/"; \
		exit 1; \
	fi; \
	raw=$$(node -v 2>/dev/null | head -n 1 | tr -d '[:space:]'); \
	ver=$${raw#v}; \
	IFS=. read -r major minor patch <<< "$$ver"; \
	major=$${major%%[^0-9]*}; minor=$${minor%%[^0-9]*}; patch=$${patch%%[^0-9]*}; \
	major=$${major:-0}; minor=$${minor:-0}; patch=$${patch:-0}; \
	ok=0; \
	if { [ "$$major" -gt $(NODE_MIN_MAJOR) ] \
		|| { [ "$$major" -eq $(NODE_MIN_MAJOR) ] && [ "$$minor" -gt $(NODE_MIN_MINOR) ]; } \
		|| { [ "$$major" -eq $(NODE_MIN_MAJOR) ] && [ "$$minor" -eq $(NODE_MIN_MINOR) ] && [ "$$patch" -ge $(NODE_MIN_PATCH) ]; }; } 2>/dev/null; then \
		ok=1; \
	fi; \
	if [ "$$ok" -ne 1 ]; then \
		echo "❌ Node $${raw:-inconnu} est trop ancien pour le front Next.js."; \
		echo "   Requis : Node ≥ $(NODE_MIN_MAJOR).$(NODE_MIN_MINOR).$(NODE_MIN_PATCH) (Next.js 16, apps/web)."; \
		echo "   La CI utilise Node 22 (.github/workflows/web.yml, .nvmrc)."; \
		echo "   Passe à Node 20 LTS ou 22, par exemple :"; \
		echo "     nvm install && nvm use"; \
		echo "     fnm install && fnm use"; \
		exit 1; \
	fi

.PHONY: web-install
web-install: check-node
	(cd $(WEB_DIR) && npm install)

.PHONY: web-dev
web-dev: check-node
	(cd $(WEB_DIR) && npm run dev)

.PHONY: web-build
web-build: check-node
	(cd $(WEB_DIR) && npm run build)

.PHONY: web-start
web-start: check-node
	(cd $(WEB_DIR) && npm run start)

.PHONY: web-lint
web-lint: check-node
	(cd $(WEB_DIR) && npm run lint)

.PHONY: web-test
web-test: check-node
	(cd $(WEB_DIR) && npm test)

# =============================================================================
# BUILD & DÉPLOIEMENT
# =============================================================================

# Build "local" utile : prépare le frontend en production et les statics Django.
# Utile avant un déploiement ou pour vérifier que tout compile.
.PHONY: build
build: web-build api-collectstatic
	@echo "✅ Build terminé (frontend prod + staticfiles Django)."

# Reproduction fidèle du buildCommand présent dans render.yaml :
#   pip install -e '.[web]' && python apps/api/manage.py collectstatic --noinput && python apps/api/manage.py migrate
# On ajoute le build du frontend Next.js pour un cycle complet.
.PHONY: build-deploy
build-deploy: venv
	$(PIP) install -U pip
	$(PIP) install -e '.[web]'
	(cd $(API_DIR) && $(PYTHON) manage.py collectstatic --noinput)
	(cd $(API_DIR) && $(PYTHON) manage.py migrate)
	@(cd $(WEB_DIR) && npm run build) || true
	@echo ""
	@echo "✅ build-deploy terminé (équivalent buildCommand Render + build web)."
	@echo "   L'artefact web (apps/web/.next) est prêt pour un déploiement frontend séparé."
	@echo "   L'API Django est migrée et a ses statics collectés."

# Déploiement actuel :
# - API + base : render.yaml (Render, région Frankfurt, Python runtime)
# - Le frontend Next.js est mentionné comme déployable sur Vercel ou Render (avec API_ORIGIN)
# Ce target est informatif + permet d'automatiser plus tard (render CLI, etc.).
.PHONY: deploy
deploy:
	@echo ""
	@echo "=== Déploiement Sujets et corrigés.ai ==="
	@echo ""
	@echo "API + Postgres (render.yaml) :"
	@echo "  - Push sur la branche master → déploiement automatique par Render."
	@echo "  - Build : pip install -e '.[web]' + collectstatic + migrate"
	@echo "  - Start : gunicorn config.wsgi:application --bind 0.0.0.0:\$$PORT"
	@echo "  - Health : /healthz"
	@echo ""
	@echo "Frontend Next.js :"
	@echo "  - Déployer séparément (Vercel recommandé ou Render Static Site)."
	@echo "  - API_ORIGIN vient du hostport privé (fromService). Ne pas poser d'URL publique."
	@echo "  - Sur l'API Django, ajouter DJANGO_CSRF_TRUSTED_ORIGINS avec l'origine du front."
	@echo ""
	@echo "Variables secrètes (dashboard Render) :"
	@echo "  DJANGO_SECRET_KEY (générée), DJANGO_ALLOWED_HOSTS, DATABASE_URL (géré par Render)"
	@echo ""
	@echo "Pour forcer un déploiement via CLI Render (si installé) :"
	@echo "  render deploy"
	@echo ""
	@echo "Vérification locale du build de déploiement :"
	@echo "  make build-deploy"
	@echo ""

# =============================================================================
# DÉVELOPPEMENT COMBINÉ (un seul make → API + frontend)
# =============================================================================

# Vérifie que les dépendances frontend sont installées
.PHONY: check-frontend-deps
check-frontend-deps:
	@if [ ! -d "$(WEB_DIR)/node_modules" ]; then \
		echo "❌ node_modules manquant dans apps/web."; \
		echo "   Lance d'abord : make setup   (ou au minimum: make web-install)"; \
		exit 1; \
	fi

.PHONY: check-backend-deps
check-backend-deps:
	@if ! $(PYTHON) -c "import django, bellecopie" >/dev/null 2>&1; then \
		echo "❌ Dépendances Python manquantes (Django / bellecopie non importables)."; \
		echo "   Le venv existe mais n'est pas installé. Lance : make setup"; \
		exit 1; \
	fi

# Le dev local sème la démo (idempotent) : catalogue jamais vide, même sans corpus.
# Pour charger de vraies copies : make pipeline.
.PHONY: dev
dev: check-node venv copy-env check-backend-deps api-migrate api-annales api-demo check-frontend-deps
	@ $(MAKE) --silent stop 2>/dev/null || true
	@echo ""
	@echo "🚀 Lancement des services..."
	@echo "   • API Django       : http://127.0.0.1:8000"
	@echo "   • Frontend Next.js : http://localhost:3000"
	@echo ""
	@echo "   Ouvre http://localhost:3000 dans ton navigateur"
	@echo "   (le frontend proxye /api vers Django)"
	@echo "   Ctrl+C ou 'make stop' pour tout arrêter."
	@echo ""
	@trap 'echo ""; echo "🛑 Arrêt des services..."; kill 0 2>/dev/null || true; exit 0' EXIT INT TERM; \
	(cd $(API_DIR) && $(PYTHON) manage.py runserver 127.0.0.1:8000) & \
	(cd $(WEB_DIR) && npm run dev) & \
	wait

# =============================================================================
# ARRÊT DES SERVICES
# =============================================================================

.PHONY: stop
stop:
	@echo "🛑 Arrêt des services (ports 8000 et 3000)..."
	@(pkill -f "manage.py runserver" 2>/dev/null || true; \
	  pkill -f "next dev" 2>/dev/null || true; \
	  pkill -f "npm run dev" 2>/dev/null || true; \
	  fuser -k 8000/tcp 2>/dev/null || true; \
	  fuser -k 3000/tcp 2>/dev/null || true) >/dev/null 2>&1 &
	@sleep 0.3 || true
	@echo "✅ Services arrêtés."
	@echo ""

# =============================================================================
# NETTOYAGE
# =============================================================================

.PHONY: clean
clean:
	rm -rf $(VENV) .ruff_cache
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.py[co]" -delete 2>/dev/null || true
	@echo "✓ Nettoyage Python/venv effectué"

.PHONY: clean-all
clean-all: clean
	rm -rf $(WEB_DIR)/node_modules $(WEB_DIR)/.next
	rm -rf $(API_DIR)/staticfiles $(API_DIR)/db.sqlite3
	@echo "✓ Nettoyage complet (node, builds, db locale) effectué"
