---
name: verify-site
description: Lance une instance isolée du site Sujets et corrigés.ai (API Django + front Next.js, données de démo) et la pilote comme un visiteur avec Playwright pour prouver un comportement : catalogue et recherche (instantané, puces de filtres, tri), fiche-annonce (fil d’Ariane, Corrigé IA Brut/Guidé, Prompt, liens de contribution GitHub, épreuves similaires), figures SVG, redirections et plan du site, thème, affichage téléphone. À utiliser après toute modification de apps/web ou de l'API catalogue, avant de déclarer le travail fini.
---

# Vérifier le site en le pilotant

Les tests unitaires (`npm test`, `manage.py test`) ne voient ni le rendu, ni le JavaScript côté client, ni les en-têtes servis par Next. Ce skill lance le vrai site et capture des preuves. Toutes les commandes partent de la racine du dépôt.

## Lancer

```bash
.claude/skills/verify-site/scripts/lancer.sh
```

Le script fait migrate, `ingest_annales` et `seed_demo` dans une base SQLite **propre à l'instance** (`data/generated/verification/.instance/base.sqlite3`), puis lance `runserver` sur le port 8100 et `next dev` sur le port 3100, avec un secret front tiré au hasard. On peut changer les ports avec `VERIFY_API_PORT` et `VERIFY_WEB_PORT`, et donner un lien de don de test avec `VERIFY_LIEN_DON` (sans lui, l'instance n'en a pas, comme la prod). L'instance est prête quand le front sert `/epreuves/demo_mp_maths-a_2024` : un port ouvert ne suffit pas. Le script refuse de démarrer si une instance tourne déjà ou si l'un des ports est pris : on ne pilote jamais le `make dev` de quelqu'un d'autre.

Prérequis : `.venv` avec les extras `[dev,web]` et `apps/web/node_modules` (`make web-install`). Avec un `make dev` ouvert dans le même dossier, `next dev` peut se disputer `apps/web/.next` : arrêter l'un des deux. De même, arrêter l'instance (`nettoyer.sh`) avant `npm test` : `proxySlash.test.ts` lance son propre `next dev` et échoue sinon (« fetch failed »).

## Diagnostic

```bash
.claude/skills/verify-site/scripts/docteur.sh
```

Lecture seule, à lancer avant le premier parcours et après tout échec surprenant. Il vérifie que les deux processus sont vivants, que `/healthz` répond 200, que le catalogue répond 403 sans secret et 200 avec le secret de **cette** instance (sinon un autre serveur occupe le port), et que la fiche de démo répond 200.

## Parcourir

```bash
node .claude/skills/verify-site/scripts/parcours.mjs                 # tout
node .claude/skills/verify-site/scripts/parcours.mjs fiche figures   # une sélection
```

Fonctionnalités : `catalogue`, `familles`, `fiche`, `figures`, `redirections`, `telephone`, `accueil`, `telephoneAccueil`, `theme`, `mcp`, `referencement`. Le détail de chacune est dans [`features/`](features/README.md). Le script utilise le Playwright de `apps/web`. S'il ne trouve pas son navigateur, passer un Chromium déjà installé : `VERIFY_CHROMIUM=/opt/pw-browsers/chromium node …`. Ne pas lancer `playwright install`.

Quand la demande vise la prod (sujet-corriges.ai), la vérification ne s'arrête pas à l'instance : après fusion, attendre le déploiement Render (quelques minutes, boucle `curl` jusqu'à ce que le HTML servi porte le changement), puis mesurer la même chose sur `https://sujet-corriges.ai`.

Le code de sortie vaut 1 dès qu'un constat est KO. Un KO décrit dans les « Gotchas » d'une fonctionnalité est un défaut connu du produit : on le signale, et on n'affaiblit jamais le parcours pour le faire passer.

## Preuves

Chaque passage écrit `data/generated/verification/<horodatage>/` : captures PNG, `rapport.json` (un constat par ligne, ok ou KO, avec son détail) et `figure-entetes.json`. Ce dossier n'est pas versionné et survit au nettoyage. Une preuve doit suivre le vrai chemin de l'utilisateur : clic, URL, rendu, en-têtes. On n'appelle pas de setter interne.

## Nettoyer

```bash
.claude/skills/verify-site/scripts/nettoyer.sh
```

Ce script tue les groupes de processus lancés par `lancer.sh` (par PID enregistré, jamais par nom : `make stop` tuerait aussi un `make dev` voisin) et efface `.instance/`. Les preuves restent. Après un parcours raté, lancer aussi le nettoyage avant de relancer.

## Entretien

Quand une page, un onglet ou une route change, mettre à jour le fichier de `features/` concerné et `parcours.mjs` dans le même changement.

Un contrôle ajouté ou réécrit se voit au rouge une fois : casser temporairement le code qu'il garde (l'instance tourne en `next dev`, le CSS se recharge à chaud), lancer le parcours, constater le KO, puis restaurer le fichier et vérifier `git status`. Un `verifier(…, true)` dont la condition est le littéral `true` ne prouve rien.
